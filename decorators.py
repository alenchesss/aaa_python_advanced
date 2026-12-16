import sys
from contextlib import redirect_stdout
from datetime import datetime
from functools import wraps


def run_with_timestamps(function, /, *args, **kwargs):
    """Вызывает функцию с метками времени"""
    stream = sys.stdout
    original_write = stream.write
    if getattr(original_write, '_adds_timestamps', False):
        return function(*args, **kwargs)

    at_line_start = True

    def my_write(text):
        """Выводит текст с метками и возвращает длину исходного текста"""
        nonlocal at_line_start

        for fragment in text.splitlines(keepends=True):
            if at_line_start and fragment not in ('\n', '\r', '\r\n'):
                original_write(f'[{datetime.now():%Y-%m-%d %H:%M:%S}]: ')
            original_write(fragment)
            at_line_start = fragment.endswith(('\n', '\r'))

        return len(text)

    my_write._adds_timestamps = True
    stream.write = my_write
    try:
        return function(*args, **kwargs)
    finally:
        stream.write = original_write


def timed_output(function):
    """Добавляет метку времени к каждой непустой строке вывода функции"""
    @wraps(function)
    def wrapper(*args, **kwargs):
        """Включить метки времени на время вызова функции."""
        return run_with_timestamps(function, *args, **kwargs)

    return wrapper


def redirect_output(filepath):
    """Создает декоратор для записи стандартного вывода в файл"""
    def decorator(function):
        """Перенаправляет вывод функции в файл при каждом вызове"""
        @wraps(function)
        def wrapper(*args, **kwargs):
            """Перезаписывает файл выводом функции и возвращает её результат"""
            with open(filepath, 'w', encoding='utf-8') as output_file:
                with redirect_stdout(output_file):
                    return function(*args, **kwargs)

        return wrapper

    return decorator


@timed_output
def print_greeting(name):
    """Выводит приветствие с указанным именем"""
    print(f'Hello, {name}!')


@redirect_output('./function_output.txt')
def calculate():
    """Записывает в файл степени чисел от 1 до 19 с показателями от 1 до 4"""
    for power in range(1, 5):
        for num in range(1, 20):
            print(num ** power, end=' ')
        print()


if __name__ == '__main__':
    run_with_timestamps(print, '1, 2, 3')
    print_greeting('Nikita')
    calculate()
