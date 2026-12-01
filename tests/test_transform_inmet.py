import pandas as pd
from transform.inmet import filter_years

def test_filter_years_keeps_limits_and_drops_outside():
    df = pd.DataFrame({"ano": [2009,2010,2024,2025]})
    result = filter_years(df,2010,2024)

    #Assert significa que seria o meu "Objetivo"
    assert list(result["ano"]) == [2010,2024]