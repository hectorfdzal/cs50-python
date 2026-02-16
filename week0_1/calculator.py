def main():
    x = int(input("What's x? "))
    print("x squared is", square(x))

def square(n):
    return pow(n, 2)

main()


#x = float(input("What's x? "))
#y = float(input("What's y? "))

#z = x / y

#print(f"{z:.2f}")

#z = round(x / y, 2)

#print(f"{z:,}")

#z = int(x) + int(y)
#print(z)

#print(int(input("What's x? ")) + int(input("What's y? ")))