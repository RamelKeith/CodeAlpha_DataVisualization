from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

def load_dataset(csv_path: Path) -> pd.DataFrame:
    """Loads the scraped CSV dataset and normalizes the price column name."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found at: {csv_path}")

    df = pd.read_csv(csv_path)
    if "price_gbp" not in df.columns and "price" in df.columns:
        df["price_gbp"] = df["price"]
    return df

def generate_visualizations(df: pd.DataFrame, output_dir: Path) -> None:
    """Generates and saves three clean EDA charts for Task 3."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Price Distribution (Histogram + KDE)
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df, x="price_gbp", bins=10, kde=True, ax=ax, color="#2b5c8f")
    mean_price = df["price_gbp"].mean()
    median_price = df["price_gbp"].median()
    ax.axvline(mean_price, color="#c0392b", linestyle='--', linewidth=1.5, label=f"Mean ({mean_price:.2f})")
    ax.axvline(median_price, color="#27ae60", linestyle=':', linewidth=1.8, label=f"Median ({median_price:.2f})")
    ax.set_title("Catalog Price Distribution (60 Items)", fontsize=13, weight='bold')
    ax.set_xlabel("Price")
    ax.set_ylabel("Item Count")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_dir / "01_price_distribution.png", dpi=150)
    plt.close(fig)

    # 2. Item Count by Star Rating
    fig, ax = plt.subplots(figsize=(8, 5))
    rating_order = sorted(df["rating"].unique())
    sns.countplot(data=df, x="rating", hue="rating", order=rating_order, ax=ax, palette="Blues_d", legend=False)
    ax.set_title("Item Count by Star Rating", fontsize=13, weight='bold')
    ax.set_xlabel("Star Rating")
    ax.set_ylabel("Number of Items")
    for container in ax.containers:
        ax.bar_label(container, padding=3)
    fig.tight_layout()
    fig.savefig(output_dir / "02_item_count_by_rating.png", dpi=150)
    plt.close(fig)

    # 3 Price Spread Across Star Ratings (Boxplot)
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x="rating", y="price_gbp", hue="rating", order=rating_order, ax=ax, palette="Set2", legend=False)
    sns.stripplot(data=df, x="rating", y="price_gbp", order=rating_order, ax=ax, color="#222222", alpha=0.55, size=4)
    ax.set_title("Price Spread by Star Ratings", fontsize=13, weight='bold')
    ax.set_xlabel("Star Rating")
    ax.set_ylabel("Price")
    fig.tight_layout()
    fig.savefig(output_dir / "03_price_by_rating.png", dpi=150)
    plt.close(fig)

    print(f"Saved charts to {output_dir}:")
    for chart_name in [
        "01_price_distribution.png",
        "02_item_count_by_rating.png",
        "03_price_by_rating.png"
    ]:
        print(f"  - {chart_name}")

if __name__ == "__main__":
    # Define paths
    base_dir = Path(__file__).resolve().parent
    dataset_file = base_dir / "scraped_dataset.csv"
    charts_dir = base_dir / "charts"

    df = load_dataset(dataset_file)
    generate_visualizations(df, charts_dir)