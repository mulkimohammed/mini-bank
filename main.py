account={
    "name":"Mulki",
    "balance":5000,
    "currency": "KES",
    "pin":"Hellow123"

}
print(account["balance"])
print(account["name"])
print(account["currency"])
print(account["balance"]+500)


print("======Mini-Bank======")

print("1.Check Balance")
print("2.Deposit Money")
print("3.Withdraw Money")
print("4.Exit")



choice= input("Choose an option:       ")
match choice:
    case "1":
        password=input("Enter your pin")

        if password== account["pin"]:
            print("Checking Balance...")
        else:
            print("Try again!")

    case "2":
            amount=float(input("Enter deposit amount!"))

            if amount>0:
                account["balance"]=account["balance"]+amount
                print("Deposit successful!")
            else:
                print("Insuficient funds!")
    
            print(account["balance"])

    case "3":
        amount = float(input("Enter withdrawal amount!"))

        if amount <= account["balance"]:
            account["balance"] -= amount
            print("Wthdrawal successfull!")
        else:
            print("Insufficient Funds!")

    case "4":
        print("Thank you for using our mini-bank!")

    case _:
        print("Invalid Choice!")

    

