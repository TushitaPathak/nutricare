from flask import Flask, render_template, request, url_for


app = Flask(__name__)

def calculate_bmi(weight, height):
    height_m = height / 100  # convert cm to meters
    bmi = weight / (height_m ** 2)
    return round(bmi, 2)

def get_dietary_suggestions(bmi, gender, food_pref, age, activity):
    if bmi < 18.5:
        status = "Underweight"
        suggestion = "Increase calorie intake with healthy foods."
    elif 18.5 <= bmi < 25:
        status = "Normal weight"
        suggestion = "Maintain a balanced diet."
    elif 25 <= bmi < 30:
        status = "Overweight"
        suggestion = "Reduce calorie intake and increase activity."
    else:
        status = "Obese"
        suggestion = "Consult a nutritionist for a personalized plan."

    # Gender and food preference customization
    if gender == "female":
        suggestion += " Ensure adequate iron and calcium."
    elif gender == "male":
        suggestion += " Focus on lean proteins and fiber."

    if food_pref == "vegetarian":
        suggestion += " Include plant-based proteins like lentils and beans."
    elif food_pref == "vegan":
        suggestion += " Add B12 and omega-3 sources."
    elif food_pref == "non-vegetarian":
        suggestion += " Opt for lean meats and fish."

    # Age and activity level customization
    if age < 18:
        suggestion += " Ensure adequate nutrition for growth."
    elif age > 60:
        suggestion += " Focus on bone health and vitamins."
    if activity == "sedentary":
        suggestion += " Try to include more movement in your daily routine."
    elif activity == "light":
        suggestion += " Light activity is good, but try to add more exercise."
    elif activity == "moderate":
        suggestion += " Great job! Maintain your activity level."
    elif activity == "active":
        suggestion += " Excellent! Keep up the active lifestyle."
    elif activity == "very active":
        suggestion += " You're very active! Ensure enough calories and hydration."
    return status, suggestion

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        gender = request.form['gender']
        food_pref = request.form['food_pref']
        height = float(request.form['height'])
        weight = float(request.form['weight'])
        age = int(request.form['age'])
        activity = request.form['activity']
        bmi = calculate_bmi(weight, height)
        status, suggestion = get_dietary_suggestions(bmi, gender, food_pref, age, activity)
        return render_template('result.html', bmi=bmi, status=status, suggestion=suggestion)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5050)
