from pathlib import Path
from runpy import run_path

MODULES = Path(__file__).resolve().parents[2] / "modules"
trading = run_path(str(MODULES / "resource-trading" / "main.py"))
caravans = run_path(str(MODULES / "caravan-raid" / "main.py"))

TITLE = "Торговля ресурсами"


def main():
    market = trading["Market"]()
    inventory = market.inventory
    while True:
        print(f"\n{TITLE}")
        print("2. Торговля ресурсами")
        print("3. Перехват каравана")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()

        if choice == "0":
            return
        elif choice == "2":
            trading["main"](market)
        elif choice == "3":
            raid = caravans["Raid"]()
            raid.resources = inventory
            caravans["main"](raid)
        else:
            print("Нет такого пункта меню.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
