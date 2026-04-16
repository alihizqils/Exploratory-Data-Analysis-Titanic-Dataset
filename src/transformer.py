import pandas as pd
from sklearn.preprocessing import StandardScaler

def transform_data(df):
    # Hapus kolom non-prediktif
    cols_to_drop = ['Name', 'Ticket', 'PassengerId']
    df = df.drop(columns=[c for c in cols_to_drop if c in df.columns])
    
    # One-Hot Encoding
    df = pd.get_dummies(df, columns=['Sex', 'Embarked'], drop_first=True)
    
    # Standardization
    scaler = StandardScaler()
    df[['Age', 'Fare']] = scaler.fit_transform(df[['Age', 'Fare']])
    
    return df