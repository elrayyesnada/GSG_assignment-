# #Question 1: 
# number= int(input("enter a number: "))
# for i in range(1, 11):
#     result= number * i
#     print(f"{number} * {i} = {result}")


# #Question 2:
# counter= 0
# for i in range(1, 31):
#     if i % 2 == 0:
#         print( i)
#         counter = counter + 1
# print(f"Total even numbers= {counter}")

# #Question 3:
# password = "python123"
# counter = 0
# while True:
#     password_user= input("Please enter the password: ")
#     if password_user == password:
#         print("Access granted")
#         break
#     else:
#         counter += 1
#         print("Incorrect password")
#         if counter >= 3:
#             print("Account locked")
#             break


#Question 4:
# marks_number= int(input ("please enter the total number of marks "))
# total= 0
# for i in range (1,marks_number+1):
#     mark= int(input(f"enter mark {i} : "))
#     total += mark
# avr= total / marks_number
# print("average ", avr)

#Question 5:
# secret_number= 6
# input_number= 0
# while input_number !=secret_number:
#     input_number= int(input("guess the number: "))
#     if input_number > secret_number:
#         print("too high")
#     elif input_number < secret_number:
#         print("too low")
# print ("correct number")
    
# balance=1000
# while True:
#     print("1. Check balance \n2. Deposit money \n3. Withdraw money \n4. Exit")
#     user_choice=int(input("please choose one of the menu"))
#     if user_choice== 1:
#         print(f"the current balance= {balance} " )
#     elif user_choice== 2:
#         amount= int(input("please enter the amount to be added"))
#         balance = balance + amount
#         print(f"the new balance is {balance}")
#     elif user_choice== 3:
#         amount= int(input("plrase the amount you want to withdraw"))
#         if amount>balance:
#             print("insufficient balance")
#         else:
#             balance= balance-amount
#             print(f"the new balance is {balance}")
#     elif user_choice== 4:
#         print("thank you")
#         break
#     else:
#         print("incorrect choice please try again")
        

