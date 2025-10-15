# submissions/myralyu/task2.py

import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """
    Load a CSV and return a pandas DataFrame.
    Requirements:
    - Must read the file at `path` using pandas.
    - Ensure the 'healthy' column is boolean dtype.
    """
    # TODO 4: Replace with your implementation
    
    df = pd.read_csv(path)

    if 'healthy' in df.columns:
        df['healthy'] = df['healthy'].astype(bool)
    else :
        raise ValueError("The 'healthy' column should be boolean dtype")

    return df

    #### End of TO-DO 4 ####


def count_by_species(df: pd.DataFrame) -> pd.Series:
    """
    Return counts per species.
    Requirements:
    - Index: species
    - Values: integer counts
    - Sort primarily by count (descending); ties handled consistently.
    """
    # TODO 5: Write your code here.

    species_counts = df['species'].value_counts()

    species_counts = species_counts.sort_values(ascending = False, kind = 'mergesort')
    
    return species_counts

    #### End of TO-DO 5 ####


def average_weight_by_species(df: pd.DataFrame) -> pd.Series:
    """
    Return mean weight (kg) per species.
    Requirements:
    - Index: species
    - Values: float means
    - Sort descending by mean weight.
    """
    # TODO 6: Write your code here.

    avg_weights = df.groupby('species')['weight_kg'].mean()
    avg_weights = avg_weights.sort_values(ascending = False)

    return avg_weights


    #### End of TO-DO 6 ####


def heaviest_n(df: pd.DataFrame, n: int) -> pd.DataFrame:
    """
    Return the top-n heaviest rows by 'weight_kg'.
    Requirements:
    - If n < 0, raise ValueError
    - Sort descending by weight_kg, tie-break by id ascending
    - Return DataFrame with reset index
    """
    # TODO 7: Write your code here.

    if n < 0:
        raise ValueError("n must be nonnegative")
    
    sorted_df = df.sort_values(by=['weight_kg', 'id'], ascending=[False, True])
    top_heaviest = sorted_df.head(n).reset_index(drop=True)

    return top_heaviest


    #### End of TO-DO 7 ####
