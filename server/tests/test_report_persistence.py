from pathlib import Path
import re
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient

import main
from main import Arc, Review


client = TestClient(main.app)


# PR5 AC2 prerequisite:
# A database initialized from the repository schema needs a reports table.
# This checks the schema file, not SQL execution or live persistence.
def test_repository_schema_defines_reports_table():
    repo_root = Path(__file__).resolve().parents[2]
    schema_path = repo_root / "supabase" / "schema.sql"
    schema = schema_path.read_text(encoding="utf-8")

    # Ignore SQL comments so a commented-out definition does not pass.
    schema = re.sub(r"/\*.*?\*/", "", schema, flags=re.DOTALL)
    schema = re.sub(r"--[^\n]*", "", schema)

    reports_definition = re.search(
        r"\bCREATE\s+TABLE\s+"
        r"(?:IF\s+NOT\s+EXISTS\s+)?"
        r"public\.reports\s*\(",
        schema,
        flags=re.IGNORECASE,
    )

    assert reports_definition is not None, (
        "supabase/schema.sql does not define public.reports. "
        "A database initialized from this schema cannot store reports."
    )


@pytest.fixture
def report_storage(monkeypatch):
    arc = Arc(
        name="Your Name",
        avgRating=10,
        reviews=[
            Review(rating=10, text="unbelievable.")
        ],
    )

    monkeypatch.setattr(
        main,
        "get_arc_from_supabase",
        lambda key: arc if key == "yourname" else None,
    )

    fake_client = Mock()
    fake_table = Mock()

    fake_client.table.return_value = fake_table
    fake_table.insert.return_value.execute.return_value = (
        SimpleNamespace(data=[])
    )

    monkeypatch.setattr(main, "supabase", fake_client)

    return fake_client, fake_table


# PR5 AC1:
# Users can submit a report for an existing review.
# Also checks the write request used for AC2's persistent storage.
def test_valid_report_is_saved_to_reports_table(report_storage):
    fake_client, fake_table = report_storage

    response = client.post(
        "/report/yourname",
        params={
            "review_index": 0,
            "details": "Inappropriate content",
        },
    )

    assert response.status_code == 200

    fake_client.table.assert_called_once_with("reports")
    fake_table.insert.assert_called_once_with({
    "arc_key": "yourname",
    "review_index": 0,
    "details": "Inappropriate content",
    "status": "PENDING",
    }, returning="minimal")
    fake_table.insert.return_value.execute.assert_called_once()


# PR5 AC4:
# Invalid reports are rejected and are not saved.
def test_blank_report_is_not_saved(report_storage):
    fake_client, fake_table = report_storage

    response = client.post(
        "/report/yourname",
        params={
            "review_index": 0,
            "details": "   ",
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Report details cannot be empty"

    fake_client.table.assert_not_called()
    fake_table.insert.assert_not_called()


# PR5 AC4:
# Invalid reports are rejected and are not saved.
@pytest.mark.parametrize("review_index", [-1, 99])
def test_invalid_review_is_not_saved(report_storage, review_index):
    fake_client, fake_table = report_storage

    response = client.post(
        "/report/yourname",
        params={
            "review_index": review_index,
            "details": "Inappropriate content",
        },
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Review not found"

    fake_client.table.assert_not_called()
    fake_table.insert.assert_not_called()