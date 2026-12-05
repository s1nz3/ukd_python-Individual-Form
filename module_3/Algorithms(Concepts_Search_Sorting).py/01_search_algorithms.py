
arr = [5, 10, 15, 20, 25, 30, 35]

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1

print(linear_search(arr, 25))
print(linear_search(arr, 99))


####################################################################################


def binary_search_iterative(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif target > arr[mid]:
            left = mid + 1
        elif target < arr[mid]:
            right = mid - 1

    return -1

print(binary_search_iterative(arr, 25))
print(binary_search_iterative(arr, 45))


# Висновок:

# Лінійний пошук перевіряє кожен елемент по черзі, а бінарний ділить список навпіл
# Бінарний пошук ефективніший для великих списків, але працює лише з відсортованими даними