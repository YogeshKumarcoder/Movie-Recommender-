# 🎬 Movie Recommender System

A content-based movie recommendation system that suggests similar movies based on your selection — complete with poster previews powered by the TMDB API.

🚀 **Live Demo:** [Try it on HuggingFace Spaces](https://huggingface.co/spaces/Yogesh-Kumar-123/movie-recommender)

---

## 📌 What It Does

Select any movie and instantly get **5 similar movie recommendations** with their posters — all powered by a machine learning similarity model trained on 5000+ movies.

---

## 🧠 How It Works (ML Pipeline)

```
Raw Movie Data (TMDB 5000 Dataset)
        ↓
Feature Extraction (genres, cast, crew, keywords, overview)
        ↓
Text Vectorization (Bag of Words / CountVectorizer)
        ↓
Cosine Similarity Matrix (5000 x 5000)
        ↓
Top-5 Similar Movies → Fetch Posters via TMDB API
        ↓
Streamlit UI → Deployed on HuggingFace Spaces
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.9 |
| ML / Data | Scikit-learn, Pandas, NumPy |
| Similarity | Cosine Similarity (Content-Based Filtering) |
| Frontend | Streamlit |
| API | TMDB API (movie posters) |
| Deployment | HuggingFace Spaces (Docker) |
| Version Control | Git + GitHub |

---

## 📂 Project Structure

```
Movie-Recommender/
├── app.py               # Main Streamlit application
├── main.py              # ML pipeline (feature extraction + similarity)
├── movies.pkl           # Processed movie dataset
├── movies_dict.pkl      # Movie metadata dictionary
├── similarity.pkl       # Precomputed cosine similarity matrix (92MB)
├── poster_cache.pkl     # Cached poster URLs
├── requirements.txt     # Python dependencies
├── Procfile             # Server configuration
└── setup.sh             # Environment setup
```

---

## 🚀 Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/YogeshKumarcoder/Movie-Recommender-
cd Movie-Recommender-

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your TMDB API key
echo "TMDB_API_KEY=your_api_key_here" > .env

# 4. Run the app
streamlit run app.py
```

> Get your free TMDB API key at [themoviedb.org](https://www.themoviedb.org/settings/api)

---

## 📊 Dataset

- **Source:** TMDB 5000 Movies Dataset
- **Size:** 5000+ movies
- **Features used:** genres, cast, crew, keywords, movie overview

---

## 💡 Key ML Concepts Used

- **Content-Based Filtering** — recommends movies similar to the selected one
- **Bag of Words (CountVectorizer)** — converts text features into numerical vectors
- **Cosine Similarity** — measures angle between vectors to find most similar movies
- **Pickle Serialization** — stores precomputed similarity matrix for fast inference

---

## 🔮 Future Improvements

- [ ] Add Collaborative Filtering (user-based recommendations)
- [ ] Hybrid model (content + collaborative)
- [ ] User rating integration
- [ ] Multilingual support

---

## 👨‍💻 Author

**Yogesh Kumar**
- GitHub: [@YogeshKumarcoder](https://github.com/YogeshKumarcoder)
- Live App: [HuggingFace Spaces](https://huggingface.co/spaces/Yogesh-Kumar-123/movie-recommender)
