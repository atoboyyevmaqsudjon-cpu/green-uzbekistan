from pathlib import Path
import sys

# Ensure the repository root is importable when pytest runs from different
# working directories or CI runners.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from data import parse_world_bank_response


def test_parses_valid_observations_and_sorts_by_year():
    payload = [
        {"page": 1, "pages": 1, "total": 3},
        [
            {"date": "2020", "value": 1.5},
            {"date": "2018", "value": 1.2},
            {"date": "2019", "value": None},
        ],
    ]

    result = parse_world_bank_response(payload, "TEST.CODE")

    assert result["year"].tolist() == [2018, 2020]
    assert result["value"].tolist() == [1.2, 1.5]
    assert result["indicator_code"].unique().tolist() == ["TEST.CODE"]


def test_empty_observations_return_empty_dataframe():
    result = parse_world_bank_response(
        [{"page": 1, "pages": 1, "total": 0}, None],
        "TEST.CODE",
    )

    assert result.empty
    assert list(result.columns) == ["year", "value", "indicator_code"]


def test_invalid_response_raises_value_error():
    try:
        parse_world_bank_response({"unexpected": "object"}, "TEST.CODE")
    except ValueError as exc:
        assert "Unexpected" in str(exc)
    else:
        raise AssertionError("Expected ValueError for invalid response")


def test_api_error_envelope_is_reported_clearly():
    payload = [
        {
            "message": [
                {
                    "id": "175",
                    "key": "Series Archived",
                    "value": "The requested series has been archived.",
                }
            ]
        }
    ]

    try:
        parse_world_bank_response(payload, "OLD.CODE")
    except ValueError as exc:
        assert "World Bank API error" in str(exc)
        assert "archived" in str(exc).lower()
    else:
        raise AssertionError("Expected a clear API error for an archived series")
