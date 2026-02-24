#!/usr/bin/env python3

import alchemy.transmutation


def main() -> None:
    print("=== Pathway Debate Mastery ===")
    print()

    print("Testing Absolute Imports (from basic.py):")
    result = alchemy.transmutation.lead_to_gold()
    print(f"lead_to_gold(): {result}")
    result = alchemy.transmutation.stone_to_gem()
    print(f"stone_to_gem(): {result}")
    print()

    print("Testing Relative Imports (from advanced.py):")
    result = alchemy.transmutation.philosophers_stone()
    print(f"philosophers_stone(): {result}")
    result = alchemy.transmutation.elixir_of_life()
    print(f"elixir_of_life(): {result}")
    print()

    print("Testing Package Access:")
    result = alchemy.transmutation.lead_to_gold()
    print(f"alchemy.transmutation.lead_to_gold(): {result}")
    result = alchemy.transmutation.philosophers_stone()
    print(f"alchemy.transmutation.philosophers_stone(): "
          f"{result}")
    print()

    print("Both pathways work! Absolute: clear, Relative: concise")


if __name__ == "__main__":
    main()
