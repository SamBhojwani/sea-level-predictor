
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Import data
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    # First line of best fit using all data
    slope, intercept, r_value, p_value, std_err = linregress(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    # Generate years through 2050
    years = pd.Series(range(1880, 2051))

    # Calculate predicted sea levels
    predictions = slope * years + intercept

    # Plot first line of best fit
    ax.plot(
        years,
        predictions,
        color='red',
        label='Best Fit Line (1880-2050)'
    )

    # Second line of best fit using data from 2000 onward
    df_recent = df[df['Year'] >= 2000]

    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(
        df_recent['Year'],
        df_recent['CSIRO Adjusted Sea Level']
    )

    # Generate years from 2000 to 2050
    years_recent = pd.Series(range(2000, 2051))

    # Calculate predictions
    predictions_recent = (
        slope_recent * years_recent + intercept_recent
    )

    # Plot second line of best fit
    ax.plot(
        years_recent,
        predictions_recent,
        color='green',
        label='Best Fit Line (2000-2050)'
    )

    # Set labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    # Add legend
    ax.legend()

    # Save plot
    fig.savefig('sea_level_plot.png')

    # Return axes object
    return ax
