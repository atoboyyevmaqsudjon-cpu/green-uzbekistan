from __future__ import annotations

from typing import Any

import pandas as pd
import requests

API_BASE = "https://api.worldbank.org/v2/country/UZB/indicator"
START_YEAR = 1990
END_YEAR = 2026
TIMEOUT_SECONDS = 20

INDICATORS: dict[str, dict[str, str]] = {
    "AG.LND.FRST.ZS": {
        "label": "Forest area (% of land area)",
        "unit": "%",
        "description": (
            "Share of total land area under natural or planted stands of trees "
            "at least five metres tall, as defined by the source methodology."
        ),
        "methodology": (
            "The World Bank metadata identifies FAOSTAT / the Food and Agriculture "
            "Organization (FAO) as the source. Forest-area definitions exclude "
            "some agricultural tree systems and urban parks. The series is not a "
            "direct measure of tree cover in every local landscape."
        ),
        "chart_title": "Forest area as a share of land area",
        "source_url": "https://data.worldbank.org/indicator/AG.LND.FRST.ZS?locations=UZ",
        "api_url": (
            "https://api.worldbank.org/v2/country/UZB/indicator/"
            "AG.LND.FRST.ZS?format=json&per_page=100"
        ),
    },
    "ER.H2O.FWTL.ZS": {
        "label": "Annual freshwater withdrawals (% of internal resources)",
        "unit": "%",
        "description": (
            "Annual freshwater withdrawals expressed as a share of internal "
            "freshwater resources. The value can exceed 100% in some circumstances."
        ),
        "methodology": (
            "The World Bank metadata attributes this series to FAO AQUASTAT. "
            "The underlying data are collected intermittently and may conceal "
            "seasonal or geographic differences. Comparisons require caution, "
            "especially in water-stressed and arid regions."
        ),
        "chart_title": "Freshwater withdrawals relative to internal resources",
        "source_url": "https://data.worldbank.org/indicator/ER.H2O.FWTL.ZS?locations=UZ",
        "api_url": (
            "https://api.worldbank.org/v2/country/UZB/indicator/"
            "ER.H2O.FWTL.ZS?format=json&per_page=100"
        ),
    },
    "EN.GHG.CO2.PC.CE.AR5": {
        "label": "CO₂ emissions excluding LULUCF per capita",
        "unit": "t CO₂e per capita",
        "description": (
            "Annual carbon dioxide emissions per person, expressed in tonnes of CO₂ "
            "equivalent and excluding land use, land-use change and forestry (LULUCF)."
        ),
        "methodology": (
            "This is the current World Bank WDI successor to the archived series. The data are "
            "compiled by the European Commission JRC EDGAR database and distributed through "
            "the World Bank. Estimates exclude emissions/removals from LULUCF. "
            ""
        ),
        "chart_title": "CO₂ emissions excluding LULUCF per capita",
        "source_url": "https://data.worldbank.org/indicator/EN.GHG.CO2.PC.CE.AR5?locations=UZ",
        "api_url": (
            "https://api.worldbank.org/v2/country/UZB/indicator/"
            "EN.GHG.CO2.PC.CE.AR5?format=json&per_page=100"
        ),
    },
}


def parse_world_bank_response(payload: Any, indicator_code: str) -> pd.DataFrame:
    """Convert a World Bank Indicators API JSON response into observations."""
    if not isinstance(payload, list) or len(payload) < 2:
        # World Bank may return a one-element message envelope for archived
        # or invalid indicator codes, sometimes with HTTP 200.
        if isinstance(payload, list) and payload and isinstance(payload[0], dict):
            messages = payload[0].get("message")
            if messages:
                if isinstance(messages, list):
                    details = "; ".join(
                        str(item.get("value") or item.get("key") or item)
                        for item in messages
                    )
                else:
                    details = str(messages)
                raise ValueError(f"World Bank API error: {details}")
        raise ValueError("Unexpected World Bank API response format.")

    records = payload[1]
    if records is None:
        return pd.DataFrame(columns=["year", "value", "indicator_code"])

    if not isinstance(records, list):
        raise ValueError("World Bank API observations are not a list.")

    observations: list[dict[str, int | float | str]] = []
    for record in records:
        if not isinstance(record, dict):
            continue
        value = record.get("value")
        year = record.get("date")
        if value is None or year is None:
            continue
        try:
            observations.append(
                {
                    "year": int(year),
                    "value": float(value),
                    "indicator_code": indicator_code,
                }
            )
        except (TypeError, ValueError):
            continue

    frame = pd.DataFrame(
        observations, columns=["year", "value", "indicator_code"]
    )
    if not frame.empty:
        frame = frame.sort_values("year").reset_index(drop=True)
    return frame


def fetch_indicator_data(indicator_code: str) -> pd.DataFrame:
    """Fetch annual observations for one configured Uzbekistan indicator."""
    if indicator_code not in INDICATORS:
        raise ValueError(f"Unsupported indicator: {indicator_code}")

    url = f"{API_BASE}/{indicator_code}"
    response = requests.get(
        url,
        params={
            "format": "json",
            "per_page": 100,
            "date": f"{START_YEAR}:{END_YEAR}",
        },
        headers={"User-Agent": "Green-Uzbekistan-Environmental-Data-Explorer/1.0"},
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    frame = parse_world_bank_response(response.json(), indicator_code)
    if not frame.empty:
        frame["indicator_name"] = INDICATORS[indicator_code]["label"]
        frame["unit"] = INDICATORS[indicator_code]["unit"]
        frame["source"] = "World Bank Indicators API"
        frame["source_url"] = INDICATORS[indicator_code]["source_url"]
    return frame
