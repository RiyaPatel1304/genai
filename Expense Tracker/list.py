"""
def second_highest_ascending(numbers):
    
    sorted_numbers = sorted(numbers)
    return sorted_numbers[-2]

nums = [10, 5, 20, 8, 15]

result = second_highest_ascending(nums)

print("Second Highest Number:", result)
"""




def highest(l1, n):
    l1.sort(reverse=True)
    return l1[n-1]
print(highest([1,5,7,8,3,4],3))    