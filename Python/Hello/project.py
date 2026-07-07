# import os
# First_name= input("Enter  your first name: ")
# Last_name = input("Enter your last name: ")
# Address= input("Enter your addresss: ")
# Gender=input("Enter your Gender")
# DOB = input("enter your DOB")
# # create a folder
# folder_name=First_name
# if not os.path.exists(folder_name):
#     os.mkdir(folder_name)
# # os.mkdir("name")
# a=os.getcwd()
# print("Current Path:", a)
# file = open("heyt.txt",'w')
# file.write("Hello my name is Saloni")
# file.close()



import os
first_name=input("Enter your First name : ")
last_name=input("Enter tour last name : ")
gen=input("Enter your gender : ")
address=input("Enter your address : ")
dob=input("Enter your death of birth : ")

os.mkdir(first_name)
open(f"{first_name}.txt", "w").close()
