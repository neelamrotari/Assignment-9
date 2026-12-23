def ChkGreater(No1, No2):
    if(No1 > No2):
        pass
        print(str(No1) + " is greater") 
    else:
        print(str(No2) + " is greater")

def main():
    Value1 = int(input("Enter first number :"))
    Value2 = int(input("Enter second number :"))
    ChkGreater(Value1, Value2)

if __name__ == "__main__":
    main()