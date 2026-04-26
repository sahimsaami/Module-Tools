from dataclasses import dataclass
from enum import Enum
from typing import List
import sys


class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"


@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: OperatingSystem


@dataclass(frozen=True)
class Person:
    name: str
    age: int
    preferred_operating_system: OperatingSystem


def parse_age(age_str: str) -> int:
    try:
        age = int(age_str)
    except ValueError:
        print("Age must be an integer", file=sys.stderr)
        sys.exit(1)

    if age < 0:
        print("Age must be non-negative", file=sys.stderr)
        sys.exit(1)

    return age


def parse_operating_system(os_str: str) -> OperatingSystem:
    for os in OperatingSystem:
        if os.value.lower() == os_str.lower():
            return os

    valid = ", ".join(os.value for os in OperatingSystem)
    print(f"Invalid operating system. Valid options are: {valid}", file=sys.stderr)
    sys.exit(1)


def count_laptops_by_os(laptops: List[Laptop], os: OperatingSystem) -> int:
    return sum(1 for laptop in laptops if laptop.operating_system == os)


def main() -> None:
    laptops = [
        Laptop(1, "Dell", "XPS", 13, OperatingSystem.ARCH),
        Laptop(2, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
        Laptop(3, "Dell", "XPS", 15, OperatingSystem.UBUNTU),
        Laptop(4, "Apple", "MacBook", 13, OperatingSystem.MACOS),
        Laptop(5, "Apple", "MacBook", 14, OperatingSystem.MACOS),
    ]

    name = input("Enter your name: ").strip()
    age_input = input("Enter your age: ").strip()
    os_input = input("Enter your preferred operating system: ").strip()

    age = parse_age(age_input)
    preferred_os = parse_operating_system(os_input)

    person = Person(name=name, age=age, preferred_operating_system=preferred_os)

    preferred_count = count_laptops_by_os(laptops, person.preferred_operating_system)
    print(f"There are {preferred_count} laptops available with {preferred_os.value}")

    best_os = None
    best_count = preferred_count

    for os in OperatingSystem:
        count = count_laptops_by_os(laptops, os)
        if count > best_count:
            best_os = os
            best_count = count

    if best_os is not None:
        print(
            f"If you're willing to accept {best_os.value}, "
            f"you're more likely to get a laptop ({best_count} available)."
        )


if __name__ == "__main__":
    main()