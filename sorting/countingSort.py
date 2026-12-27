def counting_sort(array):
    if not array:
        return []
    min_val, max_val = min(array), max(array)
    size = max_val - min_val + 1
    c = [0] * size
    
    for x in array:
        c[x - min_val] += 1
        
    for i in range(1, size):
        c[i] += c[i - 1]
        
    output = [0] * len(array)
    for j in range(len(array) - 1, -1, -1):
        output[c[array[j] - min_val] - 1] = array[j]
        c[array[j] - min_val] -= 1
        
    return output

array = [12, 32, 44, 8, 16]
print("Before: ", array)
print("After: ", counting_sort(array))