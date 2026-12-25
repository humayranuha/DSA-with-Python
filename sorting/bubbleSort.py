def bubble_sort(array, size):
    swap = 0
    for i in range(size):
        for j in range(size-i-1):
            if (array[j] > array[j+1]):
                temp = array[j + 1]
                array[j + 1] = array[j]
                array[j] = temp
                swap = 1
            
        if (not swap):
            break
        
        
array = [5, 4, 3, 2, 1]
n = len(array)
print("Array before sorting: ")
print(array)
bubble_sort(array, n)
print("Array after sorting: ")
print(array)