num = int(input('enter the number = '))

if num % 2 == 0 and num % 3==0 :
    print('the number is divisble by both 2 and 3')
elif num % 2 == 0 or num % 3 == 0 :
    print('the number is dividble by 2 or 3')
else :
    print ('the number is not divisble by both 2 and 3')