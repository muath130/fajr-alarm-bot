#for i in range (100 , 0 , -1 ) :
 #   print(i , '- programing fun i')

# number = int(input('enter the number : '))
# result = 1
#
# for i in range ( 1 , number + 1) :
#      result = result * i
#
# print (f"the factorial of the number" ,number , '=' ,result)


# number = {2,5,99,78,5}
# max_num = 0
# for i in number :
#     num = i
#     if max_num < num :
#         max_num = num
#         print(max_num)

number = [45,52,1,2,75,35,67,24,67]

for i in number :
    if i % 2 == 0 :
        continue
print('the odd number : ', i)
break




