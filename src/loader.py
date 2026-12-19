import pandas as pd  
def loader_dataset(filepath):
    try:
        df = pd.read_csv(filepath)
        print("Dataset loaded successfully.")
        return df
    except FileNotFoundError:
        print("Error: File not found. Please check the file path.")
        return None

