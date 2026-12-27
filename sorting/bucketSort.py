def bucket_sort(array):
    if not array:
        return
    
    n = len(array)
    buckets = [[] for _ in range(n)]
    
    for x in array:
        idx = min(int(n * x), n - 1) # assumes 0 <= x < 1
        buckets[idx].append(x)
        
    for b in buckets:
        b.sort()
        
    k = 0
    for b in buckets:
        for x in b:
            array[k] = x
            k = k + 1
    return array

array = [.42, .32, .33, .52, .37, .47, .51]
print("Sorted array: ", bucket_sort(array))