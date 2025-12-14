# 🌍 Global Geographic and Economic Data Analysis

## Project Goal
This project is dedicated to scraping, processing, and visualizing key geographic and economic metrics for the world's countries, utilizing publicly available data. The analysis focuses on derived metrics such as Population Density and GDP per Capita.

## Data Source
The primary data is sourced through web scraping from various Wikipedia pages.
* Economic metrics use estimates from **IMF 2025** and **World Bank 2024** data.

## Technologies
The analysis is conducted using a standard Python data science stack:
* **Python:** Core programming language.
* **Jupyter Notebook:** Used for interactive data analysis, processing, and visualization.
* **Pandas:** Utilized for data manipulation, cleaning, and metric derivation (Feature Engineering).
* **Matplotlib:** Used for creating visualizations (Bar Charts, Pie Charts).

## Project Structure
The repository is structured following best practices for a data science project:
* `notebooks/analyst.ipynb`: The main file containing the entire analysis, metric calculations, and all visualizations.
* `src/`: Contains the initial Python scripts (`scrape_*.py`, `clean_data.py`) used for data collection and initial preparation.
* `data/processed/wikipedia_master.csv`: The final, cleaned, and merged dataset, ready for immediate analysis.
* `.gitignore`, `README.md`, `requirements.txt`: Configuration and documentation files.

## How to Run the Project
To run the analysis on your local machine, please follow these steps:

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/LukaB12/global-data-analysis.git
    ```
2.  **Install Dependencies:**
    Make sure you have a Python environment set up. Install the required libraries using the provided file:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Execute Analysis:**
    Launch Jupyter Notebook or JupyterLab and open the `analyst.ipynb` file to view the analysis and charts.