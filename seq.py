from collections.abc import Callable, Iterable
from itertools import islice
from typing import Generic, TypeVar

T = TypeVar('T')
U = TypeVar('U')


class Seq(Generic[T]):
    """Цепочка ленивых операций над элементами последовательности"""

    def __init__(self, items: Iterable[T]) -> None:
        """Создает итератор без чтения элементов"""
        self._items = iter(items)

    def map(self, transform: Callable[[T], U]) -> 'Seq[U]':
        """Преобразовывает каждый запрошенный элемент"""
        return Seq(map(transform, self._items))

    def filter(self, predicate: Callable[[T], bool]) -> 'Seq[T]':
        """Оставляет элементы, прошедшие проверку"""
        return Seq(filter(predicate, self._items))

    def take(self, n: int) -> list[T]:
        """Берет до n следующих элементов"""
        return list(islice(self._items, n))


if __name__ == '__main__':
    numbers = [1, 2, 3, 4, 5]
    seq = Seq(numbers)
    result = seq.filter(lambda n: n % 2 == 0).map(lambda n: n + 10).take(3)
    assert result == [12, 14]
    print(result)
