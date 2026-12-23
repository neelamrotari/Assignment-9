def ChkDivisibility(No):
    if(No % 3 == 0 and No % 5 == 0):
        print("Divisible by 3 and 5")

def main():
    Value1 = int(input())
    ChkDivisibility(Value1)

if __name__ == "__main__":
    main()