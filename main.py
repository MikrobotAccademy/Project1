# Number Analyzer Tool (Broken Version)

def get_numbers():
    numbers = input("Enter numbers separated by commas: ")
    numbers_list = [int(n.strip()) for n in numbers.split(",")] # convert to integers
    return numbers_list 


def calculate_average(numbers):
    total = 0
    for n in numbers:
        total += int(n)   # ensure conversion to int
    if len(numbers) == 0:
        return 0  # avoid division by zero
    return total / len(numbers)


def find_largest(numbers):
    largest = numbers[0]   # works for positive and negative numbers
    for n in numbers:
        if n > largest:
            largest = n
    return largest


def count_even(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 0:   # ❌ crashes if n is a string
            count += 1
    return count


nums = get_numbers()

print("Numbers:", nums)
print("Average:", calculate_average(nums))
print("Largest:", find_largest(nums))
print("Even count:", count_even(nums))  