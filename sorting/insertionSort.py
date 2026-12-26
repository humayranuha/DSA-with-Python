def insertion_sort(array, size):
    for i in range(1, size):
        key = array[i]
        j = i
        
        while j > 0 and array[j-1] > key:
            array[j] = array[j-1]
            j -= 1
        array[j] = key
        
        
array = [5, 4, 3, 2, 1]
n = len(array)
print("Array before sorting: ")
print(array)
insertion_sort(array, n)
print("Array after sorting: ")
print(array)