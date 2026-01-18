import re
from flask import Flask,request,jsonify
import joblib 
import numpy as np
import pandas as pd
import csv
file_path = 'data\Medicine_Details.csv'
model=joblib.load('deploy\model')
vectorizer=joblib.load("deploy\\vectorizer")
app=Flask(__name__)

@app.route('/')
def home():
	return "Hello world"

@app.route('/predict',methods=['POST'])
def predict():
    Drug_Name=request.form.get('Drug_Name')
    Description=request.form.get('Description')
    text=Drug_Name+" "+Description
    df=pd.DataFrame()
    df['text']=[text]
    txt = vectorizer.transform(df['text'])
    res=model.predict(txt)[0]
    return jsonify({'placement':str(res)})


@app.route('/search_csv',methods=['POST'])
def search_csv():
    search_term=request.form.get('txt')
    results = []
    res=[]

    with open(file_path, 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            drug_name = row['Uses']
            if search_term.lower() in drug_name.lower():
                results.append(row)
                
  

    for result in results:
        res.append(
           {
               'Medicine_Name':result["Medicine Name"],
               'Side_effects':result['Side_effects'],
               "Average_Review":result['Average Review %']
           }
        )
       
    
    return jsonify({"respons":res})
if __name__ =='__main__':
	app.run(debug=True)