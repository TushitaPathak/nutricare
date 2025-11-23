
# Nutricare: BMI Calculator & Dietary Suggestion System



## Overview 
Nutricare is a comprehensive web-based application that calculates Body Mass Index (BMI) and provides personalized dietary and lifestyle suggestions. The application considers multiple factors including gender, age, food preferences, and activity level to deliver tailored health recommendations. Built with Flask, it offers an intuitive interface for health-conscious individuals to monitor their wellness status.
## Features 
- **Accurate BMI Calculation**: Precisely calculates BMI using metric units (cm, kg) 
- **Personalized Health Analysis**: Classifies users into Underweight, Normal weight, Overweight, or Obese categories 
- **Customized Dietary Suggestions**: Provides tailored recommendations based on:   
- BMI status   
    - Gender-specific needs   
    - Food preferences (Vegetarian, Vegan, Non-Vegetarian)   
    - Age group considerations   
    - Activity level (Sedentary to Very Active) 
- **Visual BMI Display**: Interactive circular chart for easy BMI visualization
 - **Responsive Design**: Mobile-friendly interface that works across all devices 
 - **Form Validation**: Client and server-side input validation for accurate results
## Technologies & Tools Used  
### Backend 
- **```Python 3.x```** - Core programming language 
- **Flask** 
    - Lightweight web framework 
- **Jinja2** 
    - Template engine for dynamic HTML rendering  
### Frontend 
- **```HTML5```** - Markup structure 
- **CSS3** 
    - Styling and responsive design 
- **SVG** - BMI visualization chart

## Development Tools
 - **Flask Debug Mode** - Development server with hot reload 
 - **Browser Developer Tools** - Frontend debugging
## Prerequisites 
- ```Python 3.7``` or higher 
- ``` pip (Python package manager)```- Web browser (Chrome, Firefox, Safari, or Edge)
## Step-by-Step Installation Guide 
 1. **Create Project Directory**
 ```bash
 python app.py
 ```
 2. **Set up Virtual Environment (Recommended)**
 ```bash
 python -m venv venv

*On Windows:*
venv\Scripts\activate

*On macOS/Linux:*
source venv/bin/activate
```
3. **Install Required Dependencies**
```bash
pip install flask
```
4. **Create Project Structure**
```bash
nutricare-app/
├── app.py
├── templates/
│   ├── index.html
│   └── result.html
└── README.md
```
5. **Copy Application Files**
- Save the provided Flask code as app.py
- Create templates folder and save both HTML files
- Ensure index.html and result.html are in the templates directory
6. **Run the Application**
```bash
python app.py
```
7. **Access the Application**
Open your web browser and navigate to:
http://localhost:5050

## **Testing Instructions**
## Comprehensive Testing Guide  
 1. **Basic Functionality Testing**
 -  Access Application:
    Verify the home page loads correctly at http://localhost:5050 
- Form Rendering: Check all form fields are displayed properly 
- Required Fields: Test form submission without filling required fields 
2. **BMI Calculation Testing**
Test different BMI categories with these example inputs:

**Underweight (BMI < 18.5)**
```bash
Height: 175 cm
Weight: 55 kg
Expected BMI: 17.96
```
**Normal Weight (BMI 18.5-24.9)**
```
Height: 170 cm
Weight: 65 kg
Expected BMI: 22.49
```
**Overweight (BMI 25-29.9)**
```
Height: 165 cm
Weight: 75 kg
Expected BMI: 27.55
```
**Obese (BMI ≥ 30)**
```
Height: 160 cm
Weight: 80 kg
Expected BMI: 31.25
```
3. **Suggestion Customization Testing**
Gender-Based Suggestions
- Female: Check for iron and calcium recommendations
- Male: Verify lean proteins and fiber suggestions
Food Preference Testing
- Vegetarian: Look for plant-based protein suggestions
- Vegan: Check for B12 and omega-3 recommendations
- Non-Vegetarian: Verify lean meats and fish advice
Age-Based Testing**
- Under 18: Growth nutrition recommendations
- 18-60: Standard adult suggestions
- Over 60: Bone health and vitamin focus
Activity Level Testing
- Sedentary: Movement encouragement
- Light: Exercise addition suggestions
- Moderate: Maintenance encouragement
- Active/Very Active: Calorie and hydration advice
4. **Edge Case Testing**
- Minimum/Maximum age values (5 and 120)
- Height boundaries (100cm and 250cm)
- Weight boundaries (30kg and 200kg)
- Decimal values in height and weight
5. **UI/UX Testing**
- Responsive design on different screen sizes
- Form validation messages
- BMI chart rendering
- Navigation between pages
## Expected Test Outcomes
1. Correct BMI Calculation: All test cases should produce accurate BMI values
2. Appropriate Status Classification: Users should be correctly categorized
3. Personalized Suggestions: Recommendations should match user profiles
4. Visual Feedback: BMI chart should display correctly with proper values
5. Error Handling: Invalid inputs should be properly handled
## **Troubleshooting**

## Common Issues & Solutions
**Port Already in Use**
```
change port in app.py
app.run(debug=True, port=5051)
```
**Template Not Found**
- Ensure HTML files are in ```templates``` directory
- Check file names match exactly
**Import Errors**


- Verify Flask installation: 
```bash
pip list | grep Flask
```
- Reinstall Flask if needed: 
```bash
pip install --force-reinstall flask
```
**Form Submission Issues**

- Check all required fields are filled
- Verify input ranges (age: 5-120, height: 100-250, weight: 30-200)



**Note:**

 This application provides general health information and should not replace professional medical advice. Always consult healthcare professionals for personalized medical guidance.


This README.md file provides comprehensive documentation for your Nutricare BMI application, including:

1. **Clear project overview** and purpose
2. **Detailed feature list** with all functionalities
3. **Complete technology stack** information
4. **Step-by-step installation guide** with commands
5. **Comprehensive testing instructions** with specific test cases
6. **Troubleshooting section** for common issues
7. **Professional formatting** with proper sections

The documentation is ready to use and will help users understand, install, and test your application effectively.

