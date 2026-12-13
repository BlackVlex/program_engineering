# modules/resource-trading/main.py

class Market:
    def __init__(self):
        # Начальное состояние игрока
        self.currency = 1000  # Игровая валюта
        self.inventory = {"Дерево": 10, "Еда": 50, "Железо": 0}
        
        # Ассортимент рынка
        self.prices = {"Дерево": 10, "Еда": 5, "Железо": 25}

    def show_status(self):
        print(f"\n--- Статус игрока ---")
        print(f"Валюта: {self.currency} монет")
        print(f"Инвентарь: {self.inventory}")
        print(f"Цены на рынке: {self.prices}")

    def buy_resource(self, resource, amount):
        if resource not in self.prices:
            print(f"Ошибка: Ресурс '{resource}' не продается на этом рынке.")
            return
        
        total_cost = self.prices[resource] * amount
        if self.currency < total_cost:
            print(f"Ошибка: Недостаточно валюты. Нужно {total_cost}, у вас {self.currency}.")
            return
            
        self.currency -= total_cost
        self.inventory[resource] = self.inventory.get(resource, 0) + amount
        print(f"Успешно куплено {amount} ед. '{resource}' за {total_cost} монет.")

    def sell_resource(self, resource, amount):
        if resource not in self.prices or self.inventory.get(resource, 0) < amount:
            print(f"Ошибка: У вас нет {amount} ед. '{resource}' в инвентаре.")
            return
            
        total_earn = self.prices[resource] * amount
        self.currency += total_earn
        self.inventory[resource] -= amount
        print(f"Успешно продано {amount} ед. '{resource}'. Получено {total_earn} монет.")

def main(market=None):
    if market is None:
        market = Market()
    print("Добро пожаловать на рынок! (Для выхода введите 'exit')")
    
    while True:
        market.show_status()
        action = input("\nДействие (buy/sell/exit): ").strip().lower()
        
        if action == "exit":
            break
        elif action in ["buy", "sell"]:
            res = input("Название ресурса (Дерево/Еда/Железо): ").capitalize()
            try:
                amt = int(input("Количество: "))
                if amt <= 0: raise ValueError
            except ValueError:
                print("Ошибка: Введите корректное положительное число.")
                continue
                
            if action == "buy":
                market.buy_resource(res, amt)
            else:
                market.sell_resource(res, amt)
        else:
            print("Неизвестная команда.")

if __name__ == "__main__":
    main()