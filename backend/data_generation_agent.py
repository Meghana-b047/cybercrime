import pandas as pd 
import numpy as np 


def generate_data(n=100):

    
    protocols = ['TCP', 'UDP', 'HTTP']
    sample_countries = ['India', 'USA', 'RUssia', 'Japan', 'Switzerland', 'Norway', 'Germany']
    isp_list = [
        'Comcast', 'AT&T', 'Verizon', 'Spectrum', 'Cox', 
        'T-Mobile', 'Vodafone', 'Deutsche Telekom', 
        'Amazon AWS', 'Microsoft Azure', 'Google Cloud', 
        'DigitalOcean', 'OVH', 'NTT Communications'
    ]

    prefixes = ['acc_', 'usr_', 'cust_']
    random_chars = [''.join(np.random.choice(list('0123456789abcdef'), 14)) for _ in range(101)]

    def random_ip(): 
        return f"{np.random.randint(1,255)}.{np.random.randint(0,255)}.{np.random.randint(0, 255)}.{np.random.randint(1,255)}"

    data = pd.DataFrame({
        "source_ip": [random_ip() for i in range(n)], 
        "destination_ip": [random_ip() for i in range(n)],
        "protocol": np.random.choice(protocols, size=n),
        "country": np.random.choice(sample_countries, size = n),
        "isp": np.random.choice(isp_list, size = n),
        
        "transaction_id": np.random.randint(10000000, 99999999, 100),
        "account_id": [np.random.choice(prefixes) + char for char in random_chars[:n]], 
        "reciever_account": [np.random.choice(prefixes) + char for char in random_chars[:n]],
        "transaction_type": "UPI", 
        "port": np.random.randint(1000, 5000, n), 
        "amount": np.random.randint(100, 100000, n), 
        "time": np.random.randint(1, 1000, n)
    })

    return data 

def inject_anamolies(df, frac=0.05):
    n = int(len(df)*frac)

    anamoly_indices = np.random.choice(df.index, n )

    df.loc[anamoly_indices, "amount"] *=10
    df.loc[anamoly_indices, "country"] = "Unknown"

    return df 

class DataAgent: 
    def __init__(self): 
        pass

    def run(self, n=100): 

        print("Generating data...")
        df = generate_data(n)

        print("Injecting Anamolies...")
        inject_anamolies(df, 0.08)

        print("Saving dataset...")
        df.to_csv("fake_data.csv", index=False)

        return df 
    

data_generation_agent = DataAgent()
df = data_generation_agent.run()