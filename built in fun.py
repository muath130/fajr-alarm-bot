while True :
    number = input ('enter the number: ')
    check_number = number.isdigit()
    if check_number :
        while True :
            name = input('enter your name: ')
            check_name = name.isalpha()
            if check_name :
                print(f'your name is : {name} and your number is : {number}')
                break
            else :
                print('your name must be only letters')
    else : print('the number must be only letters')





