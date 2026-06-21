from sklearn.cluster import DBSCAN 
from sklearn .preprocessing import StandardScaler

def detect_anomalie(df): 
    features = df[["amount", "time"]]

    X = StandardScaler().fit_transform(features) #standardizes data to Nomal Standrd distribution 

    model = DBSCAN(eps=0.8, min_samples=5)
    df["cluster"] = model.fit_predict(X)

    anomalies = df[df["cluster"] == -1]

    return anomalies