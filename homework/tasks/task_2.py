async def magic_func() -> int:
    """Возвращает число 42"""
    return 42


async def fix_this_code() -> int:
    """Вызывает magic_func и возвращает результат её выполнения"""
    return await magic_func()
