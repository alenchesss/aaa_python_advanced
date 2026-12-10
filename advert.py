import json
from keyword import iskeyword
from types import SimpleNamespace


def _set_fields(obj, mapping):
    """Записывает ключи словаря как атрибуты"""
    for key, value in mapping.items():
        name = f'{key}_' if iskeyword(key) else key
        setattr(obj, name, _convert_value(value))


def _convert_value(value):
    """Преобразует вложенные словари"""
    if isinstance(value, dict):
        obj = SimpleNamespace()
        _set_fields(obj, value)
        return obj
    if isinstance(value, list):
        return [_convert_value(item) for item in value]
    return value


class Advert:
    """Объявление с обязательным заголовком и неотрицательной ценой"""

    def __init__(self, mapping):
        if 'title' not in mapping:
            raise ValueError('У объявления должен быть заголовок')
        fields = dict(mapping)
        self.price = fields.pop('price', 0)
        _set_fields(self, fields)

    @property
    def price(self):
        """Возвращает цену объявления"""
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError('Цена не может быть отрицательной')
        self._price = value

    def __str__(self):
        return f'{self.title} | {self.price} ₽'


class ColorizeMixin:

    def __str__(self):
        text = super().__str__()
        return f'\x1b[{self.repr_color_code}m{text}\x1b[0m'


# super() в миксине вызывает Advert.__str__, потому что Advert идёт
# сразу после ColorizeMixin в порядке поиска методов ColoredAdvert
class ColoredAdvert(ColorizeMixin, Advert):
    repr_color_code = 33


class Status:
    def __str__(self):
        return 'В наличии'


class ColoredStatus(ColorizeMixin, Status):
    repr_color_code = 32


def main():
    """Запускает проверки из задания"""
    listing = json.loads('''{
        "title": "Вельш-корги",
        "price": 1000,
        "class": "dogs",
        "location": {"address": "Тишково"},
        "photos": [{"url": "https://example.com/corgi.jpg"}]
    }''')
    advert = Advert(listing)
    assert advert.location.address == 'Тишково'
    assert advert.photos[0].url == 'https://example.com/corgi.jpg'
    assert advert.class_ == 'dogs'
    assert str(advert) == 'Вельш-корги | 1000 ₽'

    free_advert = Advert({'title': 'Учебник'})
    assert free_advert.price == 0
    free_advert.price = 200
    assert free_advert.price == 200
    assert str(free_advert) == 'Учебник | 200 ₽'

    assert str(ColoredAdvert(listing)) == '\x1b[33mВельш-корги | 1000 ₽\x1b[0m'
    assert str(ColoredStatus()) == '\x1b[32mВ наличии\x1b[0m'

    try:
        Advert({'price': 100})
    except ValueError:
        pass
    else:
        raise AssertionError('Объявление без заголовка должно вызвать '
                             'ValueError')

    try:
        Advert({'title': 'Учебник', 'price': -1})
    except ValueError:
        pass
    else:
        raise AssertionError('Отрицательная начальная цена должна'
                             'вызвать ValueError')

    try:
        free_advert.price = -1
    except ValueError:
        assert free_advert.price == 200
    else:
        raise AssertionError('Присваивание отрицательной цены должно'
                             'вызвать ValueError')


if __name__ == '__main__':
    main()
