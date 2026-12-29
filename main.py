import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

np.random.seed(42)
demand = np.random.randint(10, 500, 1000)
competitor_price = np.random.randint(100, 1000, 1000)
season = np.random.randint(0, 2, 1000)
price = 200 + demand * 1.5 + competitor_price * 0.3 + season * 100

data = pd.DataFrame({'demand': demand, 'competitor_price': competitor_price, 'season': season, 'price': price})
X = data[['demand', 'competitor_price', 'season']]
y = data['price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor()
model.fit(X_train, y_train)
pred = model.predict(X_test)
print("Error:", mean_absolute_error(y_test, pred))
print("Project Done - Dynamic Pricing Engine")
