from programs import get_unary_sum_standard_mt, get_unary_sum_multitape_mt


def main():
    print("Пример 1: 1-ленточная МТ")
    mt1 = get_unary_sum_standard_mt()
    input1 = "11+1+111" # 2 + 1 + 3 = 6
    result1 = mt1.run(input1)
    print(f"Вход: {input1}\nРезультат: {result1}\nДлина: {len(result1)}\n")

    print("Пример 2: 2-ленточная МТ")
    mt2 = get_unary_sum_multitape_mt()
    input2 = ["11+1+111", ""]
    result2 = mt2.run(input2)
    print(f"Вход Лента 1: {input2[0]}\nРезультат Лента 2: {result2[1]}\nДлина: {len(result2[1])}\n")

    print("Пример 3: 2-ленточная МТ")
    input3 = ["1+1111+1+11", ""] # 1 + 4 + 1 + 2 = 8
    result3 = mt2.run(input3)
    print(f"Вход Лента 1: {input3[0]}\nРезультат Лента 2: {result3[1]}\nДлина: {len(result3[1])}")


if __name__ == "__main__":
    main()