#!/usr/bin/env python3

import alchemy.elements

from alchemy.elements import create_water

from alchemy.potions import healing_potion as heal

from alchemy.elements import create_earth, create_fire
from alchemy.potions import strength_potion


def main() -> None:
    """Demonstrate different import transmutation methods."""
    print("=== Import Transmutation Mastery ===")
    print()

    print("Method 1 - Full module import:")
    result = alchemy.elements.create_fire()
    print(f"alchemy.elements.create_fire(): {result}")
    print()

    print("Method 2 - Specific function import:")
    result = create_water()
    print(f"create_water(): {result}")
    print()

    print("Method 3 - Aliased import:")
    result = heal()
    print(f"heal(): {result}")
    print()

    print("Method 4 - Multiple imports:")
    print(f"create_earth(): {create_earth()}")
    print(f"create_fire(): {create_fire()}")
    result = strength_potion()
    print(f"strength_potion(): {result}")
    print()

    print("All import transmutation methods mastered!")


if __name__ == "__main__":
    main()
