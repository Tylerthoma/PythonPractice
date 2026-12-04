
# Named constant
ROWS = 7

# Outer loop controls the rows
for row in range(1, ROWS + 1):

    # Inner loop controls the columns
    for column in range(row):
        print("*", end=" ")

    # Move to the next line
    print()
