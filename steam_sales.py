# steam_analysis.py
# Final version with Automated Exchange Rate (INR to HKD)

import pandas as pd
import requests # The library we use to talk to the internet

# --- Step 1: Define a function to get the live INR to HKD exchange rate ---

def get_latest_inr_to_hkd_rate():
    """
    Fetches the latest INR to HKD exchange rate from a free API.
    """
    print("Fetching latest INR to HKD exchange rate...")
    try:
        # This is the URL for a free currency API, asking for rates based on INR
        api_url = "https://api.exchangerate-api.com/v4/latest/INR"
        response = requests.get(api_url)
        data = response.json()
        rate = data['rates']['HKD']
        print(f"--> Success! 1 INR = {rate:.4f} HKD")
        return rate
    except Exception as e:
        print(f"--> Could not fetch live exchange rate. Error: {e}")
        print("--> Using a default fallback rate of 0.084.")
        return 0.084 # A safe default rate if the API fails

# --- Step 2: Main Analysis ---

# Get the live exchange rate right at the start
INR_TO_HKD_RATE = get_latest_inr_to_hkd_rate()

print("\nReading Steam games CSV file...")
try:
    df = pd.read_csv('steam-games.csv', on_bad_lines='skip')
    print("--> File read successfully!")
except FileNotFoundError:
    print("--> [FATAL ERROR] Could not find 'steam-games.csv'. Make sure it is in the same folder.")
    exit()

# --- Step 3: Data Cleaning and Currency Conversion ---
print("\nCleaning data and converting prices to HKD...")

# Clean the price column and convert it to a number
# We assume the original price is in Indian Rupees (INR)
df['price_cleaned'] = df['original_price'].astype(str).str.replace(r'[^\d.]', '', regex=True)
df['price_inr'] = pd.to_numeric(df['price_cleaned'], errors='coerce')

# Convert the INR price to HKD using our live rate
df['price_hkd'] = df['price_inr'] * INR_TO_HKD_RATE

# Clean other columns
df.dropna(subset=['release_date', 'overall_review_count'], inplace=True)

print("--> Data cleaning and conversion complete!")

# --- Step 4: Perform and Display Analysis ---

# Analysis 1: Most Popular Games
print("\n" + "="*50)
print("--- Top 15 Most Popular Games (Price in HKD) ---")
most_popular_games = df.sort_values(by='overall_review_count', ascending=False).head(15)

# Create a temporary DataFrame for beautiful display
display_df = most_popular_games[['title', 'overall_review_count', 'price_hkd']].copy()
display_df['price_hkd'] = display_df['price_hkd'].fillna('Free') # Show 'Free' instead of NaN

display_df.rename(columns={
    'title': 'Title',
    'overall_review_count': 'Total Reviews',
    'price_hkd': 'Price (HKD)'
}, inplace=True)

# Print the DataFrame without the index numbers
print(display_df.to_string(index=False, formatters={'Price (HKD)': lambda x: f'{x:.2f}' if isinstance(x, float) else x}))

print("\n" + "="*50 + "\n")
print("--- Steam 平台最常見的遊戲類型 (頭 15 位) ---")
all_genres = df['genres'].dropna().str.split(',').explode()
top_genres = all_genres.value_counts()
print(top_genres.head(15))

# Analysis 2: Price Distribution in HKD
print("\n" + "="*50)
print("--- Game Price Distribution (in HKD) ---")
paid_games_hkd = df[df['price_hkd'] > 0]
# Adjusting the price bins to be more suitable for INR -> HKD conversion
price_bins_hkd = [0, 25, 50, 100, 150, 250, 400]
price_labels_hkd = ['0-25', '25-50', '50-100', '100-150', '150-250', '250+']
paid_games_hkd['Price Range (HKD)'] = pd.cut(paid_games_hkd['price_hkd'], bins=price_bins_hkd, labels=price_labels_hkd, right=False)
price_distribution_hkd = paid_games_hkd['Price Range (HKD)'].value_counts().sort_index()
print(price_distribution_hkd)

print("\n" + "="*50)
print("\nAnalysis Complete.")