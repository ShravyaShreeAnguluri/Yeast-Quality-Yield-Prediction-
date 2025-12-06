from django.shortcuts import render,redirect
from django.http import HttpResponse
import joblib
import numpy as np
import pandas as pd
from .models import YeastPrediction,User
from .models import MolassesYeastPrediction

model = joblib.load(r'D:\djangoproject\yeastproject\yeast_random_forest_model.pkl') 
scaler = joblib.load(r'D:\djangoproject\yeastproject\yeast_random_forest_scaler.pkl')
molasses_model = joblib.load(r'D:\djangoproject\yeastproject\molasses_model.pkl')
yeast_model = joblib.load(r'D:\djangoproject\yeastproject\yeast_productamount_model.pkl')

# Create your views here.
def signin(request):
    if request.method == 'POST':
        getusername = request.POST['username']
        getpassword = request.POST['password']
        try:
            User.objects.get(username=getusername,password=getpassword)
            return redirect('/home')
        except:
            return HttpResponse('Invalid user')
    return render(request,'signin.html')

def signup(request):
    if request.method == 'POST':
        getusername = request.POST.get('username')
        getmail = request.POST.get('mail')
        getpassword = request.POST.get('password')
        users = User()
        users.username = getusername
        users.password = getpassword
        users.save()
    return render(request, 'signin.html')
    
def homepage(request):
    return render(request,'homepage.html')

def about(request):
    return render(request,'about.html')
    
def process(request):
    return render(request,'process.html')

def index(request):
    if request.method == "POST":
        # Extract feature values from the form
        oxygen_level = float(request.POST.get('oxygen_level'))
        microbial_contamination = float(request.POST.get('microbial_contamination'))
        nutrient_level = float(request.POST.get('nutrient_level'))
        temperature = float(request.POST.get('temperature'))
        ph = float(request.POST.get('ph'))
        stress_factor = float(request.POST.get('stress_factor'))
        sugar_values = float(request.POST.get('sugar_values'))

        # Prepare the input for prediction
        features = np.array([[oxygen_level, microbial_contamination, nutrient_level,
                              temperature, ph, stress_factor, sugar_values]])

        # Standardize the features (apply the same scaling used in training)
        features_scaled = scaler.transform(features)  # Use transform instead of fit_transform

        # Predict the yeast state (0, 1, 2 corresponding to Solid, Slightly Defective, Defective)
        prediction = model.predict(features_scaled)
        prediction_label = ["Defective yeast", "Slightly Defective Yeast", "Solid Yeast"][prediction[0]]
        YeastPrediction.objects.create(
            oxygen_level=oxygen_level,
            microbial_contamination=microbial_contamination,
            nutrient_level=nutrient_level,
            temperature=temperature,
            ph=ph,
            stress_factor=stress_factor,
            sugar_values=sugar_values,
            prediction=prediction_label
        )

        return JsonResponse({'prediction': prediction_label})

    return render(request, 'yeastpredict.html')

from django.http import JsonResponse

def predict_view(request):
    if request.method == "POST":
        # Get input data from the form
        sugar = float(request.POST.get("sugar"))
        water = float(request.POST.get("water"))
        urea = float(request.POST.get("urea"))
        temperature = float(request.POST.get("temperature"))
        ph_level = float(request.POST.get("ph_level"))
        time = float(request.POST.get("time"))
        other_nutrients = float(request.POST.get("other_nutrients"))

        # Create a DataFrame for prediction
        input_data = pd.DataFrame([[sugar, water, urea, temperature, ph_level, time, other_nutrients]],
                                  columns=["Sugar (g)", "Water (L)", "Urea (g)", "Temperature (°C)", "pH Level", "Time (hrs)", "Other Nutrients (g)"])

        # Predict using the models
        predicted_molasses = molasses_model.predict(input_data)[0]
        predicted_yeast = yeast_model.predict(input_data)[0]

        MolassesYeastPrediction.objects.create(
            sugar=sugar,
            water=water,
            urea=urea,
            temperature=temperature,
            ph_level=ph_level,
            time=time,
            other_nutrients=other_nutrients,
            predicted_molasses=predicted_molasses,
            predicted_yeast=predicted_yeast
        )

        # Return predictions as JSON
        return JsonResponse({
            'molasses': round(predicted_molasses, 2),
            'yeast': round(predicted_yeast, 2)
        })
    return render(request, 'amount.html')

def predicthome(request):
    return render(request, 'prediction.html')


