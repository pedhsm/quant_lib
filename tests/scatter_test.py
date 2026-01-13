from plotting.scatter import scatter_plot
import pandas as pd
import matplotlib.pyplot as plt

df_petr = pd.read_csv('ASSET_A.csv')
df_vale = pd.read_csv('ASSET_B.csv')

scatter_plot(df_petr, df_vale)

plt.show()