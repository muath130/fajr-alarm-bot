weight = float(input(' enter your weight (in kilograms) : '))
height = float(input(' enter your height ( in meters ) : '))
BMI = weight / height * height
if BMI < 18.5 :
    print('underweight')
elif BMI <= 18.5 < 29.9 :
    print('normal')
elif BMI <= 25.0 < 29.9 :
    print('overweight')
elif BMI > 30 :
    print('obese')
