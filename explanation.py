def explain_prediction(prediction):
    if prediction == 1:
        return "The model predicts a high likelihood of heart disease. Please consult a doctor."
    else:
        return "The model predicts a low likelihood of heart disease. Maintain a healthy lifestyle."