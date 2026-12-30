import abc
import asyncio


class AbstractModel(abc.ABC):
    """Определяет интерфейс синхронной модели"""

    @abc.abstractmethod
    def compute(self):
        """Выполняет вычисление модели"""


class Handler:
    """Обрабатывает запросы с помощью синхронной модели"""

    def __init__(self, model: AbstractModel):
        self._model = model

    async def handle_request(self) -> None:
        """Запускает блокирующую модель в рабочем потоке"""
        await asyncio.to_thread(self._model.compute)
