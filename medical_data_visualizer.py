import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import requests
from io import StringIO

def load_data():
    # URL for the dataset
    url = "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-medical-data-visualizer/master/medical_examination.csv"
    
    # Download the dataset
    response = requests.get(url)
    data = StringIO(response.text)
    
    # Load into DataFrame
    df = pd.read_csv(data)
    return df

def add_overweight_column(df):
    # BMI = weight(kg) / height(m)^2
    df['overweight'] = (df['weight'] / ((df['height']/100)**2) > 25).astype(int)
    return df

def normalize_data(df):
    # Cholesterol and glucose: 1 = good (0), >1 = bad (1)
    df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
    df['gluc'] = (df['gluc'] > 1).astype(int)
    return df

def draw_cat_plot(df):
    # Prepare DataFrame for catplot
    df_cat = pd.melt(df, id_vars=['cardio'], 
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])
    
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')
    
    # Draw the catplot
    fig = sns.catplot(x='variable', y='total', hue='value', col='cardio', kind='bar', data=df_cat).fig
    return fig
def draw_heat_map(df):
    # Clean the data
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]
    
    # Calculate correlation
    corr = df_heat.corr()
    
    # Generate mask for upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
    # Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))
    
    # Draw the heatmap
    sns.heatmap(corr, mask=mask, annot=True, fmt=".1f", square=True, center=0, vmax=0.3, vmin=-0.1, cbar_kws={"shrink": 0.5})
    
    return fig


def process_data():
    df = load_data()
    df = add_overweight_column(df)
    df = normalize_data(df)
    return df

if __name__ == "__main__":
    df = process_data()
    draw_cat_plot(df)
    draw_heat_map(df)
    plt.show()
