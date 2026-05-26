# First name
# Last name
# Email Address
# Phone Number
# Job Title
# ID Number
# 1.initialize
firstName = ""
lastName = ""
emailAdress = ""
phoneNumber = ""
jobTitle = ""
idNumber = ""
# 2.get values
print("Please enter the following information:")
print("")
firstName = input("First name: ")
lastName = input("Last name:" )
emailAdress = input("Email address: ")
phoneNumber = input("Phone number: ")
jobTitle = input("Job title: ")
idNumber = input("ID Number: ")
print("")
# 3.do work
# 4.ouput
print("The ID card is : ")
print("----------------------------------------")
print(lastName.upper() + " ," + firstName.capitalize() )
print(jobTitle.title())
print(f" ID: {idNumber}")
print("")
print(emailAdress)
print(phoneNumber)
print("----------------------------------------")