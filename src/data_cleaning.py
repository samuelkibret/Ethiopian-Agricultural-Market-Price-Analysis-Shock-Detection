import pandas as pd
import numpy as np
import os

def load_data(filepath):
    df = pd.read_csv(filepath)
    return df
def shape_data(df):
    print(df.shape)
def data_type(df):
    print(df.dtypes)
def head(df):
    print(df.head())
def tail(df):
    print(df.tail())
def rename_headers(df):
    df.rename(columns={
    'የገቢያ ቦታ': 'Market_Location',
    'Crop Variety': 'Crop_Variety',
    'የአምራች ዝቅተኛ':'Producer_price_low',
    'የአምራች ከፍተኛ':'Producer_price_high',
    'የጅምላ ዝቅተኛ':'Wholesale_price_low',
    'የጅምላ ከፍተኛ':'Wholesale_price_high',
    'የችርቻሮ ዝቅተኛ':'Retail_price_low',
    'የችርቻሮ ከፍተኛ':'Retail_price_high',
    'መጠን':'Volume',
    'የተሰበሰበበት ቀን':'Date'
    }, inplace=True)
def drop_empty_values(df):
    df.dropna(inplace = True)
    print(df.head())
def missing_values(df):
    pass
def duplicates(df):
    print(df.duplicated())
def remove_duplicates(df):
    df.drop_duplicates(inplace = True)
def unique_values(df):
    print(df.nunique)    
def summary_statistics(df):
    df.describe()
def fix_data_type(df):
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors = 'coerce')
def handle_zeros_to_NaN(df):
    numerical_column = [
        'Producer_price_low', 'Producer_price_high',
        'Wholesale_price_low', 'Wholesale_price_high',
        'Retail_price_low', 'Retail_price_high'
    ]
    for column in numerical_column:
        if column in df.columns:
           df[column] = df[column].replace(0, np.nan)