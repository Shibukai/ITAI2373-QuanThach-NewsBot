"""Visualization helpers for NewsBot 2.0."""
import matplotlib.pyplot as plt


def plot_category_counts(counts: dict, output_path: str = None):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(list(counts.keys()), list(counts.values()), color="#1e3a5f")
    ax.set_title("Articles by Category")
    ax.set_ylabel("Count")
    plt.tight_layout()
    if output_path:
        fig.savefig(output_path, dpi=150)
    return fig
