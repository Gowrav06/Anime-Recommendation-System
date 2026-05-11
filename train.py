from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
import json

import numpy as np
import pandas as pd

from src.data_pipeline import DataConfig, build_live_dataset
from src.features import build_feature_matrix, cosine_dense_input
from src.models import train_model_pack


def main() -> None:
    output_dir = Path("artifacts")
    output_dir.mkdir(parents=True, exist_ok=True)

    anime_df, trending_df, edges_df = build_live_dataset(DataConfig(max_pages=8, sleep_seconds=0.35))
    feature_matrix, _artifacts, processed_df = build_feature_matrix(anime_df)
    feature_array = cosine_dense_input(feature_matrix)

    model_pack = train_model_pack(feature_array)

    processed_df.to_parquet(output_dir / "anime.parquet", index=False)
    trending_df.to_parquet(output_dir / "trending.parquet", index=False)
    edges_df.to_parquet(output_dir / "edges.parquet", index=False)
    np.save(output_dir / "feature_array.npy", feature_array)
    np.save(output_dir / "cosine.npy", model_pack.cosine_sim)
    np.save(output_dir / "deep_embeddings.npy", model_pack.deep_embeddings)
    with open(output_dir / "meta.json", "w", encoding="utf-8") as f:
        json.dump(asdict(DataConfig(max_pages=8, sleep_seconds=0.35)), f, indent=2)

    print("Training complete. Artifacts written to ./artifacts")


if __name__ == "__main__":
    main()
