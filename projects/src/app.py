from pathlib import Path
from runpy import run_path

MODULES = Path(__file__).resolve().parents[2] / "modules"
trading = run_path(str(MODULES / "resource-trading" / "main.py"))
caravans = run_path(str(MODULES / "caravan-raid" / "main.py"))

TITLE = "Главное меню"


def main():
    inventory = trading["Market"]().inventory
    while True:
        print(f"\n{TITLE}")
        print("2. Торговля ресурсами")
        print("3. Перехват каравана")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()

        if choice == "0":
            return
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
