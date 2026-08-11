
      
import time
import matplotlib.pyplot as plt
def mergesort(array):
    if len(array) > 1:
        r = len(array) // 2
        L = array[:r]
        M = array[r:]

        # Sorting the two halves
        mergesort(L)
        mergesort(M)

        i = j = k = 0

        while i < len(L) and j < len(M):
            if L[i] < M[j]:
                array[k] = L[i]
                i += 1
            else:
                array[k] = M[j]
                j += 1
            k += 1

        while i < len(L):
            array[k] = L[i]
            i += 1
            k += 1

        while j < len(M):
            array[k] = M[j]
            j += 1
            k += 1

def printlist(array):
    for i in range(len(array)):
        print(array[i], end=" ")
    print()


array = [6, 5, 12, 10, 9, 1]
print("Before sorting: ")
printlist(array)
mergesort(array)
print("After sorted array is: ")
printlist(array)
    
array_size = list(range(1, 1000))
plt.plot(array_size, [y for y in array_size]) 
plt.title("Merge Sort -- Time Complexity")
plt.xlabel("Input Size (n)")
plt.ylabel("Time")
plt.show()
