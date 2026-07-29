"""Swiss Ephemeris adapter. It contains calculations, never interpretations."""

import os
from datetime import timezone, timedelta

import swisseph as swe

from .models import AstrologyRequest

PLANETS = {
    "sun": swe.SUN, "moon": swe.MOON, "mercury": swe.MERCURY, "venus": swe.VENUS,
    "mars": swe.MARS, "jupiter": swe.JUPITER, "saturn": swe.SATURN, "uranus": swe.URANUS,
    "neptune": swe.NEPTUNE, "pluto": swe.PLUTO, "chiron": swe.CHIRON, "true_north_node": swe.TRUE_NODE,
}
ASPECTS = {"conjunction": 0, "sextile": 60, "square": 90, "trine": 120, "opposition": 180}


def _julian_day(request: AstrologyRequest) -> float:
    birth = request.birth
    offset = timezone(timedelta(minutes=birth.utc_offset_minutes))
    utc = birth.local_datetime.replace(tzinfo=offset).astimezone(timezone.utc)
    hour = utc.hour + utc.minute / 60 + utc.second / 3600 + utc.microsecond / 3_600_000_000
    return swe.julday(utc.year, utc.month, utc.day, hour, swe.GREG_CAL)


def _aspect_list(positions: dict[str, dict], orb: float = 8.0) -> list[dict]:
    names = list(positions)
    result = []
    for index, first in enumerate(names):
        for second in names[index + 1:]:
            distance = abs(positions[first]["longitude"] - positions[second]["longitude"])
            distance = min(distance, 360 - distance)
            for name, angle in ASPECTS.items():
                delta = abs(distance - angle)
                if delta <= orb:
                    result.append({"body_a": first, "body_b": second, "type": name, "orb": round(delta, 8), "applying": None})
                    break
    return result


def calculate(request: AstrologyRequest) -> tuple[dict, list[str]]:
    """Calculate tropical positions, houses and major aspects."""
    ephemeris_path = os.getenv("EPHEMERIS_PATH")
    if ephemeris_path:
        swe.set_ephe_path(ephemeris_path)
    jd = _julian_day(request)
    flags = swe.FLG_SWIEPH | swe.FLG_SPEED
    positions = {}
    warnings = []
    for name, identifier in PLANETS.items():
        try:
            values, returned_flags = swe.calc_ut(jd, identifier, flags)
            positions[name] = {"longitude": values[0], "latitude": values[1], "distance_au": values[2], "speed_longitude": values[3], "flags": returned_flags}
        except swe.Error as error:
            warnings.append(f"{name}: {error}")
    houses = None
    if request.birth.time_accuracy != "unknown":
        system = {"placidus": b"P", "whole_sign": b"W", "equal": b"E"}[request.house_system]
        if request.house_system == "placidus" and abs(request.birth.latitude) >= 66:
            system = b"W"
            warnings.append("Placidus unavailable at extreme latitude; Whole Sign fallback applied.")
        cusps, angles = swe.houses_ex(jd, request.birth.latitude, request.birth.longitude, system)
        houses = {"system": system.decode(), "cusps": list(cusps), "ascendant": angles[0], "midheaven": angles[1]}
    else:
        warnings.append("Unknown birth time: houses and angular astrocartography are unavailable.")
    return {"julian_day_ut": jd, "zodiac": "tropical", "positions": positions, "houses": houses, "aspects": _aspect_list(positions)}, warnings
