import random
import time


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def partition(arr, low, high):
    # Random pivot
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def measure_time(sort_func, arr):
    arr_copy = arr.copy()

    start = time.time()

    if sort_func.__name__ == "quick_sort":
        sort_func(arr_copy, 0, len(arr_copy) - 1)
    else:
        result = sort_func(arr_copy)
        if result is not None:
            arr_copy = result

    end = time.time()

    return (end - start) * 1000     # milliseconds


def generate_datasets():
    sizes = [1000, 5000, 10000]
    datasets = {}

    for size in sizes:
        random_list = [random.randint(1, 100000) for _ in range(size)]
        sorted_list = sorted(random_list)
        reverse_list = sorted_list[::-1]

        datasets[(size, "random")] = random_list
        datasets[(size, "sorted")] = sorted_list
        datasets[(size, "reverse")] = reverse_list

    return datasets

def test_correctness():
    arr = [5, 2, 9, 1, 5, 6]

    print("\nCorrectness Check:")

    a = arr.copy()
    insertion_sort(a)
    print("Insertion:", a)

    b = merge_sort(arr.copy())
    print("Merge:", b)

    c = arr.copy()
    quick_sort(c, 0, len(c) - 1)
    print("Quick:", c)


def run_experiments():
    datasets = generate_datasets()

    print("\nExecution Time (ms):")
    print("-" * 60)
    print(f"{'Size':<8}{'Type':<10}{'Insertion':<15}{'Merge':<15}{'Quick'}")
    print("-" * 60)

    for (size, dtype), arr in datasets.items():
        t1 = measure_time(insertion_sort, arr)
        t2 = measure_time(merge_sort, arr)
        t3 = measure_time(quick_sort, arr)

        print(f"{size:<8}{dtype:<10}{t1:<15.2f}{t2:<15.2f}{t3:.2f}")

if __name__ == "__main__":
    print("Sorting Performance Analyzer\n")

    test_correctness()
    run_experiments()
