account={
    "name":"Mulki",
    "balance":5000,
    "currency": "KES"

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
        print("Checking Balance...")

    case "2":
        print("Depositing Money...")

    case "3":
        print("Withdrawng Money...")

    case "4":
        print("Thank you for using our mini-bank!")

    case _:
        print("Invalid Choice!")

    

