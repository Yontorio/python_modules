#!/usr/bin/env python3

import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    operations: dict = {
        'add': operator.add,
        'multiply': operator.mul,
        'max': max,
        'min': min,
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")

    return functools.reduce(operations[operation], spells)


def partial_enchanter(
    base_enchantment: Callable[[int, str, str], str]
) -> dict[str, Callable[[str], str]]:

    fire_enchant = functools.partial(base_enchantment, 50, "Fire")
    ice_enchant = functools.partial(base_enchantment, 50, "Ice")
    lightning_enchant = functools.partial(base_enchantment, 50, "Lightning")

    return {
        'fire': fire_enchant,
        'ice': ice_enchant,
        'lightning': lightning_enchant,
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:

    @functools.singledispatch
    def cast(spell: Any) -> str:
        return "Unknown spell type"

    @cast.register(int)
    def _damage_spell(spell: int) -> str:
        return f"{spell} damage"

    @cast.register(str)
    def _enchantment(spell: str) -> str:
        return spell

    @cast.register(list)
    def _multi_cast(spell: list) -> str:
        return f"{len(spell)} spells"

    return cast


if __name__ == "__main__":
    print("Testing spell reducer...")
    powers = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(powers, 'add')}")
    print(f"Product: {spell_reducer(powers, 'multiply')}")
    print(f"Max: {spell_reducer(powers, 'max')}")

    try:
        spell_reducer(powers, 'unknown')
    except ValueError as e:
        print(f"Error handled: {e}")

    print(f"Empty list: {spell_reducer([], 'add')}")

    print("\nTesting partial enchanter...")

    def base_enchant(power: int, element: str, target: str) -> str:
        return f"{element} enchantment on {target} with {power} power"

    enchantments = partial_enchanter(base_enchant)
    print(enchantments['fire']("Sword"))
    print(enchantments['ice']("Shield"))
    print(enchantments['lightning']("Staff"))

    print("\nTesting memoized fibonacci...")
    memoized_fibonacci.cache_clear()
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print(f"Cache info: {memoized_fibonacci.cache_info()}")

    print("\nTesting spell dispatcher...")
    cast = spell_dispatcher()
    print(f"Damage spell: {cast(42)}")
    print(f"Enchantment: {cast('fireball')}")
    print(f"Multi-cast: {cast(['a', 'b', 'c'])}")
    print(cast(3.14))
