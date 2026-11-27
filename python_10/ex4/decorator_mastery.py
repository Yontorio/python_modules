#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any
import functools
import inspect
import time


def spell_timer(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        signature = inspect.signature(func)

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            bound_args = signature.bind(*args, **kwargs)
            power = bound_args.arguments.get("power", 0)

            if not isinstance(power, int) or power < min_power:
                return "Insufficient power for this spell"

            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(
                            f"Spell failed, retrying... "
                            f"(attempt {attempt}/{max_attempts})"
                        )
            return (f"Spell casting failed after {max_attempts} attempts")
        return wrapper
    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        return all(char.isalpha() or char == " " for char in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":

    print("Testing spell timer...")

    @spell_timer
    def fireball() -> str:
        time.sleep(0.1)
        return "Fireball cast!"

    print(f"Result: {fireball()}")

    print("\nTesting power validator...")

    @power_validator(min_power=20)
    def lightning(target: str, power: int) -> str:
        return f"Lightning strikes {target} for {power} damage"

    print(lightning("Orc", 25))
    print(lightning("Orc", 5))

    print("\nTesting retrying spell...")

    def create_unstable_spell() -> Callable:
        attempts = 0

        @retry_spell(max_attempts=3)
        def unstable_spell() -> str:
            nonlocal attempts
            attempts += 1
            if attempts <= 3:
                raise RuntimeError("Spell unstable!")
            return "Waaaaaaagh spelled !"
        return unstable_spell

    unstable_spell = create_unstable_spell()
    print(unstable_spell())
    print(unstable_spell())

    print("\nTesting MageGuild...")

    print(MageGuild.validate_mage_name("John Constantine"))
    print(MageGuild.validate_mage_name("Za"))

    guild = MageGuild()

    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("fireball", 5))
