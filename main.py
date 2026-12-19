from src.inspector import inspect_dataset
from src.loader import loader_dataset
from src.missing_values import analyze_missing_values  
 
df=loader_dataset("data/students.csv")
inspect_dataset(df)
analyze_missing_values(df)

