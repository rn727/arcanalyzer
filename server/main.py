from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from supabase import create_client
import os

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = (
    create_client(SUPABASE_URL, SUPABASE_KEY)
    if SUPABASE_URL and SUPABASE_KEY
    else None
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Review(BaseModel):
    rating: int
    text: str


class Arc(BaseModel):
    name: str
    avgRating: float
    reviews: list[Review]


PATH_PREFIX = ""


def get_arc_from_supabase(key: str):
    if supabase is None:
        raise RuntimeError("Missing Supabase environment variables")

    arc_result = (
        supabase
        .table("arcs")
        .select("key, name, avg_rating")
        .eq("key", key)
        .execute()
    )

    if not arc_result.data:
        return None

    arc_row = arc_result.data[0]

    reviews_result = (
        supabase
        .table("reviews")
        .select("rating, text")
        .eq("arc_key", key)
        .order("id")
        .execute()
    )

    reviews = [
        Review(rating=review["rating"], text=review["text"])
        for review in reviews_result.data
    ]

    return Arc(
        name=arc_row["name"],
        avgRating=float(arc_row["avg_rating"]),
        reviews=reviews,
    )


@app.get(PATH_PREFIX + "/arc/{arc_name}")
async def getArc(arc_name: str):
    key = arc_name.lower()
    arc = get_arc_from_supabase(key)

    if arc is None:
        raise HTTPException(status_code=404, detail="Arc not found")

    return arc


@app.post(PATH_PREFIX + "/rate/{arc_name}")
async def addRating(arc_name: str, rating: int = 10, text: str = ""):
    key = arc_name.lower()
    arc = get_arc_from_supabase(key)

    if arc is None:
        raise HTTPException(status_code=404, detail="Arc not found")

    if len(text) > 500:
        raise HTTPException(
            status_code=422,
            detail="Review cannot exceed 500 characters",
        )

    if text and not text.strip():
        raise HTTPException(
            status_code=422,
            detail="Review text cannot be blank",
        )

    total_reviews = len(arc.reviews) + 1
    current_sum = arc.avgRating * len(arc.reviews)
    new_average = (current_sum + rating) / total_reviews

    supabase.table("reviews").insert({
    "arc_key": key,
    "rating": rating,
    "text": text,
    }, returning="minimal").execute()

    supabase.table("arcs").update({
        "avg_rating": new_average,
    }).eq("key", key).execute()

    arc.avgRating = new_average
    arc.reviews.append(Review(rating=rating, text=text))

    return arc



@app.post(PATH_PREFIX + "/report/{arc_name}")
async def submitReport(arc_name: str, review_index: int, details: str):
    key = arc_name.lower()
    arc = get_arc_from_supabase(key)

    if arc is None:
        raise HTTPException(status_code=404, detail="Arc not found")

    if review_index < 0 or review_index >= len(arc.reviews):
        raise HTTPException(status_code=404, detail="Review not found")

    if not details.strip():
        raise HTTPException(
            status_code=422,
            detail="Report details cannot be empty",
        )

    report = {
        "arc": key,
        "review_index": review_index,
        "review": arc.reviews[review_index],
        "details": details,
    }

    supabase.table("reports").insert({
    "arc_key": key,
    "review_index": review_index,
    "details": details,
    "status": "PENDING"
    }, returning="minimal").execute()

    return report
    
@app.get(PATH_PREFIX + "/reports")
async def getReports():
    if supabase is None:
        raise RuntimeError("Missing Supabase environment variables")

    reports_result = (
        supabase
        .table("reports")
        .select("id, arc_key, review_index, details, status")
        .order("id")
        .execute()
    )

    return reports_result.data