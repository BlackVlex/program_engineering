# modules/caravan-raid/main.py

class Caravan:
    def __init__(self, caravan_id, guard_type, guard_count, guard_power,
                 cargo, has_ambush):
        self.caravan_id = caravan_id
        self.guard_type = guard_type
        self.guard_count = guard_count
        self.guard_power = guard_power
        self.cargo = cargo              # dict: ресурс -> количество
        self.has_ambush = has_ambush
        self.looted = False


class Raid:
    def __init__(self):
        # Состояние отряда игрока
        self.unit_type = "Кавалерия"
        self.unit_count = 50
        self.unit_power = 12
        self.fatigue = 0                # от 0 до 100
        # Ресурсы игрока (пополняются при успешном грабеже)
        self.resources = {"Дерево": 0, "Еда": 0, "Железо": 0}
        # Снабжение противника (ослабляется при грабеже)
        self.enemy_supply = 100
        self.looted_ids = set()

    def show_status(self):
        print("\n--- Статус отряда ---")
        print(f"Тип: {self.unit_type}, Кол-во: {self.unit_count}, "
              f"Сила: {self.unit_power}, Усталость: {self.fatigue}")
        print(f"Ресурсы: {self.resources}")
        print(f"Снабжение противника: {self.enemy_supply}")

    def _validate_raid(self, caravan):
        if caravan.looted or caravan.caravan_id in self.looted_ids:
            return "Ошибка: караван уже разграблен."
        if self.unit_count <= 0:
            return "Ошибка: отряд небоеспособен (нет юнитов)."
        if not (0 <= self.fatigue <= 100):
            return "Ошибка: усталость вне диапазона от 0 до 100."
        if caravan.guard_count <= 0:
            return "Ошибка: у каравана нет охраны (некорректные данные)."
        if not caravan.cargo:
            return "Ошибка: груз каравана пуст."
        return None

    def _player_strength(self):
        # Усталость снижает эффективную силу: при значении 100 сила уменьшается вдвое
        fatigue_factor = 1.0 - (self.fatigue / 200.0)
        return self.unit_count * self.unit_power * fatigue_factor

    def _guard_strength(self, caravan):
        return caravan.guard_count * caravan.guard_power

    def raid(self, caravan):
        error = self._validate_raid(caravan)
        if error:
            print(error)
            return "no_attack"

        player_str = self._player_strength()
        guard_str = self._guard_strength(caravan)

        # А1: охрана значительно сильнее, поэтому отряд отступает
        if guard_str > player_str * 1.5:
            print("Охрана слишком сильна. Отряд отступает (А1).")
            return "retreat"

        # А2: засада
        if caravan.has_ambush:
            print("Засада! Римский скрытый отряд атакует (А2).")
            # При засаде эффективная сила игрока снижается на 30%
            player_str *= 0.7

        # Расчёт боя
        if player_str >= guard_str:
            loss_ratio = guard_str / (player_str + guard_str)
            losses = int(self.unit_count * loss_ratio)
            self.unit_count -= losses

            # Грабёж: ресурсы игроку, снабжение противника ослабляется
            loot = dict(caravan.cargo)
            for res, qty in loot.items():
                self.resources[res] = self.resources.get(res, 0) + qty
            supply_drop = min(self.enemy_supply, sum(loot.values()) * 2)
            self.enemy_supply -= supply_drop
            caravan.looted = True
            self.looted_ids.add(caravan.caravan_id)

            print(f"Победа! Потери: {losses} юнитов.")
            print(f"Захвачено: {loot}. Снабжение противника -{supply_drop}.")
            return "success"
        else:
            # Поражение в засаде / бою
            losses = int(self.unit_count * 0.7)
            self.unit_count -= losses
            print(f"Поражение. Потери: {losses} юнитов. Отряд отступает.")
            return "ambush_defeat"


def main(raid=None):
    if raid is None:
        raid = Raid()
    print("Перехват вражеского каравана (для выхода введите 'exit')")

    while True:
        raid.show_status()
        action = input("\nДействие (raid/exit): ").strip().lower()

        if action == "exit":
            break
        elif action == "raid":
            try:
                cid = int(input("ID каравана: "))
                gcount = int(input("Количество охраны: "))
                gpower = int(input("Сила охраны: "))
                if gcount <= 0 or gpower <= 0:
                    raise ValueError
            except ValueError:
                print("Ошибка: введите корректные положительные числа.")
                continue

            cargo = {}
            n = input("Сколько типов ресурсов в грузе? ").strip()
            try:
                n = int(n)
                if n < 0:
                    raise ValueError
            except ValueError:
                print("Ошибка: введите неотрицательное число.")
                continue
            for _ in range(n):
                res = input("  Ресурс (Дерево/Еда/Железо): ").strip().capitalize()
                try:
                    qty = int(input(f"  Количество '{res}': "))
                    if qty <= 0:
                        raise ValueError
                except ValueError:
                    print("Ошибка: количество должно быть положительным.")
                    qty = 0
                if qty > 0:
                    cargo[res] = qty

            ambush_flag = input("Есть ли засада? (y/n): ").strip().lower()
            if ambush_flag not in {"y", "n"}:
                print("Ошибка: Введите y или n.")
                continue
            ambush = ambush_flag == "y"
            if any(name not in raid.resources for name in cargo):
                print("Ошибка: неизвестный ресурс в грузе.")
                continue
            caravan = Caravan(cid, "Римская охрана", gcount, gpower, cargo, ambush)
            raid.raid(caravan)
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()
