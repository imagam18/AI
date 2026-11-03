#syntax

# def function_name(paramter):
#     '''Doctstring'''
#     #Function body
#     return expression

#Synatx

# lamdba argument : expression

addition =lambda a,b :a+b
print(addition(2,4))



#map()

number = [1,2,3,4,56]

square_number = list(map(lambda x : x**2,number))
print(square_number)


str_number = ['1','2','3','4','5']
int_number = list(map(int,str_number))
print(int_number)


# we can use inbuild method to get changement in the map iterable

people = [
    {'name':'Krishn','age':32},
    {'name':'Jack','age':22}
]

get_name = list(map(lambda people:people['name'],people))
print(get_name)


# filter function() is for the condition check

lst = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]

ans =list(filter(lambda x :x>5,lst ))
print(ans)

# filter function with multiple condition

even_and_greator_than_five = list(filter(lambda x  :x>5 and x%2 == 0,lst))

print(even_and_greator_than_five)


