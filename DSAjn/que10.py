
# Merge Sort

# Function to merge two sorted arrays
def merge(left, right):
    result = []

    i = 0
    j = 0

    # Compare elements of both arrays
    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements of left array
    result.extend(left[i:])

    # Add remaining elements of right array
    result.extend(right[j:])

    return result


# Function to perform merge sort
def merge_sort(arr):

    # Base condition
    if len(arr) <= 1:
        return arr

    # Divide array into two halves
    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    # Recursively sort both halves
    left = merge_sort(left)
    right = merge_sort(right)

    # Merge sorted halves
    return merge(left, right)


# Main program
arr = [45, 12, 89, 34, 10, 67, 23]

print("Original Array:", arr)

sorted_array = merge_sort(arr)

print("Sorted Array:", sorted_array)
