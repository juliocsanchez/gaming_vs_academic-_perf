import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

CATEGORICS = ['gender','gaming_genre']
X_DROPS  = ['student_id','reaction_time_ms','stress_level','grades','social_activity','attendance','addiction_score']

data = pd.read_csv("../data/processed/gaming_academic_clean.csv")
data.drop(columns=['student_id'])

data = pd.get_dummies(data,columns=CATEGORICS,drop_first=True)

X = data.drop(columns=X_DROPS)
y = data['grades']  

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.25,random_state=432)

model = xgb.XGBRegressor(
    objective='reg:squarederror',
    n_estimators=300,
    learning_rate=0.05,
    max_depth=6,
)

model.fit(X_train,y_train)

preds = model.predict(X_test)

mae = mean_absolute_error(y_test, preds)
r2  = r2_score(y_test, preds)
print(f"Erro médio absoluto: {mae:.2f} pontos")
print(f"R²: {r2:.4f}")  

joblib.dump(model,'../model/model.pkl')