from multiprocessing import Pool

arr = [8 ,5, 3, 6, 1, 0]

def sort_arr(a):
    return sorted(a)

if __name__ == "__main__":
    with Pool() as p:
        result = p.map(sort_arr, [arr[:3], arr[3:]])

    sorted_arr = sorted(result[0] + result[1])
    print("Sorted Array: " ,sorted_arr)