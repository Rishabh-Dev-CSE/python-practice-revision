def tableGame(num):
    for n in range(2, num+1):
        with open(f"tables/table_of_{n}.txt", "a") as f:
            f.write(f'The table of {num} \n')
            for n1 in range(1, 11):
                f.write(f"{n} x {n1} = {n * n1}\n")
    return 0

num = int(input("Enter The number of table : "))
tableGame(num)