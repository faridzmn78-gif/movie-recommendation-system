# 🎬 Movie Recommendation System

A Movie Recommendation System built using **Content-Based Filtering** and deployed with **FastAPI**. This project recommends similar movies based on genre similarity using the MovieLens dataset and demonstrates practical machine learning deployment through a REST API.

---

## 🚀 Features

* Content-Based Movie Recommendation
* Similar Movie Discovery
* Cosine Similarity Search
* FastAPI REST API
* Interactive Swagger Documentation
* Dockerized Application
* MovieLens Dataset Integration

---

## 🎯 Key Skills Demonstrated

* Recommendation Systems
* Content-Based Filtering
* Similarity Search
* Feature Engineering
* FastAPI Development
* Docker Containerization
* REST API Design

---

## 📊 Dataset

This project uses the **MovieLens Dataset**, containing:

* Movie Titles
* Genres
* User Ratings

The recommendation engine analyzes movie genres and computes similarity scores to generate personalized recommendations.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* TF-IDF Vectorizer
* Cosine Similarity
* FastAPI
* Uvicorn
* Docker

---

## 📁 Project Structure

```text
movie-recommendation-system/

├── api/
│   └── app.py
│
├── data/
│   ├── movies.csv
│   └── ratings.csv
│
├── notebooks/
│   └── movie_recommender_system.ipynb
│
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/faridzmn78-gif/movie-recommendation-system.git

cd movie-recommendation-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the API

Navigate to the API folder:

```bash
cd api
```

Start FastAPI:

```bash
python -m uvicorn app:app --reload
```

API will be available at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 🎬 API Example

### Request

**POST** `/recommend`

```json
{
  "title": "Toy Story (1995)",
  "top_n": 5
}
```

### Response

```json
{
  "movie": "Toy Story (1995)",
  "recommendations": [
    "Jumanji (1995)",
    "GoldenEye (1995)",
    "Heat (1995)",
    "Sabrina (1995)",
    "Father of the Bride Part II (1995)"
  ]
}
```

---

## 🧠 Recommendation Method

The recommendation engine follows these steps:

1. Extract movie genres
2. Transform genres using TF-IDF Vectorization
3. Calculate similarity scores using Cosine Similarity
4. Rank movies by similarity score
5. Return the most relevant recommendations

This approach enables efficient and scalable movie recommendations based on content characteristics.

---

## 🐳 Docker

Build Docker image:

```bash
docker build -t movie-recommendation-api .
```

Run Docker container:

```bash
docker run -p 8000:8000 movie-recommendation-api
```

---

## 📈 Future Improvements

* Collaborative Filtering
* Hybrid Recommendation System
* User-Based Recommendations
* Deep Learning Recommenders
* Movie Poster Integration
* Streamlit Dashboard
* Cloud Deployment (Render / Railway / AWS)

---

## 📌 Project Highlights

* End-to-End Machine Learning Project
* Real-World Recommendation System
* API Deployment with FastAPI
* Containerized with Docker
* Production-Oriented Project Structure
* Suitable for Data Science and Machine Learning Portfolios

---

## 👨‍💻 Author

**Farid Zaman**

GitHub: https://github.com/faridzmn78-gif
