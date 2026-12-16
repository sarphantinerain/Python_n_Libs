from name_function import formatted_name


if __name__ == "__main__":
    first_name = input("Имя: ")
    last_name = input("Фамилия: ")
    middle_name = input("Отчество (необязательно): ")
    print(formatted_name(first_name, last_name, middle_name))
