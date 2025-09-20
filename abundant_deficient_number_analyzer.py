def sum_of_divisors(n):
    total = 1 
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            total += i
            if i != n // i: 
                total += n // i
    return total if n != 1 else 0

def classify_number(n):
    div_sum = sum_of_divisors(n)
    if div_sum > n:
        return "Abundant"
    elif div_sum < n:
        return "Deficient"
    else:
        return "Perfect"

print("           Abundant vs. Deficient Number Analyzer           ")
print("------------------------------------------------------------")

try:
    num = int(input("\nEnter a number: "))
    if num <= 0:
        print("Please enter a positive integer.")
        exit()
except ValueError:
    print("Invalid input. Please enter a valid integer.")
    exit()

result = classify_number(num)
print(f"\nThe number {num} is {result}.")
