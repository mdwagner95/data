from data import *

# Install plotly, pandas

import plotly.express as px

# data = Data('content/USstates.csv')

data = Data('content/countries.csv')

count = 0
for row in data:
    if row.population > 1000000000:
        count += 1
        print(row)
print(count)







