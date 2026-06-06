import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Import the data from epa-sea-level.csv
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', alpha=0.6, label='Historical Data')

    # 3. Create first line of best fit (All historical data: 1880 - Present)
    # Get regression variables using linregress
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Generate extended years from 1880 up to 2050 for prediction
    years_all = pd.Series([i for i in range(1880, 2051)])
    # Formula: y = mx + c
    sea_levels_all = res_all.slope * years_all + res_all.intercept
    
    plt.plot(years_all, sea_levels_all, color='red', linewidth=2, label='Fit: 1880-2050')

    # 4. Create second line of best fit (Recent trends data: 2000 - Present)
    # Filter dataset for records matching year 2000 onwards
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    # Generate extended years from 2000 up to 2050 for prediction
    years_recent = pd.Series([i for i in range(2000, 2051)])
    sea_levels_recent = res_recent.slope * years_recent + res_recent.intercept
    
    plt.plot(years_recent, sea_levels_recent, color='green', linewidth=2, linestyle='--', label='Fit: 2000-2050')

    # 5. Add labels, title, and legend adjustments
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.xlim(1870, 2060) # Pad horizontal limits slightly for visual layout space
    plt.legend()

    # Save image and return fig (don't modify)
    plt.savefig('sea_level_plot.png')
    return plt.gca()

    # main.py
import sea_level_predictor

print("--- Starting Sea Level Predictor Pipeline ---")

try:
    print("Reading data and running linear regressions...")
    sea_level_predictor.draw_plot()
    print("Success: 'sea_level_plot.png' has been saved to your folder!")
    print("--- Pipeline Finished Successfully! ---")
    
except Exception as e:
    print(f"\n❌ PIPELINE CRASHED:\n{e}")