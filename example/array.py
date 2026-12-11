N_MAX = 15


def read_array():
    arr = list()
    n = int(input("Enter number of elements: "))

    if n > N_MAX:
        print("Error: too many elements (max 15).")
        exit()

    print("Enter elements:")
    i = 0
    while (i < n):
        tmp = int(input(""))
        arr.append(tmp)
        i += 1
    return arr


def print_array(arr):
    print("Array:")
    i = 0
    while (i < len(arr)):
        print(arr[i], end=" ")
        i += 1
    print("")


arr = read_array()
print_array(arr)