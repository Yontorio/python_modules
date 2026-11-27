#!/usr/bin/env python3

from collections.abc import Callable

Spell = Callable[[str, int], str]


def spell_combiner(
        spell1: Spell, spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:
    def combined(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def conditional_caster(
        condition: Callable[[str, int], bool], spell: Spell
) -> Spell:
    def conditional_spell(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return conditional_spell


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    def sequence(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return sequence


if __name__ == "__main__":
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power} damage"

    def heal(target: str, power: int) -> str:
        return f"Heal restores {target} for {power} HP"

    def shield(target: str, power: int) -> str:
        return f"Shield protects {target} with {power} armor"

    print("\nTesting spell combiner...")
    result = spell_combiner(fireball, heal)("Dragon", 10)
    print(f"Combined spell result: {result[0]}, {result[1]}")

    print("\nTesting power amplifier...")
    print(f"Original: {fireball('Dragon', 10)}")
    print(f"Amplified: {power_amplifier(fireball, 3)('Dragon', 10)}")

    print("\nTesting conditional caster...")
    strong_only = conditional_caster(
        lambda target, power: power >= 20, fireball
    )
    print(f"Power 25: {strong_only('Goblin', 25)}")
    print(f"Power 5:  {strong_only('Goblin', 5)}")

    print("\nTesting spell sequence...")
    results = spell_sequence([fireball, heal, shield])("Dragon", 15)
    for r in results:
        print(f"{r}")
