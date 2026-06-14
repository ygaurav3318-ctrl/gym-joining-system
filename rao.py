print("==========welome to our gym==========")

name = input("enter your name :- ")
city = input("enter your city :- ")
father = input("enter your father name :- ")
phone_number = input("enter your phone number :- ")

if city == "delhi":
    print("welome sir to our gym")
else:
    print("sorry sir our gym is in your city")

while True:
    print ("/n========sir we have membership plans=========")
    print("1. one month plan")
    print("2. two month plan")
    print("3. six month plan")
    print("4. yearly plan")
    print("5. exit ")
    
    choice = (input("enter your option :- "))
    if choice == "1" :
        print("fee is 3000")

    elif choice == "2" :
        print("fee is 5000")

    elif choice == "3" :
        print("fee is 7000")

    elif choice == "4" :
        print("fee is 10000")

    else :
        print("thank you sir visiting our gym ")

    print("bill will be sent on your phone number ")
    print("thank you for joining our gym")
    break
