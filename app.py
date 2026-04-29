import numpy as np
import pandas as pd 
import pickle
from flask import Flask , request , render_template , jsonify


app = Flask(__name__)

with open ("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/")
def home ():
    return render_template("index.html")

@app.route("/predict",methods=["POST"])

def predict():

    try :

        area = float(request.form["area"])
        bedroom = int(request.form["bedroom"])
        bathroom = int(request.form["bathroom"])
        age = int(request.form["age"])

        features = np.array([[area , bedroom , bathroom ,age]])

        pred =  model.predict(features)[0]

        return render_template(
            "index.html" , 
            prediction_text = f"Predicted Price : {round(pred , 2)}"
           
        )
    
    except Exception as e:
        return render_template(
            "index.html",
            prediction_text =f"Error {str(e)}")
    


if __name__ == "__main__":
    app.run(debug=True)

        