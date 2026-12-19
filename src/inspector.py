import pandas as pd 

def inspect_dataset(df):
    print("---------Dataset Information:------------")
    print(df.info())
    print("---------Dataset Description:------------")
    print(df.describe())
    print("---------Missing Values:------------")
    print(df.isnull().sum())
