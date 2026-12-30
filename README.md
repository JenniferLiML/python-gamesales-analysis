# Steam Game Data Analysis Project

## 1. Project Overview

This project is a Python-based data analysis tool that processes a dataset of over 40,000 games from the Steam platform. The script cleans the raw data, performs currency conversion with a live exchange rate, and generates several key business insights.

The main features include:
- **Automated Currency Conversion**: Fetches the latest INR to HKD exchange rate automatically from a live API.
- **Data Cleaning**: Handles missing values and cleans messy price data from the original CSV file.
- **Popularity Analysis**: Ranks the top 15 most popular games based on the total number of user reviews.
**Count game by genre**: count the games number by each genre.
- **Pricing Strategy Analysis**: Analyzes and displays the distribution of game prices in HKD.

---

## 2. How to Run the Project

**Prerequisites:**
- Python 3
- The `pandas` and `requests` libraries.

**Installation:**
1.  Install the required libraries using pip:
    ```bash
    pip install pandas requests
    ```
2.  Place the `steam-games.csv` data file in the same directory as the script.

**Execution:**
To run the analysis, execute the following command in your terminal:
```bash
python steam_sales.py