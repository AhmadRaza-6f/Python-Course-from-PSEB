# Question no 1

# for i in range(1, 51):
#     if(i % 3 == 0):
#         print("Fizz")
#     elif(i % 5 == 0):
#         print("Buzz")
#     else:
#         print("FizzBuzz")
# Question no 2


# sentence = input("Enter a sentence: ")

# words = sentence.lower().split()
# print(words)
# word_count = {}

# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1

# print(word_count)

# Question no 3
def clean_number(num):
    # Remove spaces, dashes, and parentheses
    cleaned = num.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
    # Convert 03xx format to +923xx so both formats match
    if cleaned.startswith("0") and len(cleaned) == 11:
        cleaned = "+92" + cleaned[1:]
    return cleaned


data = {}

while True:
    print("\n" + "=" * 35)
    print("        USER CONTACT MANAGER")
    print("=" * 35)
    print("1. ADD User")
    print("2. Search User")
    print("3. Show All Users")
    print("4. Quit")
    print("-" * 35)

    try:
        choice = int(input("Enter your choice (1-4): "))
    except ValueError:
        print("Error: Invalid input. Please enter a number between 1 and 4.")
        continue

    if choice == 1:
        name = input("Enter user name: ").strip().title()
        raw_number = input("Enter user number: ").strip()

        if not name or not raw_number:
            print("Error: Name and number cannot be empty.")
            continue

        number = clean_number(raw_number)

        if name in data:
            if number not in data[name]:
                data[name].append(number)
                print(f"Success: Added new number for {name}.")
            else:
                print(f"Warning: {number} is already saved under {name}.")
        else:
            data[name] = [number]
            print(f"Success: User added - {name} ({number})")

    elif choice == 2:
        name = input("Enter user name to search: ").strip().title()
        if name in data:
            numbers_str = ", ".join(data[name])
            print("\n" + "-" * 45)
            print(f"{'Name':<18} | {'Phone Numbers'}")
            print("-" * 45)
            print(f"{name:<18} | {numbers_str}")
            print("-" * 45)
        else:
            print(f"Error: User not found - {name}")

    elif choice == 3:
        if data:
            print("\n" + "=" * 45)
            print(f"{'Name':<18} | {'Phone Numbers'}")
            print("=" * 45)
            for name, numbers in data.items():
                numbers_str = ", ".join(numbers)
                print(f"{name:<18} | {numbers_str}")
            print("=" * 45)
        else:
            print("Notice: No users found.")

    elif choice == 4:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Error: Invalid choice. Please select 1, 2, 3, or 4.")
