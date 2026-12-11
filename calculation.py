"""BMI calculation and adult-style status classification."""

def calculate_bmi(weight, height):
    
    if height <= 0:
        return 0.0
    height_m = height / 100.0
    bmi = weight / (height_m ** 2)
    return round(bmi, 2)

def get_bmi_status(bmi):

    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25.0:
        return "Healthy weight"
    elif 25.0 <= bmi < 30.0:
        return "Overweight"
    else:
        return "Obese"
