# # # # # name ="upflairs"
# # # # # print("this is first string",name)
# # # # # print("type of first string is",type(name))

# # # # # num="1231" 
# # # # # print("this is second string",num)
# # # # # print("type of second string is",type(num))
# # # # # print(name[:-1])

# # # # # print(name.capitalize())
# # # # # comp_name="upflairs pvt ltd"
# # # # # first_letter =comp_name.title()
# # # # # print(first_letter)

# # # # # print(comp_name.upper())
# # # # # print(comp_name.lower())
# # # # # print(comp_name.swapcase())
# # # # # print(comp_name.replace("upflairs","upflairs technologies"))
# # # # # print(comp_name.split())

# # # # name="RoshanSingh"
# # # #  c=name.count("s")
# # # # print(c)


# # # # intro =""" lorem ipsum dolor sit amet consectetur adipisicing elit. Voluptas
# # # # lorem ipsum dolor sit amet consectetur adipisicing elit. Voluptas
# # # # lorem ipsum dolor sit amet consectetur adipisicing elit. Voluptas
# # # # """
# # # # print(intro)
# # # # print(intro.count("l"))


# # # name="Govind"
# # # profession="student"
# # # print(f'my name is {name} and i am a {profession}')

# # # path = r"C:/Users/Govind/Desktop/Upflairs/python/app.py"
# # # path=r" D:\Lavanya Saree Showroom\l"
# # # print(path)



# # # >>>>>>>>>list
# # my_list=[1,2,3,'hello',3,5]
# # print(my_list)
# # my_list.append(6)
# # print(my_list)
# # my_list.insert(2,'world')
# # print(my_list)
# # print("hello" in my_list)
# # print(my_list.index("hello"))
# # my_list.remove(3)
# # print(my_list)
# # my_list.pop()
# # print(my_list)


# number = int(input("Enter the number: "))
# print("Square of the number : ", num ** 2)
# # ---------------------------------------------------------------------------------------------------------------------------------
# # Op :-
# # Enter the number: 5
# # Square of the number : 25




# text = input("Enter a string: ")
# print(text[::-1])  
# lst = [1, 2, 3, 4, 5, 6, 7, 8]
# for num in lst:
#     if num % 2 == 0:
#         print(num)

# lst = [10, 20, 30, 40]
# t = tuple(lst)

# print(t)
# print("Length", len(t))
# print("Type is", type(t))
# student = {"name": "Mukesh", "age": 20}

# student["age"] = 21

# # print(student)
# num = int(input("Enter a number: "))
# if num > 0:
#     print(" The number is Positive Number",num)
# elif num < 0:
#     print("The number is Negative",num)
# else:
#     print("The number is Zero",num)
# i = 1
# while i <= 10:
#     print(i)
#     i += 1

num = range(1, 11)
print("The number is ", num)
square_list = [i * i for i in num]
print(square_list)

