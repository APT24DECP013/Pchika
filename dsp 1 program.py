import time
import matplotlib.pyplot as plt


start_time = time.time()

def linearsearch(a, key):
    n = len(a)
    for i in range(n):
        if a[i] == key:
            return i
    return -1
a = [13, 24, 35, 46, 57, 68, 79]
print("The array elements are:", a)

k = int(input("Enter the key element to search: "))

i = linearsearch(a, k)

if i == -1:
    print("Search Unsuccessful")
else:
    print("Search Successful, key found at location:", i + 1)

end = time.time()
print("Runtime of the program is:", end - start_time)

x = list(range(1, 1000))
y = [i for i in x]

plt.plot(x, y)
plt.xlabel("Input size")
plt.ylabel("Time")
plt.title("Linear Search Time Complexity O(n)")
plt.show()
