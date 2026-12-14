# print("Ali Bahadur")

# def PrintName(name):
#     print("Hi my name is ", name)
    
# PrintName("ALI")
# PrintName("Ahmad")
# PrintName("Waris")

# def calculateArea(val1, val2):
#     return val1 * val2

# print(calculateArea(2,3))


# def SUMofLIST(data):
#     if(len(data) == 0):
#         return 0
#     num = 0
#     for i in data:
#         num += i
#     return num

# list1 = [1,2,3,4]
# print(SUMofLIST(list1))
        
# def hello():
#     print("Hello World")

# print(hello())


from numpy import double









# Exercise No 1 EVEN CHECK
def is_Even(num: int) -> bool:
    if(num % 2 == 0):
        return True
    else:
        return False
    
# Exercise No 2 C -> F
def CtoF(c: double) -> double:
    return (c * 9/5) + 32

# Exercise No 3 DISCOUNT
def discount(price: int, discount: int  = 10) -> double:
    return price - (price * (discount / 100))


# PRINT THEM
print(is_Even(4))
print(is_Even(41))
print(CtoF(10))
print(CtoF(101))
print(discount(2000))
print(discount(2000, 20))
