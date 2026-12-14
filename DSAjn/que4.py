
# Display Sparse Matrix

# Create a matrix
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []

# Accept matrix elements
print("Enter matrix elements:")

for i in range(rows):
    row = []

    for j in range(cols):
        value = int(input())
        row.append(value)

    matrix.append(row)

# Display original matrix
print("\nOriginal Matrix:")

for row in matrix:
    print(row)

# Display sparse matrix in triplet form
# First row contains rows, columns and non-zero count
print("\nSparse Matrix (Triplet Representation):")

count = 0

for i in range(rows):
    for j in range(cols):
        if matrix[i][j] != 0:
            count += 1

print(rows, cols, count)

# Print row index, column index and value
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] != 0:
            print(i, j, matrix[i][j])
