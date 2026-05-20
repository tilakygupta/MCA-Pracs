from multiprocessing import Pool

A = [[1,2],[3,4]]
B = [[5,6],[7,8]]

def multiply_row(i):
    row = []
    for j in range(2):
        sum_val = 0
        for k in range(2):
            sum_val += A[i][k] * B[k][j]

        row.append(sum_val)
    return row

if __name__ == "__main__":

    with Pool() as p:
     result = p.map(multiply_row, [0,1])

    print("Result Matrix")
    for row in result:
        print(row)