def f3():
    "Lists"
    f3_var = [1, 2, 3]
    f3_var2 = [4, 5]
    return f3_var + f3_var2


def f2():
    "Strings"
    f3_result = f3()
    str_to_append = "Debuggers changed my life"
    f3_result.append(str_to_append)
    return f3_result


def f1():
    "Numbers"
    f2_result = f2()
    bad_variable_name = 101010
    f2_result.append(bad_variable_name)
    return f2_result


def main():
    f1_result = f1()
    main_var = "Some main variable"
    print(f1_result)


if __name__ == "__main__":
    main()
