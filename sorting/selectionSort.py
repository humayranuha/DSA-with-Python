def selection_sort(array, size):
    for i in range(size):
        imin = i
        for j in range(i+1, size):
            if array[j] < array[imin]:
                imin = j
        temp = array[i]
        array[i] = array[imin]
        array[imin] = temp
        
        
array = [5, 4, 3, 2, 1]
n = len(array)
print("Array before sorting: ")
print(array)
selection_sort(array, n)
print("Array after sorting: ")
print(array)