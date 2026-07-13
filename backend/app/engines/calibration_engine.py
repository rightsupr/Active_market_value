import pandas as pd
from scipy import stats

def compare_calibration(model: pd.DataFrame, external: pd.DataFrame, threshold_pct: float = 4.3) -> dict:
    merged = model.merge(external, on="date", how="inner")
    if merged.empty:
        return {"sample_count": 0}
    a = merged["amv_pct"].astype(float); b = merged["external_pct"].astype(float)
    direction_accuracy = float(((a > 0) == (b > 0)).mean())
    pearson = float(a.corr(b)) if len(merged) > 1 else None
    spearman = float(stats.spearmanr(a, b).statistic) if len(merged) > 1 else None
    model_events = a * 100 >= threshold_pct; ext_events = b * 100 >= threshold_pct
    tp = int((model_events & ext_events).sum()); fp = int((model_events & ~ext_events).sum()); fn = int((~model_events & ext_events).sum())
    return {"sample_count": int(len(merged)), "pearson_corr": pearson, "spearman_corr": spearman, "direction_accuracy": direction_accuracy, "event_precision": tp / (tp + fp) if tp + fp else None, "event_recall": tp / (tp + fn) if tp + fn else None}
