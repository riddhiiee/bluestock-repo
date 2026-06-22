import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import sqlalchemy as sa
import requests
from pathlib import Path

# HDFC Top 100 Direct
url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    nav_df = pd.DataFrame(data['data'])
    nav_df.to_csv("../data/raw/hdfc_top_100_direct_nav.csv", index=False)
    print(nav_df.head())
else:
    print("API request failed",response.status_code)
    
