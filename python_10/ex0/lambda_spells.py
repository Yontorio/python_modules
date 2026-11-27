#!/usr/bin/env python3

def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda a: a['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f"* {s} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    if not mages:
        return {'max_power': 0, 'min_power': 0, 'avg_power': 0.0}

    return {
        'max_power': max(mages, key=lambda m: m['power'])['power'],
        'min_power': min(mages, key=lambda m: m['power'])['power'],
        'avg_power': round(
                        sum(map(lambda m: m['power'], mages)) / len(mages), 2
                    )
    }


if __name__ == "__main__":
    artifacts = [
        {'name': 'Fire Staff', 'power': 65, 'type': 'relic'},
        {'name': 'Light Prism', 'power': 98, 'type': 'weapon'},
        {'name': 'Wind Cloak', 'power': 117, 'type': 'armor'},
        {'name': 'Crystal Orb', 'power': 108, 'type': 'weapon'}
    ]
    print("\nTesting artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    print(
        f"{sorted_artifacts[0]['name']} ({sorted_artifacts[0]['power']} power)"
        f" comes before "
        f"{sorted_artifacts[1]['name']} ({sorted_artifacts[1]['power']} power)"
    )

    mages = [
        {'name': 'Casey', 'power': 65, 'element': 'lightning'},
        {'name': 'Jordan', 'power': 82, 'element': 'ice'},
        {'name': 'Riley', 'power': 95, 'element': 'lightning'},
        {'name': 'Zara', 'power': 100, 'element': 'light'},
        {'name': 'Storm', 'power': 80, 'element': 'shadow'}
    ]
    print("\nTesting power filter...")
    strong_mages = power_filter(mages, 70)
    for mage in strong_mages:
        print(f"  {mage['name']} (power: {mage['power']})")

    spells = ['darkness', 'tsunami', 'shield', 'blizzard']
    print("\nTesting spell transformer...")
    transformed = spell_transformer(spells)
    print(" ".join(transformed))

    print("\nTesting mage stats...")
    stats = mage_stats(mages)
    print(f"Max power: {stats['max_power']}")
    print(f"Min power: {stats['min_power']}")
    print(f"Avg power: {stats['avg_power']}")
