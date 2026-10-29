#my_toolkit.py - a collection of reusable functions for common calculations

# calculate average of a list of numbers
numbers = [45, 67, 88, 90, 12, 122, 25, 854, 88, 77, 84, 102, 55, 88]

def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

average = calculate_average(numbers)



# find maximum and minimum
def find_max_and_min(numbers):
# loop throught list
    if not numbers:
        return None
    
    min_value = numbers[0]
    max_value = numbers[0]

    for number in numbers:  
        if number < min_value:
            min_value = number
        elif number > max_value:
            max_value = number 
    return min_value, max_value
     


# count occurrences(items, target)
def count_occurrences(items, target):
    if not items:
        return 0
    count = 0
    for item in items:
        if item == target:
            count += 1
    return count



# is_palindrome(text)
def is_palindrome(text):
    if not text:
        return False
    text = text.replace(" ", "").lower()
    return text == text[::-1]



# create_report(title, scores)
def create_report(title, scores):
    if not scores:
        return "No scores available."
    average = calculate_average(scores)
    max_score, min_score = find_max_and_min(scores)
    report = f"Report: {title}\n"
    report += f"Average: {average}\n"
    report += f"Maximum: {max_score}\n"
    report += f"Minimum: {min_score}\n"
    return report


# test section - test each function to make sure it works
if __name__ == "__main__":
    test_scores = [85, 92, 78, 95, 88, 70, 93]

    print(f"Average: {calculate_average(test_scores)}")
    print(f"Max/Min: {find_max_and_min(test_scores)}")
    print(f"Count of 85: {count_occurrences(test_scores, 85)}")
    print(f"'racecar' palindrome: {is_palindrome("racecar")}")
    print(f"'hello' palindrome: {is_palindrome("hello")}")
    print()
    print(create_report("Class Scores", test_scores))



# edge cases
if __name__ == "__main__":
    print(f"Average of empty list: {calculate_average([])}")
    print(f"Max/Min of empty list: {find_max_and_min([])}")
    print(f"Count of 85 multiple times: {count_occurrences([85, 85, 85], 85)}")
    print(f"Palindrome with spaces, single characters, and mixed case 'A man a plan a canal Panama': {is_palindrome("A man a plan a canal Panama")}")