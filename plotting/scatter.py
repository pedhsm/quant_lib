import pandas as pd 
import numpy as np
import seaborn as sn

def etl(df:pd.DataFrame):
    if "datetime" not in df.columns.tolist():
        df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'])
        df = df.set_index('datetime')
        df = df.drop(['date','time'],axis=1)

    df['return'] = np.log(df['close']/df['close'].shift(1))
    df = df['return'].dropna()

    return df

def scatter_plot(a: pd.DataFrame, b:pd.DataFrame) -> sn.scatterplot:
    a_dt = etl(a)
    b_dt = etl(b)

    df_final = pd.merge(a_dt, b_dt, left_index=True, right_index=True, suffixes=('_a', '_b'))
    sn.jointplot(x='return_a', y='return_b', data=df_final, kind='reg')




    
