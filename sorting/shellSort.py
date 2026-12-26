def shell_sort(array, n):
    gap = n // 2
    
    while gap > 0:
        for i in range(int(gap), n):
            temp = array[i]
            j = i
            while j >= gap and array[j-gap] > temp:
                array[j] = array[j-gap]
                j = j - gap
                array[j] = temp
                
        gap = gap // 2
        
array = [33, 45, 62, 12, 98]
n = len(array)
print("Array before sorting: ")
print(array)
shell_sort(array, n)
print("Array after sorting: ")
print(array)