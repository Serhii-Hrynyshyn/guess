from random import randrange

"""
                                    Гра: Вгадай число
    1. Задаємо мінімільне та максимальне можливі значення числового діапазону.
    2. Починаємо вгадувати згенероване компютером число.
    
    Особливості: при досягненні числа що різниться від загаданого менше трьох одиниць, ми отримаємо повідомлення.
"""


def get_comp_number() -> dict:
    minimal_value = input_data("Enter minimal value: ")
    max_value = input_data("Enter maximal value: ")
    comp_number = randrange(minimal_value, max_value + 1)
    return {
        "minimal_value": minimal_value,
        "max_value": max_value,
        "comp_number": comp_number,
    }


def input_data(tasks_text: str) -> int:
    while True:
        try:
            return int(input(f"{tasks_text}"))
        except ValueError:
            print("Please enter a valid value")


def get_my_number(minimal_value: int, max_value: int) -> int:
    return int(
        input(f"Enter the number between {str(minimal_value)} and {str(max_value)}:")
    )


def check_a_choice(computer_number, my_number: int):
    if abs(computer_number - my_number) < 3:
        print("Very HOT! You are the closest...")
    elif my_number > computer_number:
        print("This number is too big \n")
    elif my_number < computer_number:
        print("This number is too small \n")


def main() -> None:
    print("Hello, let's play with me game Guess the number!\n")
    start_value_list = get_comp_number()
    minimal_value, max_value, computer_number = (
        start_value_list["minimal_value"],
        start_value_list["max_value"],
        start_value_list["comp_number"],
    )
    print(f"Guess the number from {minimal_value} till {max_value}\n")
    my_number = get_my_number(minimal_value, max_value)
    while my_number != computer_number:
        check_a_choice(computer_number, my_number)
        my_number = get_my_number(minimal_value, max_value)
    print("Congratulation, You are the Winner!")


if __name__ == "__main__":
    main()
