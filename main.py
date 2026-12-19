from src.inspector import inspect_dataset
from src.loader import loader_dataset
 
 
df=loader_dataset("data/students.csv")
inspect_dataset(df)

