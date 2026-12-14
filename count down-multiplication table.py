def count_down():
    count = int(input("choose a number for the count down: "))
    while count > 0:
        print(count)
        count -= 1
    print("Blast off!")


def multiplication_table():
    num = int(input("give me a number: "))
    for x in range(1, 11):
        sum = x * num
        print(f"{x}*{num}={sum}")
