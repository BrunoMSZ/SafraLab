import pandas as pd

def read_station(path):
    df_estacao = pd.read_csv(path)
    return df_estacao

def read_microdados(path):
    df_microdados = pd.read_csv(path)
    return df_microdados