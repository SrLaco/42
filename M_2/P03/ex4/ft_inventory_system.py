#!/usr/bin/env python3
import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inv: dict[str, int] = {}
    for param in args:
        if ":" not in param:
            print(f"Error - invalid parameter '{param}'")
            continue
        pairs = param.split(":")

        if len(pairs) != 2:
            print(f"Error - invalid parameter '{param}'")
            continue
        item, qt_str = pairs

        if item in inv:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            qt = int(qt_str)
            inv[item] = qt
        except ValueError as e:
            print(f"Quantity error for '{item}': {e}")

    return inv


def analyze_inventory(inv: dict[str, int]) -> None:
    print(f"Got inventory: {inv}")

    item_list: list[str] = list(inv.keys())
    print(f"Item list: {item_list}")

    total: int = sum(inv.values())
    print(f"Total quantity of the {len(item_list)} items: {total}")

    if total == 0:
        return

    for item, qt in inv.items():
        print(f"Item {item} represents {round((qt / total) * 100, 1)}%")

    def get_quantity(item: str) -> int:
        return inv[item]

    most = max(inv, key=get_quantity)
    print(f"Item most abundant: {most} with quantity {inv[most]}")

    least = min(inv, key=get_quantity)
    print(f"Item least abundant: {least} with quantity {inv[least]}")


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    if inventory:
        analyze_inventory(inventory)
        inventory.update({"magic_item": 1})
        print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
