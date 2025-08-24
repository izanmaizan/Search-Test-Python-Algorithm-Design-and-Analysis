import time

# Counting Sort in Python
def countingSort(array):
    max_element = max(array)
    min_element = min(array)
    range_of_elements = max_element - min_element + 1

    # Buat array count dan output
    count = [0] * range_of_elements
    output = [0] * len(array)

    # Hitung frekuensi setiap elemen
    for i in range(len(array)):
        count[array[i] - min_element] += 1

    # Update count[i] agar berisi posisi elemen pada output[]
    for i in range(1, len(count)):
        count[i] += count[i - 1]

    # Bangun output array
    for i in range(len(array) - 1, -1, -1):
        output[count[array[i] - min_element] - 1] = array[i]
        count[array[i] - min_element] -= 1

    # Copy output ke array asli
    for i in range(len(array)):
        array[i] = output[i]


# Data contoh
data = [8, 7, 2, 1, 0, 9, 6]
print("Unsorted Array:")
print(data)

# Estimasi waktu mulai
start_time = time.time()

# Sorting
countingSort(data)

# Estimasi waktu selesai
end_time = time.time()

print("Sorted Array in Ascending Order:")
print(data)

print(f"Waktu eksekusi: {(end_time - start_time):.6f} detik")
