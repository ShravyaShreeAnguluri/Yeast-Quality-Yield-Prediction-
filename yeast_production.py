import pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import pickle
import joblib

# Load the yeast production dataset
data = pd.read_csv('yeast_production_dataset.csv')

# Load the important features from the yeast classification phase
with open('important_features.pkl', 'rb') as features_file:
    important_features = pickle.load(features_file)

# Check for intersection of important_features with the columns in yeast production dataset
available_features = [feature for feature in important_features if feature in data.columns]

# Combine the available important features and production features
X = data[['Sugar (g)', 'Water (L)', 'Urea (g)', 'Temperature (°C)', 'pH Level', 'Time (hrs)','Other Nutrients (g)'] + available_features]
y_molasses = data['Molasses (kg)']
y_yield = data['Yeast Yield (kg)']

# Train-test split for molasses prediction
X_train, X_test, y_train_molasses, y_test_molasses = train_test_split(X, y_molasses, test_size=0.3, random_state=42)

# Train Decision Tree Regressor for molasses
dt_molasses = DecisionTreeRegressor(random_state=42)
dt_molasses.fit(X_train, y_train_molasses)

# Predictions for molasses
y_pred_molasses = dt_molasses.predict(X_test)

# Evaluation for molasses
mol_mse = mean_squared_error(y_test_molasses, y_pred_molasses)
mol_r2 = r2_score(y_test_molasses, y_pred_molasses)

# Train-test split for yeast yield prediction
X_train, X_test, y_train_yield, y_test_yield = train_test_split(X, y_yield, test_size=0.3, random_state=42)

# Train Decision Tree Regressor for yeast yield
dt_yield = DecisionTreeRegressor(random_state=42)
dt_yield.fit(X_train, y_train_yield)

# Predictions for yeast yield
y_pred_yield = dt_yield.predict(X_test)

# Evaluation for yeast yield
yeast_mse = mean_squared_error(y_test_yield, y_pred_yield)
yeast_r2 = r2_score(y_test_yield, y_pred_yield)

# Display evaluation results
print("Molasses Prediction:")
print(f"Mean Squared Error: {mol_mse:.4f}")
print(f"R² Score: {mol_r2:.4f}\n")

print("Yeast Yield Prediction:")
print(f"Mean Squared Error: {yeast_mse:.4f}")
print(f"R² Score: {yeast_r2:.4f}")

# Example: Predict for a single new input
new_input = pd.DataFrame([[1000, 30, 25, 30, 6.5, 48,34]], 
                         columns=["Sugar (g)", "Water (L)", "Urea (g)", "Temperature (°C)", "pH Level", "Time (hrs)","Other Nutrients (g)"])

# Predict molasses and yeast yield for the new input
predicted_molasses = dt_molasses.predict(new_input)[0]
predicted_yeast = dt_yield.predict(new_input)[0]

# Print the predictions
print(f"\nPredicted Molasses (kg): {predicted_molasses:.4f}")
print(f"Predicted Yeast Yield (kg): {predicted_yeast:.4f}")


# Save the trained models
joblib.dump(dt_molasses, 'molasses_model.pkl')
joblib.dump(dt_yield, 'yeast_productamount_model.pkl')
