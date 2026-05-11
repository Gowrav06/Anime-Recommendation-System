# Retro Anime Recommender (Top-Class Hybrid)

This project builds an anime recommendation system with live data, hybrid similarity modeling, and a retro UI.

## What makes it stand out

- **Real-time data** from Jikan API (top anime + current season trending + recommendation graph edges).
- **Strong preprocessing** with missing-value handling, mixed feature fusion, and normalization.
- **Hybrid recommendation engine**:
  - Content-based cosine similarity
  - Deep autoencoder embeddings (PyTorch)
  - KNN retrieval on learned embedding space
  - Weighted fusion for robust recommendations
- **Retro UX** using Streamlit with neon card styling and interactive threshold tuning.

## Project structure

- `src/data_pipeline.py`: live API ingestion and dataset cleaning.
- `src/features.py`: text + metadata feature extraction.
- `src/models.py`: classical and deep model training.
- `src/recommender.py`: recommendation logic, thresholding, and evaluation helpers.
- `app.py`: interactive UI for recommendations and trending view.
- `train.py`: batch training script that saves artifacts.

## Setup

```bash
pip install -r requirements.txt
```

## Run app

```bash
streamlit run app.py
```

## Train batch artifacts

```bash
python train.py
```

## Improvement ideas for even higher accuracy

- Replace shallow autoencoder with contrastive Siamese/BERT-style embedding over synopsis + graph pairs.
- Use edge weights from recommendation votes as supervision for learning-to-rank.
- Add online feedback loop (likes/skips) and retrain user-personalized embeddings.
- Add multilingual synopsis embedding model for better semantic matching.
