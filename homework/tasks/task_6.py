import abc
import asyncio
import logging
from typing import Coroutine


class AbstractLongTaskCreator(abc.ABC):
    """Определяет интерфейс создания длительной корутины"""

    @abc.abstractmethod
    def create_long_task(self) -> Coroutine:
        """Создаёт корутину"""


class BackgroundCoroutinesWatcher:
    """Хранит ссылки на фоновые задачи и управляет их завершением"""

    def __init__(self):
        self._running_tasks: set[asyncio.Task] = set()

    def schedule_soon(self, coro: Coroutine) -> None:
        """Планирует корутину без ожидания её завершения"""
        task = asyncio.create_task(coro)
        self._running_tasks.add(task)
        task.add_done_callback(self._remove_from_running_task)

    def _remove_from_running_task(self, task: asyncio.Task) -> None:
        self._running_tasks.discard(task)
        if not task.cancelled():
            error = task.exception()
            if error is not None:
                logging.getLogger(__name__).error(
                    'Background task failed',
                    exc_info=(type(error), error, error.__traceback__),
                )

    async def close(self) -> None:
        """Отменяет все выполняющиеся задачи и ожидает их завершения"""
        tasks = list(self._running_tasks)
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)


class FastHandlerWithLongBackgroundTask:
    """Запускает длительную работу в фоне при получении запроса"""

    def __init__(
        self, long_task_creator: AbstractLongTaskCreator,
        bcw: BackgroundCoroutinesWatcher,
    ):
        self._long_task_creator = long_task_creator
        self._bcw = bcw

    async def handle_request(self) -> None:
        """Планирует длительную работу и быстро возвращает управление"""
        self._bcw.schedule_soon(self._long_task_creator.create_long_task())

    async def close(self) -> None:
        """Останавливает незавершённые фоновые задачи"""
        await self._bcw.close()
