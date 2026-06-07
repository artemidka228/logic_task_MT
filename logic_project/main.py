from programs import get_fibonacci_multitape_mt


def main():
    print("ПОДСЧЕТ N ЧИСЛА ФИБОНАЧЧИ ЧЕРЕЗ 3 ЛЕНТОЧНУЮ МТ")

    mt = get_fibonacci_multitape_mt()

    for n in range(1, 20):
        input_tapes = ["1" * n, "", ""]
        result = mt.run(input_tapes)

        fib_unary = max(result[1], result[2], key=len)
        fib_number = len(fib_unary)

        print(f"n = {n}")
        print(f"F_{n} = {fib_number}\n")


if __name__ == "__main__":
    main()