# from flask import Flask, render_template, request
# import joblib
# import pandas as pd

# app = Flask(__name__)

# # Load your trained pipeline (update path)
# # pipeline = joblib.load('warfarin1_pipeline.pkl')

# pipeline = joblib.load("C:/Users/seglu/AMDARI/Phama/warfarin2_pipeline.pkl")
# # pipeline = joblib.load("/home/ec2-user/warfin/warfarin1_pipeline.pkl")

# import os
# # import joblib

# # pipeline_path = r"C:\Users\seglu\OneDrive\Desktop\warfin\warfarin1_pipeline.pkl"
# # pipeline = joblib.load(pipeline_path)


# @app.route('/', methods=['GET', 'POST'])
# def index():
#     predicted_dose = None
#     if request.method == 'POST':
#         try:
#             # Collect form data from dropdowns and inputs
#             data = {
#                 'CYP2C9': [request.form['CYP2C9']],
#                 'VKORC1': [request.form['VKORC1']],
#                 'CYP4F2': [request.form['CYP4F2']],
#                 'Age': [float(request.form['Age'])],
#                 'Sex': [request.form['Sex']],
#                 'Weight_kg': [float(request.form['Weight_kg'])],
#                 'Height_cm': [float(request.form['Height_cm'])],
#                 'Ethnicity': [request.form['Ethnicity']],
#                 'Hypertension': [int(request.form['Hypertension'])],
#                 'Diabetes': [int(request.form['Diabetes'])],
#                 'Chronic_Kidney_Disease': [int(request.form['Chronic_Kidney_Disease'])],
#                 'Heart_Failure': [int(request.form['Heart_Failure'])],
#                 'Amiodarone': [int(request.form['Amiodarone'])],
#                 'Antibiotics': [int(request.form['Antibiotics'])],
#                 'Aspirin': [int(request.form['Aspirin'])],
#                 'Statins': [int(request.form['Statins'])],
#                 'Alcohol_Intake': [request.form['Alcohol_Intake']],
#                 'Smoking_Status': [request.form['Smoking_Status']],
#                 'Diet_VitK_Intake': [request.form['Diet_VitK_Intake']],
#                 # 'INR_Stabilization_Days': [float(request.form['INR_Stabilization_Days'])],
#                 # 'Time_in_Therapeutic_Range_Pct': [float(request.form['Time_in_Therapeutic_Range_Pct'])]
#             }

#             new_patient_df = pd.DataFrame(data)
#             predicted_dose = pipeline.predict(new_patient_df)[0]

#         except Exception as e:
#             print(f"Error: {e}")
#             predicted_dose = None

#     return render_template('index.html', predicted_dose=predicted_dose)


# if __name__ == '__main__':
#     app.run(host= '0.0.0.0',port = 8080)
#     # app.run(debug=True)



from flask import Flask, render_template, request
import joblib
import pandas as pd
import os
from waitress import serve
# from app import app 

app = Flask(__name__)

# Load your trained pipeline
pipeline_path = r"C:/Users/seglu/AMDARI/Phama/warfarin2_pipeline.pkl"
pipeline = joblib.load(pipeline_path)

# pipeline_path = "warfarin2_pipeline.pkl"  # because it's now in /app
# pipeline = joblib.load(pipeline_path)


@app.route('/', methods=['GET', 'POST'])
def index():
    predicted_dose = None
    error_message = None

    if request.method == 'POST':
        try:
            # Collect form data from dropdowns and inputs
            data = {
                'CYP2C9': [request.form['CYP2C9']],
                'VKORC1': [request.form['VKORC1']],
                'CYP4F2': [request.form['CYP4F2']],
                'Age': [float(request.form['Age'])],
                'Sex': [request.form['Sex']],
                'Weight_kg': [float(request.form['Weight_kg'])],
                'Height_cm': [float(request.form['Height_cm'])],
                'Ethnicity': [request.form['Ethnicity']],
                'Hypertension': [int(request.form['Hypertension'])],
                'Diabetes': [int(request.form['Diabetes'])],
                'Chronic_Kidney_Disease': [int(request.form['Chronic_Kidney_Disease'])],
                'Heart_Failure': [int(request.form['Heart_Failure'])],
                'Amiodarone': [int(request.form['Amiodarone'])],
                'Antibiotics': [int(request.form['Antibiotics'])],
                'Aspirin': [int(request.form['Aspirin'])],
                'Statins': [int(request.form['Statins'])],
                'Alcohol_Intake': [request.form['Alcohol_Intake']],
                'Smoking_Status': [request.form['Smoking_Status']],
                'Diet_VitK_Intake': [request.form['Diet_VitK_Intake']]
            }

            # Convert to DataFrame
            new_patient_df = pd.DataFrame(data)

            # ✅ Check for missing columns expected by the pipeline
            expected_cols = getattr(pipeline, "feature_names_in_", None)
            if expected_cols is not None:
                missing_cols = set(expected_cols) - set(new_patient_df.columns)
                if missing_cols:
                    print(f"Warning: Missing columns {missing_cols}")
                    # Add missing columns with default or NaN values
                    for col in missing_cols:
                        new_patient_df[col] = 0  # or np.nan if appropriate

            # Predict safely
            predicted_dose = pipeline.predict(new_patient_df)[0]

        except Exception as e:
            error_message = f"Error: {e}"
            print(error_message)
            predicted_dose = None

    return render_template('index.html', predicted_dose=predicted_dose, error_message=error_message)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)

# if __name__ == "__main__":
#     serve(app, host="0.0.0.0", port=5003)
