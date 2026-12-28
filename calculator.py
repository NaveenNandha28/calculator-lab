from add import add
from subtract import subtract

def main():
    a = float(input("First number: "))
    op = input("Operator (+ or -): ")
    b = float(input("Second number: "))

    if op == "+":
        print(add(a, b))
    elif op == "-":
        print(subtract(a, b))
    else:
        print("Invalid operator")

if __name__ == "__main__":
    main()
