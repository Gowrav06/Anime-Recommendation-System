from __future__ import annotations

import pandas as pd
import streamlit as st

from src.data_pipeline import DataConfig, build_live_dataset
from src.experiments import run_threshold_experiments
from src.features import build_feature_matrix, cosine_dense_input
from src.models import train_model_pack
from src.recommender import RecommendationConfig, evaluate_retrieval_at_k, recommend_anime


st.set_page_config(page_title="Anime Recommender", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=IBM+Plex+Mono:wght@400;600&display=swap');

    .stApp {
        background: #ffe66d;
        color: #0b0b0b;
        font-family: 'IBM Plex Mono', monospace;
    }
    [data-testid="stHeader"] {
        background: rgba(0, 0, 0, 0);
    }
    [data-testid="stSidebar"] {
        background: #ff9f1c;
        border-right: 4px solid #0b0b0b;
    }
    [data-testid="stToolbar"] {
        right: 12px;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    .hero-panel {
        border: 4px solid #0b0b0b;
        border-radius: 0;
        padding: 18px 22px;
        background: #2ec4b6;
        box-shadow: 10px 10px 0 #0b0b0b;
        margin-bottom: 20px;
    }
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        color: #0b0b0b;
        margin: 0;
        font-size: 2rem;
        font-weight: 700;
        letter-spacing: 0;
        text-transform: uppercase;
    }
    .hero-sub {
        margin-top: 8px;
        color: #111111;
        font-size: 0.95rem;
        line-height: 1.35rem;
    }
    .section-title {
        font-family: 'Space Grotesk', sans-serif;
        color: #0b0b0b;
        letter-spacing: 0;
        font-size: 1.1rem;
        margin: 14px 0 10px 0;
        text-transform: uppercase;
    }
    .retro-card {
        border: 3px solid #0b0b0b;
        border-radius: 0;
        padding: 14px;
        background: #f7f7ff;
        box-shadow: 7px 7px 0 #0b0b0b;
        margin-bottom: 12px;
    }
    .card-title {
        color: #0b0b0b;
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 6px;
        line-height: 1.2rem;
        font-family: 'Space Grotesk', sans-serif;
    }
    .card-meta {
        color: #222;
        font-size: 0.86rem;
        line-height: 1.25rem;
    }
    .chip-row {
        margin-top: 8px;
        display: flex;
        gap: 8px;
        flex-wrap: wrap;
    }
    .chip {
        border: 2px solid #0b0b0b;
        border-radius: 0;
        padding: 2px 8px;
        font-size: 0.75rem;
        color: #0b0b0b;
        background: #ff5d8f;
        font-weight: 600;
    }
    .control-note {
        color: #0b0b0b;
        font-size: 0.85rem;
        margin-top: 3px;
    }
    .kpi-grid {
        border: 3px solid #0b0b0b;
        border-radius: 0;
        padding: 8px 10px 4px 10px;
        background: #ffffff;
        margin: 8px 0 12px 0;
        box-shadow: 8px 8px 0 #0b0b0b;
    }
    .brutal-badge {
        display: inline-block;
        border: 3px solid #0b0b0b;
        background: #ffffff;
        color: #0b0b0b;
        padding: 6px 10px;
        font-weight: 700;
        text-transform: uppercase;
        box-shadow: 5px 5px 0 #0b0b0b;
        margin-top: 8px;
        font-size: 0.75rem;
    }
    div[data-baseweb="select"] > div {
        border: 3px solid #0b0b0b !important;
        border-radius: 0 !important;
        box-shadow: 5px 5px 0 #0b0b0b !important;
        background: #ffffff !important;
    }
    div[data-testid="stMetric"] {
        border: 3px solid #0b0b0b;
        border-radius: 0;
        background: #cbf3f0;
        padding: 8px;
        box-shadow: 5px 5px 0 #0b0b0b;
    }
    .stSlider > div > div {
        color: #0b0b0b !important;
    }
    .stProgress > div > div > div {
        background: #ff5d8f;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-panel">
        <h1 class="hero-title">Neobrutalist Anime Recommender</h1>
        <div class="hero-sub">
            Hard shadows. Loud color blocks. Punchy cards.
            Live anime intelligence with hybrid AI, threshold tuning, and real-time trending radar.
        </div>
        <div class="brutal-badge">Style: Neobrutalism</div>
    </div>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner=True, ttl=3600)
def get_live_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    return build_live_dataset(DataConfig(max_pages=8, sleep_seconds=0.35))


@st.cache_resource(show_spinner=True)
def train_models_live(anime_df: pd.DataFrame):
    feature_matrix, _artifacts, clean_df = build_feature_matrix(anime_df)
    feature_array = cosine_dense_input(feature_matrix)
    model_pack = train_model_pack(feature_array)
    return clean_df, model_pack


with st.spinner("Pulling live anime feeds and training hybrid models..."):
    anime_df, trending_df, _edges_df = get_live_data()
    clean_df, model_pack = train_models_live(anime_df)

left, right = st.columns([2, 1], gap="large")

with left:
    st.markdown("<div class='section-title'>Mission Control</div>", unsafe_allow_html=True)
    anime_titles = sorted(clean_df["title"].dropna().unique().tolist())
    target = st.selectbox("Choose target anime", anime_titles)

    col_a, col_b = st.columns(2)
    with col_a:
        min_similarity = st.slider("Similarity threshold", 0.10, 0.95, 0.35, 0.05)
        st.markdown("<div class='control-note'>Higher threshold = stricter similarity quality.</div>", unsafe_allow_html=True)
    with col_b:
        top_k = st.slider("Recommendation list size", 5, 25, 12, 1)
        st.markdown("<div class='control-note'>Choose how many anime cards to surface.</div>", unsafe_allow_html=True)

    config = RecommendationConfig(top_k=top_k, min_similarity=min_similarity)
    recs = recommend_anime(target, clean_df, model_pack, config)
    metrics = evaluate_retrieval_at_k(clean_df, recs, k=top_k)
    target_idx = clean_df.index[clean_df["title"] == target][0]
    threshold_df = run_threshold_experiments(clean_df, model_pack, int(target_idx), top_k=top_k)

    st.markdown("<div class='section-title'>Recommended Anime</div>", unsafe_allow_html=True)
    if recs.empty:
        st.warning("No recommendations passed the threshold. Lower the threshold to get more results.")
    else:
        for _, row in recs.iterrows():
            similarity = float(row.get("hybrid_similarity", 0.0))
            similarity_pct = int(max(0, min(100, round(similarity * 100))))
            st.markdown(
                f"""
                <div class="retro-card">
                    <div class="card-title">{row.get("title", "Unknown Anime")}</div>
                    <div class="card-meta">
                        MAL Score: {row.get("score", "N/A")} | Rank: {row.get("rank", "N/A")} | Popularity: {row.get("popularity", "N/A")}
                    </div>
                    <div class="chip-row">
                        <span class="chip">Hybrid Similarity: {similarity:.3f}</span>
                        <span class="chip">Match Strength: {similarity_pct}%</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress(similarity_pct / 100)

    st.markdown("<div class='kpi-grid'>", unsafe_allow_html=True)
    metric_cols = st.columns(3, gap="medium")
    metric_cols[0].metric("Catalog Coverage", f"{metrics['coverage']:.2%}")
    metric_cols[1].metric("Average MAL Score", f"{metrics['avg_score']:.2f}")
    metric_cols[2].metric("Top K", int(metrics["top_k"]))
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Threshold Experiment</div>", unsafe_allow_html=True)
    st.line_chart(threshold_df.set_index("threshold")[["list_size", "avg_score"]])
    with st.expander("Show experiment table"):
        st.dataframe(threshold_df, use_container_width=True)

with right:
    st.markdown("<div class='section-title'>Trending Now</div>", unsafe_allow_html=True)
    if trending_df.empty:
        st.info("Trending feed is temporarily unavailable.")
    else:
        top_trending = trending_df.sort_values(["score", "members"], ascending=False).head(12)
        for _, row in top_trending.iterrows():
            st.markdown(
                f"""
                <div class="retro-card">
                    <div class="card-title">{row.get("title", "Unknown")}</div>
                    <div class="card-meta">
                        Score: {row.get("score", "N/A")} | Members: {row.get("members", "N/A")}<br/>
                        Popularity Rank: {row.get("popularity", "N/A")}
                    </div>
                    <div class="chip-row">
                        <span class="chip">Trending</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.caption("Model stack: TF-IDF + metadata cosine + KNN + deep autoencoder embeddings with hybrid score fusion.")
