#MAUTH ABDULAZIZ BANAFA
#441000663
#sec ; 3142
#HM2

while True :
    name = input(str('enter your name : '))
    check_name = name.isalpha()
    if check_name :
        while True :
            birthdate = input('enter your birth year : ')
            check_birthdate = birthdate.isdigit()
            if check_birthdate :
                    age = 2023 - int(birthdate)
                    print(f'welcome {name} your age is {age}')
                    break
            else :
                print('your birth year must be numbers')
        break
    else:
        print('your name must be letters with no numbers or spaces')

