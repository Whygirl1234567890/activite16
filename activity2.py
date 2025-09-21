def cube(num):
    return num * num * num
def divisible3(num1):
    if num1%3==0:
        print("the number is divisible by 3:",cube(num))
    else: 
        print("not didvisible by 3")


num = int(input("enter a number"))
print("the cube of ",num,"is", cube(num))  
divisible3(cube(num))      
