import numpy as np 
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN

categorical_cols = ['protocol', 'country', 'isp', 'transaction_type']
numerical_cols = ['amount', 'port']
time_col = 'time'
entity_cols = ['account_id', 'reciever_account']

def clean_features(df):

    df = df.copy()
    
    for col in categorical_cols: 
        if col in df.columns: 
            df[col] = df[col].astype('category').cat.codes

    if time_col in df.columns:
        df[time_col] = pd.to_datetime(df[time_col], errors = 'coerce')
        df['hour'] = df[time_col].dt.hour

    for col in entity_cols: 
        if col in df.columns: 
            df[f'{col}_count'] = df.groupby(col)[col].transform('count')

    if 'amount' in df.columns:
        df['amount_log'] = np.log1p(df['amount'])

    df = df.fillna(0)

    return df 

def prepare_for_clustering(df): 

    feature_cols = []

    for col in categorical_cols + numerical_cols + ['hour', 'amount_log']: 
        if col in df.columns:
            feature_cols.append(col)

    for col in entity_cols: 
        if f"{col}_count" in df.columns: 
            feature_cols.append(f"{col}_count")

    df['is_night'] = df['hour'].apply(lambda x: 1 if x < 6 else 0)

    X = df[feature_cols]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, feature_cols 

def run_dbscan(X): 
    model = DBSCAN(eps=1.5, min_samples=10)
    labels = model.fit_predict(X)
    return labels 

csv_n = input("Enter the csv name: ")

class DetectionAgent: 

    def __init__(self): 
        pass

    def run(self): 

        print("Reading csv...")
        df = pd.read_csv(csv_n)

        print("cleaning features...")
        df_clean = clean_features(df)

        print("preparing for clustering...")
        X_scaled, features = prepare_for_clustering(df_clean)

        print("running DBSCAN")
        df_clean['cluster'] = run_dbscan(X_scaled)

        print("Detecting anomalies")
        anomalies = df_clean[df_clean['cluster']==-1]

        print("Printing head of anomalies")
        print(anomalies.head())
