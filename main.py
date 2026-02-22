import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pandas import DataFrame
from sklearn.metrics import brier_score_loss, log_loss

# Load multiple seasons of data
def load_data():
    # Load multiple seasons data
    seasons = ['1819', '1920', '2021', '2122', '2223', '2324']
    dfs = []
    for season in seasons:
        df = pd.read_csv('CSVData/E0' + season + '.csv')
        dfs.append(df)

    # Combine seasons
    matches = pd.concat(dfs, ignore_index=True)

    # Keep only the columns we need
    matches = matches[['Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG']].copy()

    # Date to datetime
    matches['Date'] = pd.to_datetime(matches['Date'], format='%d/%m/%Y')

    matches = matches.sort_values('Date').reset_index(drop=True)

    print(f"Loaded {len(matches)} matches")
    print(matches.head())

    return matches



if __name__ == "__main__":
    load_data()
