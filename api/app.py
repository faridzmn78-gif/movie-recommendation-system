from pathlib import Path

import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==================================================
# FastAPI App
# ==================================================

app = FastAPI(
    title="Movie Recommendation API",
    description="Recommend similar movies using Content-Based Filtering",
    version="1.0"
)

# ==================================================
# Load Data
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

movies_df = pd.read_csv(
    BASE_DIR / "data" / "movies.csv"
)

# ==================================================
# Feature Engineering
# ==================================================

movies_df["genres"] = movies_df["genres"].fillna("")

tfidf = TfidfVectorizer(stop_words="english")

tfidf_matrix = tfidf.fit_transform(
    movies_df["genres"]
)

cosine_sim = cosine_similarity(tfidf_matrix)

indices = pd.Series(
    movies_df.index,
    index=movies_df["title"]
).drop_duplicates()


# ==================================================
# Input Schema
# ==================================================

class MovieRequest(BaseModel):

    title: str = Field(
        ...,
        description="Movie title"
    )

    top_n: int = Field(
        default=10,
        ge=1,
        le=20,
        description="Number of recommendations"
    )


# ==================================================
# Recommendation Function
# ==================================================

def recommend_movies(title: str, top_n: int = 10):

    if title not in indices:

        raise HTTPException(
            status_code=404,
            detail=f"Movie '{title}' not found"
        )

    idx = indices[title]

    sim_scores = list(
        enumerate(cosine_sim[idx])
    )

    sim_scores = sorted(
        sim_scores,
        key=lambda x: x[1],
        reverse=True
    )

    sim_scores = sim_scores[1 : top_n + 1]

    movie_indices = [
        i[0] for i in sim_scores
    ]

    recommendations = movies_df.iloc[
        movie_indices
    ]["title"].tolist()

    return recommendations


# ==================================================
# Routes
# ==================================================

@app.get("/")
def home():

    return {
        "message": "Movie Recommendation API is running"
    }


@app.post("/recommend")
def recommend(data: MovieRequest):

    recommendations = recommend_movies(
        data.title,
        data.top_n
    )

    return {
        "movie": data.title,
        "recommendations": recommendations
    }