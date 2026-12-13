from pathlib import Path
from runpy import run_path

MODULES = Path(__file__).resolve().parents[2] / "modules"
scouting = run_path(str(MODULES / "map-scouting" / "main.py"))
trading = run_path(str(MODULES / "resource-trading" / "main.py"))
caravans = run_path(str(MODULES / "caravan-raid" / "main.py"))

TITLE = "Карта и разведка"


def main():
    inventory = trading["Market"]().inventory
    while True:
        print(f"\n{TITLE}")
        print("1. Карта и разведка")
        print("2. Торговля ресурсами")
        print("3. Перехват каравана")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()

        if choice == "0":
            return
        elif choice == "1":
            scouting["main"]()
        elif choice == "2":
            market = trading["Market"]()
            market.inventory = inventory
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
