#modules/map-scouting/main.py

#функция обработки запроса к карте
def get_map_data(x, y, request_type):
    #ограничения карты (только Япония, согласно UC-03)
    #допустим, карта имеет размеры от 0 до 100 по X и Y
    if not (0 <= x <= 100 and 0 <= y <= 100):
        return {"status": "error", "message": "Навигация заблокирована: выход за пределы Японии."}

    #логика для разведки
    if request_type == "разведка":
        #имитация: если координаты попадают в "зону противника" (например, x > 50)
        if x > 50:
            return {
                "status": "success", 
                "message": "Данные разведки получены.",
                "data": {"enemy_troops": 150, "type": "пехота", "camp": True}
            }
        else:
            return {"status": "error", "message": "Нет разведданных о противнике в этом секторе. Отправьте разведку."}

    #логика для осмотра
    elif request_type == "осмотр":
        return {
            "status": "success", 
            "message": "Местность осмотрена.",
            "data": {"terrain": "равнина", "resources": "железо", "market": False}
        }
    
    else:
        return {"status": "error", "message": "Неизвестный тип запроса. Используйте 'осмотр' или 'разведка'."}


def main():
    print("Модуль карты и разведки (UC-03)")
    print("Введите координаты для проверки (целые числа).")
    
    try:
        x_str = input("Введите координату X: ")
        y_str = input("Введите координату Y: ")
        x = int(x_str)
        y = int(y_str)
        
        req = input("Введите тип действия ('осмотр' или 'разведка'): ").strip().lower()
        
        #вызов бизнес-логики
        result = get_map_data(x, y, req)
        
        #вывод результата
        print("\nРезультат")
        if result["status"] == "success":
            print(f"УСПЕХ: {result['message']}")
            print(f"Данные: {result.get('data')}")
        else:
            print(f"ОШИБКА: {result['message']}")
            
    except ValueError:
        print("\nОШИБКА: Координаты должны быть целыми числами.")

if __name__ == "__main__":
    main()