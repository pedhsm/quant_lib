import pandas as pd 
import numpy as np 
from typing import Literal 

def calc_moving_avr(data:pd.Series,window:int,type:Literal['simple','exponencial']) -> pd.Series:
    if len(data) < window:
        raise ValueError(f"The window size is bigger than the number of data available, please choose until {len(data)}")
    if type == 'exponential':
        return data.ewm(span=window).mean()
    elif type == 'simple':
        return data.rolling(window=window).mean()
    else:
        print("Choose a valid type!")
