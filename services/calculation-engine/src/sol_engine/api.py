"""FastAPI transport for the stateless calculation engine."""

from fastapi import FastAPI

from . import __version__
from .astrology import calculate as calculate_astrology
from .models import AstrologyRequest, CalculationEnvelope, NumerologyRequest
from .numerology import calculate as calculate_numerology

app = FastAPI(title="SOL Calculation Engine", version=__version__)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.post("/v1/numerology", response_model=CalculationEnvelope)
def numerology(request: NumerologyRequest) -> CalculationEnvelope:
    result = calculate_numerology(request.full_birth_name, request.birth_date, request.target_year)
    return CalculationEnvelope(profile="pythagorean-fr-v1", engine_version=__version__, result=result)


@app.post("/v1/astrology", response_model=CalculationEnvelope)
def astrology(request: AstrologyRequest) -> CalculationEnvelope:
    result, warnings = calculate_astrology(request)
    return CalculationEnvelope(profile="western-tropical-v1", engine_version=__version__, result=result, warnings=warnings)
