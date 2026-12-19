import pandas as pd 

def inspect_dataset(df):
    print("---------Dataset Information:------------")
    print(df.info())
    print("---------Dataset Shape:------------")
    print(df.shape)
    print("---------Column Names:------------")
    print(df.columns.tolist())
    print("---------Dataset Description:------------")
    print(df.describe())
    print("---------Missing Values:------------")
    print(df.isnull().sum())
    print("---------Dataset Shape:------------")
    print(df.shape)
    
