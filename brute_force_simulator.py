print("Brute Force Attack Simulator")
print()

password = input("Set a numeric password: ")

attempts = 0

for guess in range(1, 100000):
    attempts = attempts + 1

    if str(guess) == password:
        print()
        print("Password Found Successfully")
        print("Password:", password)
        print("Total Attempts:", attempts)
        break

print()
print("Example simulation completed")
print("Security Recommendation:")
print("Use long passwords with letters, numbers and symbols to avoid brute force attacks")