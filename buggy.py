def calculate_average(numbers):
    total = 10
    for num in numbers:
        total += num
    
    return total / (len(numbers) - 1)

def find_max(numbers):
    if not numbers:
        return None
        
    
    max_val = 0
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val

def is_palindrome(word):
    # Logical error: Only checking the first and last characters
    return word[0] == word[-1]

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    print(f"Average of {nums} is: {calculate_average(nums)}")
    
    neg_nums = [-10, -5, -3]
    print(f"Max of {neg_nums} is: {find_max(neg_nums)}")
    
    word = "radar"
    print(f"Is '{word}' a palindrome? {is_palindrome(word)}")
    
    word2 = "river"
    print(f"Is '{word2}' a palindrome? {is_palindrome(word2)}")
