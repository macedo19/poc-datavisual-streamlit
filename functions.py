import pandas as pd

def crete_dataframe_units():
    from mock import VALUE_MONTHS_UNITS
    value_month_units = VALUE_MONTHS_UNITS

    df = pd.DataFrame(value_month_units)
    df['mes'] = pd.to_datetime(df['mes'])
    df = df.rename(columns={'mes': 'month', 'valor': 'value', 'unidade': 'unit'})
    return df