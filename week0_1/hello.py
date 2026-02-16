# Ask user for their name, remove whitespace from str and capitalize user's name
name = input("What's your name? ").strip().title()

# Split user's name into first and last name
first, last = name.split(" ")

# Say hello to user
print(f"hello, {first}")

#print("Hello, \"friend\"", name)

# positional parameters, named parameters (end, sep)

#print("Hello,", name, sep=" ")
#print("Hello, ", end="")
#print(name)

# print("Hello, " + name)
# "+" means concatenation | "=" means assignment

# print("Hello,", name)
# Doing it this way adds a space immediately after the first argument