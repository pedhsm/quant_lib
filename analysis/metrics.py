import pandas as pd
import numpy as np
from typing import Tuple, Literal

def calculate_portfolio_beta(portfolio_returns:pd.Series,benchmark_returns:pd.Series) -> float:
    matrix = pd.concat([portfolio_returns,benchmark_returns], axis=1, join='inner')
    clean_portfolio = matrix.iloc[:,0]
    clean_benchmark = matrix.iloc[:,1]

    cov_matrix = np.cov(clean_portfolio,clean_benchmark)

    covariance = cov_matrix[0,1]
    variance = cov_matrix[1,1]

    beta = covariance/variance
    return beta

def max_drawdown(returns:pd.Series) -> Tuple[pd.Series,float]:
    # assumindo que returns ja estao em escala decimal (%)
    wealth = (1+returns).cumprod() 
    peak = wealth.cummax()
    drawdowns = (wealth/peak) - 1
    max_dd = drawdowns.min()

    return drawdowns, max_dd

def calculate_var_es(returns:pd.Series, trust:float) -> Tuple[pd.Series,float]:
    alpha = 1 - trust
    var_value = np.percentile(returns, alpha *100)

    returns_below = returns[returns < var_value]
    es_value = returns_below.mean()

    return var_value, es_value

def sharpe_and_hit_ratio(returns:pd.Series,risk_free:float,period:Literal["ntwk","wk"]) -> Tuple[float,float]:

    #hit-ratio: dias positivos/dias totais
    positive_days = returns[returns > 0].size
    total_days = returns.size

    hit_ratio = positive_days/total_days

    #sharpe ratio: (media_retornos - risk_free)/volatilidade
    excess_returns = returns - risk_free
    daily_mean = excess_returns.mean()
    daily_vol = excess_returns.std()
    daily_sharpe = (daily_mean)/daily_vol

    # ntwk => not weekends = n contamos os finais de semana
    if period == "ntwk":
        sharpe_ratio_yrl = daily_sharpe * np.sqrt(252)
    elif period == "wk":
        sharpe_ratio_yrl = daily_sharpe * np.sqrt(365)

    return hit_ratio,sharpe_ratio_yrl

