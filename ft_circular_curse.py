#!/usr/bin/env python3

from alchemy.grimoire import record_spell, validate_ingredients


def main() -> None:
    print("=== Circular Curse Breaking ===")
    print()

    print("Testing ingredient validation:")
    result = validate_ingredients("fire air")
    print(f'validate_ingredients("fire air"): {result}')
    result = validate_ingredients("dragon scales")
    print(f'validate_ingredients("dragon scales"): {result}')
    print()

    print("Testing spell recording with validation:")
    result = record_spell("Fireball", "fire air")
    print(f'record_spell("Fireball", "fire air"): {result}')
    result = record_spell("Dark Magic", "shadow")
    print(f'record_spell("Dark Magic", "shadow"): {result}')
    print()

    print("Testing late import technique:")
    result = record_spell("Lightning", "air")
    print(f'record_spell("Lightning", "air"): {result}')
    print()

    print("Circular dependency curse avoided using late imports!")
    print("All spells processed safely!")


if __name__ == "__main__":
    main()
