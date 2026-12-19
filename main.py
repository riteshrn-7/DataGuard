from src.inspector import inspect_dataset
from src.loader import loader_dataset
from src.missing_values import analyze_missing_values  
 

def main():
    # Load the dataset
    df = loader_dataset("data/students.csv")
    
    if df is not None:
        # Inspect the dataset
        inspect_dataset(df)
        
        # Analyze missing values
        analyze_missing_values(df)

if __name__ == "__main__":
    main()

