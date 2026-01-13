import pandas as pd
import matplotlib.pyplot as plt
from analysis.calc_avr import calc_moving_avr

# 1. Carrega dados
df = pd.read_csv('ASSET_A.csv')

# 2. Calcula (passando o PREÇO de fechamento, não o retorno)
df['sma_20'] = calc_moving_avr(df['close'], window=20, type='simple')
df['ewma_20'] = calc_moving_avr(df['close'], window=20, type='exponential')

# 3. Plota para ver a diferença (Matplotlib puro)
plt.figure(figsize=(12, 6))
plt.plot(df['close'], label='Preço Original', alpha=0.5)
plt.plot(df['sma_20'], label='Média Simples (20)', linestyle='--')
plt.plot(df['ewma_20'], label='Média Exponencial (20)', color='red')

plt.title("Comparação: SMA vs EWMA")
plt.legend()
plt.show()