print("*****Multiplication Table*****")
def print_multiplication_table(rows, cols, search_num):
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            val = i * j
            if val == search_num:
                print(f"[{val}]", end="\t")
            else:
                print(val, end="\t")
        print() 
while True:
    try:
        rows = int(input("Enter Row: "))
        if rows <= 0:
            print("Exiting program.")
            break
        cols = int(input("Enter Col: "))
        if cols <= 0:
            print("Exiting program.")
            break
        search_num = int(input("Search: "))

        
        print_multiplication_table(rows, cols, search_num)
        print() 
    except ValueError:
        print("Please enter a valid whole number.")