from Marvellous import *

def main():
    print("Enter first number : ")
    Value1 = int(input())

    print("Enter second number : ")
    Value2 = int(input())

    Ret = Maximum(Value1, Value2)

    print("Maximum number is : ", Ret)
    
    Ret = Minimum(Value1, Value2)

    print("Minimum number is : ", Ret)

if __name__ == "__main__":
    main()