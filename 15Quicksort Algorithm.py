import time

# Quick sort in Python

# function to find the partition position
def partition(array, low, high):

  # choose the rightmost element as pivot
  pivot = array[high]

  # pointer for greater element
  i = low - 1

  # traverse through all elements
  # compare each element with pivot
  for j in range(low, high):
    if array[j] <= pivot:
      # if element smaller than pivot is found
      # swap it with the greater element pointed by i
      i = i + 1

      # swapping element at i with element at j
      (array[i], array[j]) = (array[j], array[i])

  # swap the pivot element with the greater element specified by i
  (array[i + 1], array[high]) = (array[high], array[i + 1])

  # return the position from where partition is done
  return i + 1

# function to perform quicksort
def quickSort(array, low, high):
  if low < high:

    # find pivot element such that
    # element smaller than pivot are on the left
    # element greater than pivot are on the right
    pi = partition(array, low, high)

    # recursive call on the left of pivot
    quickSort(array, low, pi - 1)

    # recursive call on the right of pivot
    quickSort(array, pi + 1, high)


data = [
57, 12, 93, 41, 76, 25, 8, 64, 39, 105,
3, 250, 187, 99, 46, 72, 11, 54, 66, 81,
143, 7, 218, 37, 150, 2, 84, 196, 124, 45,
29, 275, 68, 91, 122, 31, 19, 244, 6, 202,
134, 178, 221, 58, 170, 14, 241, 111, 199, 88,
275, 210, 132, 163, 42, 182, 117, 269, 101, 33,
5, 260, 214, 16, 185, 109, 147, 71, 90, 267,
26, 1, 200, 139, 178, 63, 86, 49, 232, 193,
80, 152, 184, 236, 120, 276, 99, 69, 270, 54,
162, 135, 244, 115, 195, 38, 187, 167, 108, 97,
143, 204, 53, 7, 212, 36, 91, 172, 265, 145,
209, 44, 179, 15, 188, 20, 259, 136, 74, 183,
178, 34, 250, 166, 130, 192, 180, 22, 105, 154,
191, 79, 89, 234, 207, 177, 118, 47, 26, 262,
11, 153, 221, 52, 133, 73, 9, 150, 186, 215,
39, 55, 85, 48, 190, 203, 229, 106, 71, 264,
31, 210, 116, 157, 43, 99, 18, 146, 230, 40,
81, 13, 148, 256, 246, 98, 124, 249, 205, 197,
51, 178, 156, 224, 238, 66, 139, 128, 110, 144,
254, 33, 75, 217, 93, 182, 173, 68, 151, 260,
119, 234, 25, 142, 4, 165, 141, 183, 235, 56,
267, 101, 201, 176, 188, 219, 167, 276, 131, 161,
41, 249, 199, 173, 253, 223, 208, 214, 121, 96,
45, 255, 242, 151, 125, 30, 72, 171, 158, 62,
248, 52, 111, 103, 134, 184, 47, 267, 263, 135,
160, 198, 60, 177, 122, 168, 61, 22, 222, 259,
218, 237, 87, 64, 194, 146, 59, 91, 32, 172,
129, 212, 49, 174, 170, 143, 251, 154, 267, 102,
138, 233, 140, 225, 272, 241, 109, 260, 155, 276,
89, 268, 229, 84, 253, 21, 92, 58, 174, 237,
232, 190, 15, 252, 186, 205, 69, 114, 120, 206,
73, 164, 159, 148, 76, 85, 108, 27, 265, 239,
230, 44, 272, 240, 95, 259, 20, 10, 48, 42,
77, 50, 225, 245, 126, 94, 216, 119, 123, 107,
257, 232, 174, 206, 261, 151, 138, 243, 266, 37,
200, 144, 198, 173, 174, 188, 106, 16, 249, 70,
34, 52, 245, 175, 55, 247, 220, 177, 260, 97,
142, 21, 216, 162, 8, 65, 178, 61, 270, 214,
11, 180, 165, 187, 196, 19, 133, 46, 41, 256
]

print("Unsorted Array")
print(data)

size = len(data)

start = time.time()   # mulai hitung waktu
quickSort(data, 0, size - 1)
end = time.time()     # selesai hitung waktu

print('Sorted Array in Ascending Order:')
print(data)
print(f"Waktu eksekusi: {end - start:.6f} detik")
