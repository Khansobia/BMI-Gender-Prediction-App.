# BMI Gender Prediction

This project predicts gender (Male/Female) based on Height and Weight using a Logistic Regression model in Python.

## Files

- **bmi123.py** – Streamlit app to take input and show prediction  
- **bmi_model.pkl** – Saved trained model  
- **Bmi_male_female.csv** – Dataset used for training (optional)

## Requirements

Install these Python libraries before running the app:

pip install streamlit scikit-learn pandas

## How to Run

1. Keep `bmi_model.pkl` and `bmi_app.py` in the same folder.  
2. Open terminal or command prompt in that folder.  
3. Run the app using:
   streamlit run bmi123.py
   

4. Enter height and weight, then click **Predict** to see the gender output.

## Model Information

- **Algorithm:** Logistic Regression  
- **Input:** Height, Weight  
- **Output:** Gender (Male/Female)  
- **Saved Using:** Pickle  

## Author

Created by **Sobia Khan**  
DCA Course – Machine Learning Practice Project
