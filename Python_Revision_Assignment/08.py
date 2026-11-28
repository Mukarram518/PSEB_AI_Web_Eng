def print_triangle(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j,end=" ")
        print()


print_triangle(4)