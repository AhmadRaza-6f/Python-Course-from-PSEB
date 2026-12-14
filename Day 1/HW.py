# # '''
# # number = int(input("Enter the Number: "))

# # if number < 0:
# #     print("Entered wrong number")
# # elif(number % 2 == 0):
# #     print("Number is Even")
# # else:
# #     print("Number is Odd")
    
# # '''

# # # ============== Exercise no 2 ===========================

# # FIXED_CHARGES = 450

# # # (upper_limit_of_slab, rate_per_unit, flat_tax)
# # SLABS = [
# #     (100, 21, 10),
# #     (200, 26, 15),
# #     (300, 30, 20),
# #     (400, 34, 25),
# #     (500, 38, 30),
# #     (700, 42, 35),
# #     (float("inf"), 46, 40),  # anything above 700 units
# # ]


# # def calculate_bill(units):
# #     """Return (rate, energy_charges, tax, total) for the given units."""
# #     if units == 0:
# #         return 0, 0, 0, FIXED_CHARGES

# #     for limit, rate, tax in SLABS:
# #         if units <= limit:
# #             energy = units * rate
# #             return rate, energy, tax, energy + tax


# # def get_units():
# #     """Keep asking until the user enters a valid non-negative number."""
# #     while True:
# #         try:
# #             units = int(input("Enter units consumed: "))
# #             if units < 0:
# #                 print("Units cannot be negative. Try again.\n")
# #                 continue
# #             return units
# #         except ValueError:
# #             print("Please enter a valid whole number.\n")


# # def print_bill(units):
# #     rate, energy, tax, total = calculate_bill(units)

# #     print("\n" + "=" * 36)
# #     print("        MEPCO ELECTRICITY BILL")
# #     print("=" * 36)
# #     print(f"Units consumed     : {units}")

# #     if units == 0:
# #         print(f"Fixed charges      : Rs {FIXED_CHARGES}")
# #     else:
# #         print(f"Rate per unit      : Rs {rate}")
# #         print(f"Energy charges     : Rs {energy}")
# #         print(f"Tax                : Rs {tax}")

# #     print("-" * 36)
# #     print(f"TOTAL BILL         : Rs {total}")
# #     print("=" * 36)


# # print_bill(get_units())

# # # ============================= Exercise no 3 ===========================
# # # name = input("Enter your full name: ")
# # # year = input("Enter your birth year: e.g 2004:  ")

# # # username = name.lower().replace(" ", "")

# # # print("Recommended usernames:")
# # # print(username + year)
# # # print(username + "_" + year)
# # # print(username + "." + year)
# # # print(year + username)

# # for x in range(11, 110):
# #     print(f"{x}")

# sum = 0 
# for x in range(11):
#     sum += x
#     print(f"{x}")
# print(f"Sum of first 10 numbers is: {sum}")

# n = 4
# print(f"Sum of first  numbers is: {n * (n + 1) // 2}")


