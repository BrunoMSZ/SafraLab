import pandas as pd
from transform.inmet import aggregate_daily

def test_aggregate_daily():
    df = pd.DataFrame({
        "data": [2024,2024],
        "id_estacao": [2,2],
        "precipitacao_total": [1.0,2.0],
        "temperatura_max": [23.4, 24.1],
        "temperatura_min": [10,15.2],
        "temperatura_bulbo_hora": [20.1,22],
        "umidade_rel_hora": [3,2]
    })

    result = aggregate_daily(df)

    assert len(result) == 1
    assert list(result['precip_dia_nm']) == [3.0]


def test_aggregate_daily_NaN_case():
    df = pd.DataFrame({
        "data": [2024,2024],
        "id_estacao": [2,2],
        "precipitacao_total": [float("nan"),float("nan")],
        "temperatura_max": [23.4, 24.1],
        "temperatura_min": [10,15.2],
        "temperatura_bulbo_hora": [20.1,22],
        "umidade_rel_hora": [3,2]
    })

    result = aggregate_daily(df)

    assert pd.isna(result['precip_dia_nm'].iloc[0])