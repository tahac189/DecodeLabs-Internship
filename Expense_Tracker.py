total:int=0
def Add_Amount(amount):
    global total
    total+=amount
def Total_Amount():
    print(f"Total Amount: {total}")
def main():
    while True:
        print("\n 1.Add amount \n 2.Total amount \n 3.Exit")        
        choice:int=int(input("\n Enter your choice(1-3): "))
        if(choice==1):
            amount:int=int(input("Enter the amount: "))
            Add_Amount(amount)
        elif(choice==2):
            Total_Amount()
        elif(choice==3):
            print("Good Bye!")
            break
        else:
            print("Invalid choice!")
            continue
        
if __name__=="__main__":
    main()
    