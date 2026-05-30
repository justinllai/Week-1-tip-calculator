# ask the user to enter the bill ammount

bill = float(input("Enter the bill amount: "))

# check if the bill is enter in negative or not

if bill < 0:
    print("Bill amount cannot be negative.")
else:
    # ask the user to enter the tip percentage we offer 15%, 18%  20% and 25% and no tip option in case the user does not want to leave a tip
    # if the user enters an invalid tip percentage we will print an error message and ask to enter a valid option 
    # when they enter a valid tip percentage we will calculate the tip amount and add it to the bill to get the total bill amount

    # we also offer to split the bill between a number of people

    # keep looping until the user enters a valid tip
    
    while True:
        tip_percentage = input("Enter the tip percentage (15, 18, 20, 25, or no tip): ")

        if tip_percentage == "no tip":
            tip = 0
            break  # exit the loop, they gave a valid answer
        elif tip_percentage == "15":
            tip = bill * 0.15
            break
        elif tip_percentage == "18":
            tip = bill * 0.18
            break
        elif tip_percentage == "20":
            tip = bill * 0.20
            break
        elif tip_percentage == "25":
            tip = bill * 0.25
            break
        else:
            print("Invalid option. Please enter 15, 18, 20, 25, or no tip.")
            # no break here = loops back and asks again
            

    total_bill = bill + tip
    
    split = input("Do you want to split the bill? (yes or no): ")
    if split == "yes":
        num_people = int(input("Enter the number of people to split the bill: "))
        if num_people > 0:
            amount_per_person = total_bill / num_people
            print(f"Each person should pay: ${amount_per_person:.2f}")
        else:
            print("Number of people must be greater than zero.")
    else:
        print(f"The total bill amount is: ${total_bill:.2f}")
