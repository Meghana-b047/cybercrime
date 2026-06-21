import pandas as pd
from data_generation_agent import DataAgent
from detection_agent import clean_features, prepare_for_clustering, run_dbscan
from RAG import build_case_with_rag, generate_fir_rag


class CyberSecuritySystem:

    def __init__(self):
        pass

    def run_pipeline(self, df=None, generate=False):

        
        if generate:
            print("Generating fake data...")
            df = DataAgent().run(200)

        elif df is None:
            raise ValueError("No data provided")

        
        print("Cleaning + engineering features...")
        df_clean = clean_features(df)

    
        print("Running anomaly detection...")
        X_scaled, feature_cols = prepare_for_clustering(df_clean)

        df_clean['cluster'] = run_dbscan(X_scaled)

        anomalies = df_clean[df_clean['cluster'] == -1]

    
        case = build_case_with_rag(
            anomalies,
            self.retriever,
            self.llm
        )

        fir = generate_fir_rag(
            case,
            self.retriever,
            self.llm
        )

        return anomalies, case, fir