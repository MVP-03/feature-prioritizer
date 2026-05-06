import pandas as pd
from prioritizer.models import Feature


RICE_COLS = {"feature", "reach", "impact", "confidence", "effort"}
ICE_COLS = {"feature", "impact", "confidence", "ease"}


def load_features(path: str, framework: str) -> list[Feature]:
    df = pd.read_csv(path)
    df.columns = [c.strip().lower() for c in df.columns]

    required = RICE_COLS if framework == "rice" else ICE_COLS
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns for {framework.upper()}: {missing}")

    features = []
    for _, row in df.iterrows():
        f = Feature(
            name=str(row.get("feature", "")),
            notes=str(row.get("notes", "")),
            reach=float(row.get("reach", 0)),
            impact=float(row.get("impact", 0)),
            confidence=float(row.get("confidence", 0)),
            effort=float(row.get("effort", 1)),
            ease=float(row.get("ease", 0)),
        )
        features.append(f)

    return features


def rank(features: list[Feature], framework: str) -> list[Feature]:
    key = "rice_score" if framework == "rice" else "ice_score"
    return sorted(features, key=lambda f: getattr(f, key), reverse=True)


def to_dataframe(features: list[Feature], framework: str) -> pd.DataFrame:
    score_col = "rice_score" if framework == "rice" else "ice_score"
    rows = []
    for i, f in enumerate(features, start=1):
        row = {
            "rank": i,
            "feature": f.name,
            f"{framework}_score": getattr(f, score_col),
            "effort": f.effort,
            "notes": f.notes,
        }
        rows.append(row)
    return pd.DataFrame(rows)
