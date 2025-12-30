def quick_sort(arr):
    if len(arr)<= 1:
        return arr
    pivot = arr[-1]
    left = []
    right = []
    for i in range(len(arr)-1):
        if arr[i]< pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quick_sort(left) + [pivot] + quick_sort(right)

numbers = [5, 3, 1, 4, 2]
print("لیست اولیه:", numbers)
sorted_number = quick_sort(numbers)
print("لیست مرتب شده", sorted_number)