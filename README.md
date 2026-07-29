# SOL Astro & Numerology

Monorepo for a deterministic Western-tropical astrology, astrocartography and
Pythagorean numerology engine. Calculation services return versioned JSON only;
interpretation is deliberately kept outside the engine.

## Layout

- `apps/web`: Next.js UI placeholder and integration boundary.
- `services/calculation-engine`: FastAPI calculation service.
- `services/interpretation`: provider-neutral LLM integration boundary.
- `packages/contracts`: strict TypeScript contracts shared by clients.
- `infra`: local PostgreSQL and service orchestration.

## Run locally

```bash
docker compose -f infra/docker-compose.yml up --build
curl http://localhost:8000/health
```

For engine development, install Python 3.12 and run:

```bash
cd services/calculation-engine
pip install -e '.[dev]'
pytest
```

Swiss Ephemeris files can be mounted at `/ephemeris`; the library's built-in
Moshier fallback is suitable for development but production responses expose
the ephemeris mode and engine version for auditability.
