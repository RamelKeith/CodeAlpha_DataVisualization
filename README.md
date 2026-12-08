# CodeAlpha Data Visualization (`CodeAlpha_DataVisualization`)

A Python data visualization script built with `matplotlib`, `seaborn`, and `pandas` for the 2026 CodeAlpha Data Analytics Internship. It loads the cleaned catalog dataset, normalizes price fields, and generates publication-ready charts saved to `charts/`.

## Overview
- **Input Dataset:** `scraped_dataset.csv` (60 catalog records with `title`, `price`, `rating`, and `in_stock`).
- **Dual-Purpose Design:** Built with modular loading and plotting functions so visual distribution and spread checks can support both data reporting and simulation/engine diagnostics.

## Generated Visualizations (`charts/`)
- **`01_price_distribution.png`:** Histogram (`10` bins) with a Kernel Density Estimate (KDE) curve and vertical reference lines marking the **mean** (dashed) and **median** (dotted).
- **`02_item_count_by_rating.png`:** Bar count plot across star ratings (`1`–`5`) with direct count labels above each bar.
- **`03_price_by_rating.png`:** Boxplot paired with a stripplot overlay showing price quartiles, medians, and individual item points across each star rating tier.

## Project Files
- `visualize.py` — Dataset loader, column normalizer, and three-chart generation pipeline.
- `scraped_dataset.csv` — Input dataset used to render the charts.
- `charts/` — Output folder containing the saved PNG visualizations.
- `README.md` — Project overview, chart descriptions, and setup/usage instructions.

## Setup & Usage
1. Install dependencies:
   ```bash
   pip install pandas matplotlib seaborn
