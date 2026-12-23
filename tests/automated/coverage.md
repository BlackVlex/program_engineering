# ПЗ №8. Связь ручных тест-кейсов с автотестами

Нумерация взята из docs/README.md (ФТ, UC) и tests/manual/test-cases/ (TC). Ожидания заданы в ПЗ7, затем перенесены в assert. Все значения ниже фиксированы, без расчёта ожидаемого той же функцией.

| Участник / ФТ, UC | Ручной TC | Автоматизированный тест | Условие |
|---|---|---|---|
| Суркин / ФТ-08, UC-03, SD-03 | TC-MAP-01..04, TC-MAP-07..10 | test_map.py::test_inspection_boundaries[TC-MAP-...] | Допустимые границы 0,1,99,100 на обеих осях, данные местности |
| Суркин / ФТ-08, UC-03 | TC-MAP-05,06,11,12 | test_map.py::test_outside_japan[TC-MAP-...] | -1 и 101 на обеих осях, отказ без data |
| Суркин / ФТ-08, UC-03 | TC-MAP-13 | test_map.py::test_reconnaissance | 150 пехотинцев и лагерь, smoke |
| Суркин / ФТ-08, UC-03 | TC-MAP-14 | test_map.py::test_no_reconnaissance | Нет данных, отправка разведки предложена |
| Суркин / ФТ-08, UC-03 | TC-MAP-15 | test_map.py::test_noninteger_coordinates | Ошибка консольного ввода abc |
| Суркин / ФТ-08, UC-03 | TC-MAP-16 | test_map.py::test_unknown_action | Неизвестный тип запроса, данные отсутствуют |
| Панкратов / ФТ-04, UC-02, SD-02 | TC-TR-01 | test_trading.py::test_buy_success | Железо 2, баланс 950, smoke |
| Панкратов / ФТ-04, UC-02 | TC-TR-02 | test_trading.py::test_insufficient_currency | 41 железо, отказ по деньгам и сообщение |
| Панкратов / ФТ-04, UC-02 | TC-TR-03 | test_trading.py::test_sell_success | Продажа 3 дерева, баланс 1030 |
| Панкратов / ФТ-04, UC-02 | TC-TR-04 | test_trading.py::test_sell_more_than_inventory | Продажа 11 при остатке 10, отказ |
| Панкратов / ФТ-04, UC-02 | TC-TR-05 | test_trading.py::test_zero_quantity_cli | Нулевое количество, отказ на входе CLI |
| Панкратов / ФТ-04, UC-02 | TC-TR-06..09 | test_trading.py::test_buy_boundaries[TC-TR-...] | Количество 1,39,40,41; балансы 975,25,0,1000; последний набор пересекается с TC-TR-02, проверяет границу |
| Панкратов / ФТ-04, UC-02 | TC-TR-10 | test_trading.py::test_unknown_resource | Камень не продаётся, баланс и остаток сохранены |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-01 | test_caravan.py::test_successful_raid | Добыча 3 железа, отряд 47, снабжение 94, smoke |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-02 | test_caravan.py::test_retreat | Охрана 91 x 10, отступление без добычи |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-03 | test_caravan.py::test_ambush_defeat | Охрана 50 x 10, засада, отряд 15 |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-04 | test_caravan.py::test_ambush_victory | Победа при засаде, добыча и снабжение |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-05,06 | test_caravan.py::test_guard_count_boundary[TC-RAID-...] | 0 и 1 охранник; шаг проверки предусловия в классе Raid |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-07 | test_caravan.py::test_empty_cargo | Пустой груз, отказ без потерь |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-08 / BUG-01 | test_caravan.py::test_duplicate_caravan_id | Новый Caravan с уже разграбленным ID, отказ |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-09 / BUG-02 | test_caravan.py::test_invalid_ambush_flag | x вместо y/n в CLI; состояние сохранено |
| Игнатушин / ФТ-05, UC-04 | TC-RAID-11 | test_caravan.py::test_unknown_cargo | Неизвестный ресурс, отказ |
| Команда / ФТ-04,05,08, UC-02,04,03 | TC-E2E-01 | test_integration.py::test_raid_sell_shared_inventory_and_scouting | Реальное общее меню, грабёж, продажа, повторное чтение запаса, разведка |

Итого: 37 исполняемых случаев (16 карта, 10 торговля, 10 караваны, 1 интеграционный). У торговли 9 различных ситуаций при 10 исполнениях, так как TC-TR-02 и TC-TR-09 проверяют один вход 41 с отдельными утверждениями. Все участники превышают минимум трёх различных проверок.

TC-TR-11 (обмен), TC-MAP-17/18 (отправка разведки, маршрут), TC-RAID-10 (выбор при засаде) остаются Blocked согласно ПЗ7: соответствующие интерфейсы отсутствуют. Не добавлены заведомо проходящие заглушки. Полное визуальное представление игры не входит в автоматизацию консольного прототипа.
