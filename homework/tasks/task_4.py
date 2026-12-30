async def task_1(i: int) -> str:
    """Записывает вход в task_1 и вызывает следующую корутину"""
    if i == 0:
        return '1'
    return '1' + await task_2(i // 2 if i > 5 else i - 1)


async def task_2(i: int) -> str:
    """Записывает вход в task_2 и вызывает следующую корутину"""
    if i == 0:
        return '2'
    if i % 2 == 0:
        return '2' + await task_1(i // 2)
    return '2' + await task_2(i - 1)


async def coroutines_execution_order(i: int = 42) -> int:
    """Возвращает последовательность входов в корутины в виде числа"""
    return int(await task_1(i))
