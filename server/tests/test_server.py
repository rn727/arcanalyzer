from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient

import main
from main import Arc, Review


client = TestClient(main.app)


@pytest.fixture(autouse=True)
def fake_supabase(monkeypatch):
    arc = Arc(
        name="Your Name",
        avgRating=10,
        reviews=[Review(rating=10, text="unbelievable.")],
    )

    monkeypatch.setattr(
        main,
        "get_arc_from_supabase",
        lambda key: arc if key == "yourname" else None,
    )

    fake_client = Mock()
    fake_table = Mock()

    fake_client.table.return_value = fake_table
    fake_table.insert.return_value.execute.return_value = SimpleNamespace(
        data=[]
    )
    fake_table.update.return_value.eq.return_value.execute.return_value = (
        SimpleNamespace(data=[])
    )

    monkeypatch.setattr(main, "supabase", fake_client)

    return arc


def test_add_rating_updates_average_and_appends_review(fake_supabase):
    response = client.post("/rate/yourname", params={"rating": 4})

    assert response.status_code == 200
    body = response.json()
    assert body["avgRating"] == 7
    assert body["reviews"][-1] == {"rating": 4, "text": ""}
    assert len(fake_supabase.reviews) == 2


def test_add_rating_is_case_insensitive(fake_supabase):
    response = client.post("/rate/YourName", params={"rating": 0})

    assert response.status_code == 200
    assert response.json()["avgRating"] == 5


def test_add_rating_defaults_to_10(fake_supabase):
    response = client.post("/rate/yourname")

    assert response.status_code == 200
    assert response.json()["avgRating"] == 10
    assert response.json()["reviews"][-1]["rating"] == 10


def test_add_rating_unknown_arc_404(fake_supabase):
    response = client.post("/rate/nope", params={"rating": 5})

    assert response.status_code == 404
    assert response.json()["detail"] == "Arc not found"


def test_add_rating_rejects_non_int(fake_supabase):
    response = client.post("/rate/yourname", params={"rating": "abc"})

    assert response.status_code == 422


def test_rejects_review_over_500_characters(fake_supabase):
    original_count = len(fake_supabase.reviews)
    original_average = fake_supabase.avgRating

    response = client.post(
        "/rate/yourname",
        params={"rating": 5, "text": "a" * 501},
    )

    assert response.status_code == 422
    assert len(fake_supabase.reviews) == original_count
    assert fake_supabase.avgRating == original_average


def test_accepts_review_of_exactly_500_characters(fake_supabase):
    response = client.post(
        "/rate/yourname",
        params={"rating": 5, "text": "a" * 500},
    )

    assert response.status_code == 200
    assert response.json()["reviews"][-1]["text"] == "a" * 500


def test_rejects_whitespace_only_review(fake_supabase):
    response = client.post(
        "/rate/yourname",
        params={"rating": 5, "text": "   "},
    )

    assert response.status_code == 422


def test_report_endpoint_exists(fake_supabase):
    response = client.post(
        "/report/yourname",
        params={
            "review_index": 0,
            "details": "Inappropriate content",
        },
    )

    assert response.status_code == 200

    # Moderators can retrieve submitted reports

def test_get_reports_returns_submitted_reports(fake_supabase):
    reports = [
        {
            "id": 1,
            "arc_key": "yourname",
            "review_index": 0,
            "details": "Inappropriate content",
            "status": "PENDING",
        }
    ]

    main.supabase.table.return_value.select.return_value.order.return_value.execute.return_value = (
        SimpleNamespace(data=reports)
    )

    response = client.get("/reports")

    assert response.status_code == 200
    assert response.json() == reports


# The endpoint returns an empty list when there are no reports.
def test_get_reports_returns_empty_list_when_no_reports(fake_supabase):
    main.supabase.table.return_value.select.return_value.order.return_value.execute.return_value = (
        SimpleNamespace(data=[])
    )

    response = client.get("/reports")

    assert response.status_code == 200
    assert response.json() == []