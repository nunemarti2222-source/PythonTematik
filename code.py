def even_numbers(numbers):
    nums=[]
    for num in numbers:
        if num % 2 == 0:
            nums.append(num)
    return nums
