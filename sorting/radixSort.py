def count_sort(a, pos):
    n = len(a)
    output = [0] * n
    count = [0] * 10
    
    for i in range(n):
        idx = a[i] // pos
        count[idx % 10] += 1
        
    for i in range(1, 10):
        count[i] += count[i - 1]
        
    i = n - 1
    while i >= 0:
        idx = a[i] // pos
        output[count[idx % 10] - 1] = a[i]
        count[idx % 10] -= 1
        i -= 1
        
    for i in range(n):
        a[i] = output[i]
        
    
def radix_sort(a):
    if not a:
        return []
    
    # Handle negative numbers by shifting
    min_val = min(a)
    offset = 0
    
    if min_val < 0:
        offset = -min_val
        for i in range(len(a)):
            a[i] += offset
            
    max_val = max(a)
    pos = 1
    while max_val // pos > 0:
        count_sort(a, pos)
        pos *= 10
        
    # Undo the shift
    for i in range(len(a)):
        a[i] -= offset
        

a = [236, 15, 333, 27, 9, 108, 76, 498]
print("Before sorting array elements are: ")
print(a)
radix_sort(a)
print("After sorting array elements are: ")
print(a)