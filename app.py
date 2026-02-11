import numpy as np
import pickle
import pandas as pd
from flask import Flask, request, render_template

# Create Flask app
app = Flask(__name__, static_url_path='/pumpkin_project/static')

# Load the trained model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')  # route to display the home page
def home():
    return render_template('index.html')

@app.route('/predict', methods=["POST", "GET"])
def predict():
    if request.method == "POST":
        # Get form data
        Area = float(request.form['Area'])
        Perimeter = float(request.form['Perimeter'])
        Major_Axis_Length = float(request.form['Major_Axis_Length'])
        Solidity = float(request.form['Solidity'])
        Extent = float(request.form['Extent'])
        Roundness = float(request.form['Roundness'])
        Aspect_Ration = float(request.form['Aspect_Ration'])
        Compactness = float(request.form['Compactness'])
        
        # Create feature array
        features_values = np.array([[Area, Perimeter, Major_Axis_Length, Solidity,
                                    Extent, Roundness, Aspect_Ration, Compactness]])
        
        # Create DataFrame with proper column names
        df = pd.DataFrame(features_values, columns=[
            'Area', 'Perimeter', 'Major_Axis_Length', 'Solidity',
            'Extent', 'Roundness', 'Aspect_Ration', 'Compactness'
        ])
        
        print(df)
        
        # Make prediction
        prediction = model.predict(df)
        print(prediction[0])
        result = prediction[0]
        
        # Generate result text
        if prediction[0] == 0:
            result = "Your seed lies in Çerçevelik class"
        elif prediction[0] == 1:
            result = "Your seed lies in Ürgüp Sivrisi class"
        
        text = "Hence, based on calculation: "
        return render_template("predict.html", prediction_text=text + str(result))
    
    # GET request - just show the form
    return render_template("predict.html")

if __name__ == "__main__":
    app.run(debug=False, port=5000)
