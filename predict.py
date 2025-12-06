import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score,confusion_matrix
from sklearn.preprocessing import LabelEncoder,StandardScaler
import joblib
import pickle

# Load the yeast state prediction dataset
data = pd.read_csv(r'D:\djangoproject\yeastproject\predict_yeast_dataset.csv')

# Display the first few rows of the dataset
print("Dataset Head:")
print(data.head())

# Check for missing values
missing_values = data.isnull().sum()
print("Missing Values:")
print(missing_values)

# Preprocessing
X = data[['Oxygen_Level (%)', 'Microbial_Contamination (%)', 'Nutrient_Level (%)',
          'Temperature (°C)', 'pH', 'Stress_Factor (%)', 'Sugar_Values (%)']]
y = data['Yeast_State']

# Initialize LabelEncoder
label_encoder = LabelEncoder()

# Encode the target variable using LabelEncoder
y_encoded = label_encoder.fit_transform(y)

# Check the mapping of encoded values
label_mapping = dict(zip(label_encoder.classes_, range(len(label_encoder.classes_))))
print("Label Mapping:", label_mapping)

# Feature scaling (Standardization)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_encoded, test_size=0.2, random_state=42)

# Train Random Forest Classifier
clf = RandomForestClassifier(random_state=42)
clf.fit(X_train, y_train)

# Predictions
y_pred = clf.predict(X_test)
print("Random Forest Accuracy:", accuracy_score(y_test, y_pred))

# Confusion Matrix and Classification Report
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("Classification Report:")
print(classification_report(y_test, y_pred,target_names=label_encoder.classes_))

# Save the trained model
model_file_path = 'yeast_random_forest_model.pkl'
joblib.dump(clf, model_file_path)
print(f"Model saved to: {model_file_path}")

# Save the scaler used for training
scaler_file_path = 'yeast_random_forest_scaler.pkl'
joblib.dump(scaler, scaler_file_path)

# Feature Importance
feature_importances = pd.DataFrame({'Feature': X.columns, 'Importance': clf.feature_importances_})
feature_importances = feature_importances.sort_values(by='Importance', ascending=False)
print("\nFeature Importances:\n", feature_importances)

# Save the important features for transfer learning
important_features = feature_importances['Feature'][:5].tolist()
with open('important_features.pkl', 'wb') as features_file:
    pickle.dump(important_features, features_file)
