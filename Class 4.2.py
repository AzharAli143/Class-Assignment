import array

# Array: stores only integers
arr = array.array('i', [1, 2, 3, 4, 5])
print("Array:", arr)
print("Array Item:", arr[0])

# List (ArrayList behavior): can store mixed types
arr_list = [1, "hello", 3.5, True]
print("ArrayList:", arr_list)
print("ArrayList Item:", arr_list[1])
