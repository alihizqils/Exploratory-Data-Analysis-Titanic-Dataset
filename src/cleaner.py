import pandas as pd

def clean_data(df):
    # 1. Identifikasi & Imputasi Missing Values
    df['Age'] = df['Age'].fillna(df['Age'].median())
    if 'Cabin' in df.columns:
        df = df.drop(columns=['Cabin'])
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
    
    # 2. Hapus Duplikat
    df = df.drop_duplicates()
    
    # 3. Handle Outliers pada Fare (IQR)
    Q1 = df['Fare'].quantile(0.25)
    Q3 = df['Fare'].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    df = df[(df['Fare'] >= lower_bound) & (df['Fare'] <= upper_bound)]
    
    return df