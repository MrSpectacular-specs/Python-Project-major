name = input("Enter your name: ")

# FIX 1 (type): convert both counts so arithmetic works
classes_held = int(input("Classes held: "))
classes_attended = int(input("Classes attended: "))

# FIX 2 (indentation): stray indent removed
print("Hello", name)

# FIX 3 (logic): guard against division by zero
if classes_held == 0:
    print("Classes held must be greater than zero.")
else:
    percentage = classes_attended / classes_held * 100
    # FIX 4 (syntax): f-string replaces the broken concatenation
    print(f"Your attendance is {percentage:.1f}%")
