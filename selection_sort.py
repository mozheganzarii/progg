def selection_sort(arr):
    n= len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j]<arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr     
           
numbers = [5,3,1,4,2]
sorted_numbers = selection_sort(numbers)
print("لیست اولیه :", numbers)
print("لیست مرتب شده ",sorted_numbers)     