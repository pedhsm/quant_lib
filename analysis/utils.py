import pandas as pd
from typing import Union, Tuple

def split_dates(df:pd.DataFrame,cutoff:Union[float,str]) -> Tuple[pd.DataFrame,pd.DataFrame]:
    if "datetime" not in df.columns.tolist():
        df['datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'])
        df = df.set_index('datetime')
        df = df.drop(['date','time'],axis=1)

    if isinstance(cutoff,float):
        if cutoff > 1.0:
            raise ValueError("It is not possible to perform this action")
        
        if cutoff <= 1.0:
            n = len(df)
            total_cut = int(n * cutoff)
            df_training = df.iloc[:total_cut]
            df_testing = df.iloc[total_cut:]

            return df_training,df_testing
        
    elif isinstance(cutoff,str):
        if cutoff not in df.index['datetime'].tolist():
            raise ValueError("It is not possible to perform this action")
        df_cutoff = pd.to_datetime(cutoff)
        df_training = df[df.index < df_cutoff]
        df_testing = df[df.index >= df_cutoff]

        return df_training,df_testing