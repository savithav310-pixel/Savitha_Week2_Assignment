def check_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True
try:
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))
    if start <= 0 or end <= 0:
        print("Please enter positive numbers only.")
    else:
        count = 0
        print("\nPrime numbers are:")
        for number in range(start, end + 1):
            if check_prime(number):
                print(number, end=" ")
                count += 1
                if count % 10 == 0:
                    print()
except:
    print("Invalid input! Please enter numbers only.")
