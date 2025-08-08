import json
from random import *
from time import *
import copy

from sozdanie_heroi import*
from faight_fail import *
from klasu import *

def meny_persong(heroi_igr, mob_hp_parts1):
    if mob_hp_parts1 is None:
        mob_hp_parts1 = heroi_igr.body_parts.copy()

    while True:
        bp = heroi_igr.body_parts
        equipment_lines = heroi_igr.equipment_print().splitlines()
        inventory_lines = heroi_igr.item_heroi_print().splitlines()

        left_column = [
            f"Имя: {heroi_igr.Name}|Уровень: {heroi_igr.level}",
            f"Расса: {heroi_igr.rasa}",
            f"опыт: {heroi_igr.oput}/{heroi_igr.level * 100}",
        ] + equipment_lines + [
            f"Инвентарь {heroi_igr.Background}:"
        ] + inventory_lines + [
            f"Броня: {heroi_igr.armor}",
            f"Урон: {heroi_igr.demage}|типы урона: {heroi_igr.skill1}, {heroi_igr.skill2}, {heroi_igr.skill3}",
        ]

        right_column = [
            f"{'сила:':<14}{heroi_igr.strength}",
            f"{'ловкость:':<14}{heroi_igr.agility}",
            f"{'восприятие:':<14}{heroi_igr.perception}",
            f"{'выносливость:':<14}{heroi_igr.Endurance}",
            f"{'интеллект:':<14}{heroi_igr.Intelligence}",
        ]

        print("—" * 115)
        for i in range(max(len(left_column), len(right_column))):
            left = left_column[i] if i < len(left_column) else ""
            right = right_column[i] if i < len(right_column) else ""
            print(f"{left:<45}{right:>45}")
        print("—" * 115)

        print(
            f"Здоровье конечностей {heroi_igr.Name}:\n"
            f"[Голова:     {bp['head']}/{mob_hp_parts1['head']}]   [Торс:       {bp['torso']}/{mob_hp_parts1['torso']}]\n"
            f"[Левая рука: {bp['left_arm']}/{mob_hp_parts1['left_arm']}]   [Правая рука: {bp['right_arm']}/{mob_hp_parts1['right_arm']}]\n"
            f"[Левая нога: {bp['left_leg']}/{mob_hp_parts1['left_leg']}]   [Правая нога: {bp['right_leg']}/{mob_hp_parts1['right_leg']}]\n"
            f"ХП: {heroi_igr.Hp} | Мана: {heroi_igr.Mana} | выносливость: {heroi_igr.Stamina}"
        )
        print("—" * 115)
        print("магия:")
        for i in magia_heroi:
            print(i.print_magia())
        print("—" * 115)
        print("умения")
        for indx, umenie in enumerate(ymenie_personag, 1):
            print(f"{indx}. {umenie.print_umenie()}")
        print("—" * 115)

        try:
            vubor_deistvi_usera = int(input("выберете действия:\n 1 - надеть предмет \n 2 - снять предмет  \n 3 - выкинуть предмет \n 4 - повысить уровень \n 5 - выйти из меню \n > "))
        except ValueError:
            print("Введите корректное число.")
            continue

        if vubor_deistvi_usera == 1:
            print("Инвентарь:")
            print(heroi_igr.item_heroi_print())

            kakoe_imya = input("Введите точное имя предмета, который хотите надеть: ").strip()
            item = heroi_igr.get_item_by_name(kakoe_imya)

            if item:
                if heroi_igr.equip_item(item):
                    print(f"Предмет '{item.name}' успешно надет.")
                else:
                    print("Не удалось надеть предмет.")
            else:
                print("Такого предмета нет в инвентаре.")

        elif vubor_deistvi_usera == 2:
            print("Слоты с экипировкой:")
            print(heroi_igr.equipment_print())

            slot = input("Введите слот, из которого хотите снять предмет (helmet, armor_tors, boots, weapon_1, weapon_2): ").strip()

            if slot in heroi_igr.equipment:
                success = heroi_igr.unequip_item(slot)
                if success:
                    print(f"Предмет из слота '{slot}' успешно снят и добавлен в инвентарь.")
                else:
                    print("Не удалось снять предмет.")
            else:
                print("Такого слота не существует.")

        elif vubor_deistvi_usera == 3:
            print("Ваш инвентарь:")
            for i, item in enumerate(heroi_igr.inventory):
                if item is not None:
                    print(f"{i}: {item.item_print()}")
                else:
                    print(f"{i}: [пусто]")

            try:
                index = int(input("Введите номер предмета, который хотите выкинуть: "))
                if 0 <= index < len(heroi_igr.inventory):
                    item = heroi_igr.inventory[index]
                    if item is not None:
                        heroi_igr.delete_item(index)
                        print(f"Предмет '{item.name}' был выброшен.")
                    else:
                        print("Там ничего нет.")
                else:
                    print("Неверный номер.")
            except ValueError:
                print("Введите число.")

        elif vubor_deistvi_usera == 4:
            if heroi_igr.oput >= heroi_igr.level * 100:
                heroi_igr.level += 1  
                print(f"Поздравляем! Ваш уровень теперь: {heroi_igr.level}")
                heroi_igr = powusitel_yrown(heroi_igr) 
                heroi_igr = load_heroi_from_json() 
                heroi_igr.oput = 0            
            else:
                print("Недостаточно опыта.")
            tekushee_oruzhie = heroi_igr.equipment.get("weapon_1")
            if tekushee_oruzhie:
                heroi_igr.unequip_item("weapon_1")  
                heroi_igr.equip_item(tekushee_oruzhie)  
                print(f"Оружие '{tekushee_oruzhie.name}' было переэкипировано после повышения уровня.")
            else:
                print("Оружие в слоте weapon_1 не найдено.")

        elif vubor_deistvi_usera == 5:
            print("выход:")
            return heroi_igr
        else:
            print("Неверный выбор. Попробуйте снова.")

        sleep(1)

def meny_igru():
    global heroi_igr
    while True:
        print("\n===== ГЛАВНОЕ МЕНЮ =====")
        print("1. Начать новую игру")
        print("2. Загрузить игру")
        print("3. Выйти")
        choice = input("Выберите действие (1-3): ")

        if choice == '1':
            heroi_igr= Character_Creation_Menu()
            heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
            return heroi_igr 
        elif choice == '2':
            print("персонаж загружен")
            if heroi_igr:
                heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
                return heroi_igr 
            
        elif choice == '3':
            print("До встречи!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


def day1_igru_test():
    global heroi_igr
    print("Ммм... Голова раскалывается...", "Гоблин")
    sleep(2)
    print("Эй! Смотрю, очнулся, тварь.", "Надзиратель")
    sleep(2)

    print("\n1 - Где я?.. Почему так шумно? Это... арена?", "Гоблин")
    print("2 - Где я?.. Почему так шумно? Я умер...?", "Гоблин") 
    print("3 - Где я?.. Почему так шумно? Я дома?", "Гоблин")
    vubor_mesto = input("Выберите вариант (1-3): ")

    if vubor_mesto == "1":
        print("Угадал, утырок. Ты теперь — собственность Колизея. Поздравляю, зелёный!", "Надзиратель")
    elif vubor_mesto == "2":
        print("Тогда почему ты ещё слышишь, тупица?! Ты теперь — собственность Колизея. Поздравляю, зелёный!", "Надзиратель")
    elif vubor_mesto == "3":
        print("Хахаха! Ты теперь — собственность Колизея. Поздравляю, зелёный!", "Надзиратель")
    else:
        print("Что ты мямлишь? Неважно. Всё равно ты теперь наш.", "Надзиратель")

    sleep(2)
    print("Что? Как я здесь оказался?!", "Гоблин")
    sleep(2)
    print("Поймали тебя возле каравана. Рассказал всё — где деревня, кто там живёт.", "Надзиратель")
    sleep(2)
    print("Не волнуйся... солдаты скоро выйдут по твоему следу.", "Надзиратель")
    sleep(2)

    print("\n1 - ...Нет... Нет...", "Гоблин")
    print("2 - Я тебе не верю! Ты лжёшь!", "Гоблин")
    print("3 - ...", "Гоблин")
    vubor_agresia = input("Выберите реакцию (1-3): ")

    if vubor_agresia == "1":
        print("Теперь молись, чтобы не сдох на первом же бою.", "Надзиратель")
    elif vubor_agresia == "2":
        print("Не веришь? Ха! Скоро увидишь их трупы на арене...", "Надзиратель")
    elif vubor_agresia == "3":
        print("Молчи, зелёная мразь. Арена сама научит тебя говорить.", "Надзиратель")
    else:
        print("Молчи, зелёная мразь. Арена сама научит тебя говорить.", "Надзиратель")

    sleep(2)
    print("\nНадзиратель открывает клетку, надевает на тебя мешок и ведёт в неизвестном направлении.")
    print("...")
    sleep(3)
    print("С тебя снимают мешок. Перед тобой — помещение со стеллажами старого и дряхлого оружия.")
    sleep(2)
    print("Выбирай оружие, тварь!", "Надзиратель")
    sleep(2)
    print("\n1 - Ржавое копьё")
    print("2 - Старый солдатский кинжал")
    print("3 - Обломок длинного меча")
    vubor_orugua = input("Твой выбор (1-3): ")

    if vubor_orugua == "1":
        heroi_igr.add_item(kopio)
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Хочешь держать всех на расстоянии? Тебе это не поможет выжить!", "Надзиратель")
    elif vubor_orugua == "2":
        heroi_igr.add_item(sword_mini)
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Вором заделался? Или просто любишь лёгкую смерть?", "Надзиратель")
    elif vubor_orugua == "3":
        heroi_igr.add_item(lom_sword)
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Рыцаря из себя корчишь? Хахахаха!", "Надзиратель")
    else:
        print("Не можешь даже выбрать оружие? Жалкое зрелище. Будешь дратца голыми руками!", "Надзиратель")

    sleep(2)
    print("\nВы выходите из комнаты, проходя по запутанным коридорам Колизея.")
    sleep(1)
    print("...")
    sleep(2)
    print("Перед вами — решётчатые ворота, за ними слышен рёв толпы.")
    sleep(2)
    print("Смотри — твой противник. Старый, но злой.", "Надзиратель")
    sleep(2)
    print("Если умрёшь — никто и не запомнит тебя, ничтожество.", "Надзиратель")
    sleep(2)
    print("...")
    sleep(1)
    print("Я выживу. Я должен выбраться отсюда...", "Гоблин")
    sleep(2)
    print("Вы заходите на арену и видите перед собой...")
    if heroi_igr.perception >= 2:
        print("Перед вами — старый гоблин. Он едва держится на ногах, но в его руках — тупой, изношенный клинок. "
            "В глазах пылает гнев. Он такойже как и я")
    else:
        print("На другом конце арены вы замечаете старого гоблина, но не находите в нём ничего особенного.")

    scukl_fight([heroi_igr], [goblin2])

    sleep(3)
    print("Мерзопакостная тварь! Я поставил на твоё поражение один золотой... и проиграл!", "Надзиратель")
    sleep(1)
    print("Надзиратель со злостью замахивается и бьёт вас по голове кулаком.")
    print("...")

    heroi_igr.oput += 100 
    heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    print("...")
    sleep(3)
    print("Вы приходите в себя. Кажется, вы лежите в казарме. Рядом на табуретке сидит хмурый, пожилой хобгоблин.")
    sleep(2)
    print('"Очнулся, значит? Хватит притворяться спящим — это теперь твой дом."')
    sleep(2)
    print('"Номер 87. Запомни это."')

    vubor_nomer = int(input("1 - Что?  2 - Где я?  3 - ...\n>> "))

    if vubor_nomer == 1:
        print('"Это твой номер на арене. Когда объявляют бойцов, называют именной номер. Так что запоминай, 87-й."')
    elif vubor_nomer == 2:
        print('"Ты в жилом блоке. Тут держат нас, гладиаторов. Каждый день — выживание."')
    elif vubor_nomer == 3:
        print('"Чего молчишь? Может, чего после удара говорить разучился?"')
    else:
        print('"Ты в порядке? После такого удара можно и копыта откинуть."')

    sleep(3)
    print("Ну, продолжим вводный инструктаж.")
    sleep(1)
    print("У нас тут четыре секции: жилой блок, торговая зона, тренировочный зал и столовая.")
    sleep(2)
    print("Думаю, по названиям понятно. Если, конечно, у тебя мозги совсем не вытекли после удара.")
    sleep(2)
    print("Следующий бой через пару дней. Привыкай, это теперь твоя койка.")
    sleep(1)
    print("...")
    sleep(2)
    print('Пожилой хобгоблин встаёт и уходит, бросив через плечо: "Увидимся в столовой, нам есть что обсудить."')
    heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)


def set_default_price(item):
    if isinstance(item, Weapon):
        item.value = item.demage + ((item.atribut1 + item.atribut2 + item.atribut3 + item.atribut4) * 10)
    elif isinstance(item, Armor):
        item.value = item.armor_value * 4

def print_item_info(idx, item):
    set_default_price(item)
    if isinstance(item, Weapon):
        mesto = "1-рук" if item.slots_required == 1 else "2-рук"
        print(f"{idx}. {item.name}")
        print(f"   Тип: {item.item_type} | Урон: {item.demage} | {mesto} | Цена: {item.value}")
        print(f"   Типы урона: {item.skill1}, {item.skill2}, {item.skill3}")
        print(f"   Атрибуты: Сила {item.atribut1}, Ловкость {item.atribut2}, Восприятие {item.atribut3}, Интеллект {item.atribut4}")
        print(f"   Редкость: {item.rarity}")
        print("-" * 50)
    elif isinstance(item, Armor):
        print(f"{idx}. {item.name}")
        print(f"   Тип: {item.item_type} | Слот: {item.slot} | Защита: {item.armor_value} | Цена: {item.value}")
        print(f"   Редкость: {item.rarity}")
        print("-" * 50) 


def asortiment_blek_market(zolotisshko_dorgo):
    while True:
        print(f"\nВаши монеты: {zolotisshko_dorgo}")
        pridmet_armor = [
            koganaa, koganaa_shelm, koganaa_bot, koganaa_pol_latnaa,
            kolchuga_latnaa, kolchuga_latnaa_shelm,
            lamelar_dospeh,
            rucar_dospex, rucar_dospex_shelm, rucar_dospex_bot,
            latnui_dospex, latnui_dospex_shelm, latnui_dospex_bot
        ]
        pridmet_sword = [
            word_faire, stal_sword, pilum, boi_cep, skimitar,
            lucu_molot, klin_kopio, cvaishander , shild2 , shild3 , shild4
        ]
        pridmet_item = []  # Пока пусто

        print("\nВыберите раздел товаров:")
        print("1 - Оружие")
        print("2 - Броня")
        print("3 - Меню персонажа / Выход")
        print("4 - Выход")
        razdel_tovarov = input("> ").strip()

        if razdel_tovarov == "1":
            spisok = pridmet_sword
        elif razdel_tovarov == "2":
            spisok = pridmet_armor
        elif razdel_tovarov == "3":
            meny_persong(heroi_igr, mob_hp_partss1)
        elif razdel_tovarov == "4":
            break
        else:
            print("Неверный ввод.")
            continue

        if not spisok:
            print("Пока товаров нет.")
            continue

        print("\nАссортимент:")
        for idx, item in enumerate(spisok, 1):
            print_item_info(idx, item)

        try:
            choice = int(input("Введите номер товара для покупки (0 - назад):\n> "))
            if choice == 0:
                continue
            elif 1 <= choice <= len(spisok):
                item = spisok[choice - 1]
                set_default_price(item)
                if zolotisshko_dorgo >= item.value:
                    heroi_igr.add_item(item)
                    zolotisshko_dorgo -= item.value
                    print(f"Вы купили {item.name} за {item.value} монет.")
                else:
                    print("Недостаточно монет.")
            else:
                print("Неверный номер.")
        except ValueError:
            print("Ошибка: введите число.")
        

zolotisshko = 0
foliant = False
karta = False

def maagia_izushenie():
    while True:
        while True:
            print("Выберите раздел магии:")
            print("1 — Элементальная (от 5 интеллекта)")
            print("2 — Псионика (от 7 интеллекта)")
            print("3 — Некромантия (от 6 интеллекта)")
            print("4 — Божественная магия (от 9 интеллекта)")
            print("5 — Аркана (от 20 интеллекта)")
            print("6 — Выход")

            razdel = int(input("Введите номер раздела: "))
            intel = heroi_igr.Intelligence

            if razdel == 1:
                if intel < 5:
                    print("Недостаточно интеллекта для изучения Элементальной магии.")
                    break
                print("Вы выбрали Элементальную магию.")
                print("Круги:")
                print("1 круг — 5 интеллекта")
                print("2 круг — 10 интеллекта")
                print("3 круг — 15 интеллекта")
                krug = int(input("Введите круг: "))

                if krug == 1 and intel >= 5:
                    print("Заклинания: Огненная стрела, Ледяной шип, Кислотная стрела")
                    izushit = input("Изучть (да\нет)")
                    if izushit == "да":
                        magia_heroi.append(ogu_strla)
                        magia_heroi.append(led_shup)
                        magia_heroi.append(kislotnaa)
                elif krug == 2 and intel >= 10:
                    print("Заклинания: Молния")
                    izushit = input("Изучть (да\нет)")
                    if izushit == "да":
                        magia_heroi.append(molnia)
                elif krug == 3 and intel >= 15:
                    print("Записи утеряны...")
                else:
                    print("Недостаточно интеллекта для выбранного круга.")
                    break
            elif razdel == 2:
                if intel < 7:
                    print("Недостаточно интеллекта для изучения Псионики.")
                    break
                print("Вы выбрали Псионику.")
                print("1 круг — 7 интеллекта")
                krug = int(input("Введите круг: "))
                if krug == 1 and intel >= 7:
                    print("Заклинания: Псионический взрыв, Сбивание мысли ")
                    izushit = input("Изучть (да\нет)")
                    if izushit == "да":
                        magia_heroi.append(psion_vzruv)
                        magia_heroi.append(sbiv_musli)
                else:
                    print("Недостаточно интеллекта для выбранного круга.")
                    break
            elif razdel == 3:
                if intel < 6:
                    print("Недостаточно интеллекта для изучения Некромантии.")
                    break
                print("Некромантия повреждена. Записи утеряны...")

            elif razdel == 4:
                if intel < 9:
                    print("Недостаточно интеллекта для изучения Божественной магии.")
                    break
                print("Вы выбрали Божественную магию.")
                print("1 круг — 9 интеллекта")
                print("2 круг — 14 интеллекта")
                krug = int(input("Введите круг: "))
                if krug == 1 and intel >= 9:
                    print("Заклинания: Божественный щит, Световой луч")
                    izushit = input("Изучть (да\нет)")
                    if izushit == "да":
                        magia_heroi.append(bogest_shit)
                        magia_heroi.append(svet_luch)
                elif krug == 2 and intel >= 14:
                    print("Записи утеряны...")
                else:
                    print("Недостаточно интеллекта для выбранного круга.")
                    break
            elif razdel == 5:
                if intel < 20:
                    print("Недостаточно интеллекта для изучения Арканы.")
                    break
                print("Вы выбрали Аркану.")
                print("1 круг — 20 интеллекта")
                krug = int(input("Введите круг: "))
                if krug == 1 and intel >= 20:
                    print("Заклинания: Слово Силы: Смерть ")
                    izushit = input("Изучть (да\нет)")
                    if izushit == "да":
                        magia_heroi.append(cmert)
                else:
                    print("Недостаточно интеллекта для выбранного круга.")
                    break
            elif razdel == 6:
                print("Выход из меню изучения магии.")
                return

            else:
                print("Неверный выбор раздела.")



if heroi_igr.Background == 6:
    magia_heroi.append(kislotnaa)
    magia_heroi.append(led_shup)

def day2_igru_test():
    global vabor_otveta  , zolotisshko , heroi_igr
    vabor_otveta = 2
    print("Вы просыпаетесь и направляетесь к двери каюты. За ней начинается новый день.")
    sleep(2)
    print("...")
    sleep(2)
    vsbor_kyda_idti = int(input("Куда пойти?\n1 - В столовую (встретиться с хобгоблином)\n2 - В тренировочный зал\n> "))

    if vsbor_kyda_idti == 1:
        print("Вы идёте по коридору в сторону столовой.")
        sleep(1)
        print("...")
        sleep(1)
        print("Внезапно из-за угла выбегает гоблин!")
        sleep(1)
        print("...")
        sleep(2)

        brosok_kuba_variativno = brosok_kuba(10 , "agility" , heroi_igr)
        if brosok_kuba_variativno :
            print("Вы успеваете отпрыгнуть в сторону.")
            heroi_igr.oput += 10
            sleep(2)
            print("Гоблин: «Смотри куда прёшь, дылда!» — быстро скрывается за поворотом.")
            sleep(3)
        else:
            print("Гоблин врезается в вас и падает.")
            sleep(2)
            print(f"гоблин: «Ах ты, мерзкий {heroi_igr.Name}! Я тебе кишки выпущу!»")
            sleep(2)
            print("Он замахивается заточкой, но вы успеваете увернуться.")
            sleep(3)
            print("Гоблин: «Ну, щенок... мы ещё встретимся!» — скрывается в коридоре.")

        print("...")
        sleep(2)
        print("Вы продолжаете путь и входите в столовую. Хобгоблин сидит за дальним столом.")
        sleep(3)
        print("Хобгоблин: «Эй, 87-й! Иди сюда!»")
        sleep(3)
        print("Вы подходите и садитесь за стол напротив него.")
        print("...")
        sleep(2)

        vubor_diolog_xobgoblin = int(input("1 - Зачем ты меня позвал?\n2 - Говори.\n3 - У вас тут все такие агрессивные?\n> "))
        if vubor_diolog_xobgoblin in [1, 2, 3]:
            print("Хобгоблин: «Хочу, чтоб ты выжил. А значит, тебе нужно кое-что знать.»")
            sleep(2)

            vubor_vugodu_xobgoblin = int(input("1 - А в чём твоя выгода?\n2 - …\n> "))
            if vubor_vugodu_xobgoblin == 1:
                print("Хобгоблин: «Ты мне понравился. Да и живые новички полезнее мёртвых.»")
                heroi_igr.oput += 10
            else:
                print("Хобгоблин: «Главное — не зли охрану, не трогай чужое и не мешай бандам.»")
            sleep(2)

            print("Хобгоблин: «Предвижу твой вопрос — тут есть 4 основные группировки...»")
            print("...")
            sleep(2)
            print(" - Бешеные Клыки: орки, живут ради драки. Жестокие, но честные.")
            sleep(2)
            print(" - Тени Арены: воры, убийцы, лазутчики. Работают из тени.")
            sleep(2)
            print(" - Кровавое Солнце: бывшие солдаты. Дисциплина, порядок.")
            sleep(2)
            print(" - Глас Арены: маги и интеллектуалы. Манипуляторы, стратеги.")
            sleep(3)

            vubor_fraki_xobgoblin = int(input("1 - А ты к кому примыкаешь?\n2 - …\n> "))
            if vubor_fraki_xobgoblin == 1:
                print("Хобгоблин: «Я держусь в стороне. Нейтралитет — лучшая броня.»")
                heroi_igr.oput += 10
            else:
                print("Хобгоблин: «Ты и сам поймёшь, кто есть кто. Но держи ухо востро.»")
            sleep(2)

            print("Хобгоблин: «Теперь о тренировочном зале...»")
            print("...")
            sleep(2)
            print("«Им заведует старый орк по прозвищу Бармотун. Он строгий, но знает своё дело.»")
            sleep(2)
            print("«У него можно попроситься в ученики, но берёт он далеко не всех.»")
            sleep(3)
            print("«Перед первым боем ты получишь снаряжение именно там.»")
            sleep(3)

            vubor_boi_xobgoblin = int(input("1 - Подожди, а оружие после боёв не отбирают?\n2 - (промолчать)\n> "))
            if vubor_boi_xobgoblin == 1:
                print("Хобгоблин ухмыляется: «Ага, конечно… Только вот никому до этого дела нет. Главное, чтоб кровь текла — им это нравится.»")
                sleep(2)
                vubor_boia_xobgoblin = int(input("1 - А если кого-нибудь прирезать не на арене?\n2 - (промолчать)\n> "))
                if vubor_boia_xobgoblin == 1:
                    print("Хобгоблин понижает голос: «Если спалишься — будет худо. Но если никто не заметит… труп просто исчезнет. Понял?»")
                    sleep(2)
                    print("Он бросает на тебя подозрительный взгляд и хмыкает: «Ты чего, уже попробовал? Ну ладно, не говори.»")
                else:
                    print("Ты поднимаешь руку, прерывая его.")
                    print("Герой: «Ладно, забудь. Лучше скажи… отсюда вообще можно выбраться?»")
            else:
                print("Ты смотришь на хобгоблина и решаешь не задавать лишних вопросов.")
                print("Герой: «Ладно, слушай… А как отсюда выбраться?»")

            sleep(2)
            print("Хобгоблин встаёт и бросает через плечо: «Не грей душу мечтами. После боя поговорим.»")
            sleep(3)
            print("Он уходит, оставив вас в раздумьях.")

            print("Вы возвращаетесь в казарму. По пути вы замичяете труп гоблина на полу ")
            print("Вы осматриваете тело и находите странный артефакт, блестящий даже в тусклом свете.")
            sleep(2)
            print("Вы кладёте его в сумку. Какая-то часть вас чувствует вину... но другая — силу.")
            sleep(2)
            print("...")
            sleep(2)
            print("Внутри уже лежат трое: гоблин, ящер, хобгоблин и молодой орк.")
            sleep(3)

            vubor_vxod_v_komnota = int(input("1 - Тихо лечь спать.\n2 - Громко поприветствовать всех.\n> "))
            if vubor_vxod_v_komnota == 1:
                print("Вы молча ложитесь на свободную кровать. Завтрашний день обещает быть нелёгким.")
                heroi_igr.oput += 100
                heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
                return
            else:
                print("Вы громко бросаете: «Всем привет!»")
                sleep(2)
                print("Соседи вздрагивают и смотрят на вас с недоумением.")
                sleep(1)
                print("...")
                sleep(2)
                print("Кто-то что-то бурчит, кто-то отворачивается.")
                print("Вы ложитесь в постель, решив, что завтра начнёте со свежей головы.")
                heroi_igr.oput += 100
                heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
                return 
    else:
        print("Вы направляетесь в сторону тренировочного зала.")
        sleep(1)
        print("...")
        sleep(2)
        print("Из-за одной из дверей слышны глухие удары, крики и приглушённые стоны.")
        sleep(2)

        vubor_zaiti = int(input("1 - Заглянуть внутрь\n2 - Подождать\n> "))
        if vubor_zaiti == 1:
            print("\nВы осторожно приоткрываете дверь.")
            sleep(3)
            print("Внутри хобгоблины с явным удовольствием избивает худощавого собрата.")
            sleep(2)
            print("На полу уже кровь. Гоблин пытается прикрыться, но удары продолжаются.")
            sleep(1.5)
            print("...")  
            sleep(1)     
            print("Вы не можете это так оставить.")
            sleep(1)
            scukl_fight([heroi_igr], [goblin3 , goblin5])
            heroi_igr.oput += 100 
            heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

            print("\nПобитый гоблин с трудом поднимается, опираясь о стену.")
            sleep(2)
            print("Гоблин (хрипло): «Ты... ты спас меня. Если бы не ты — мне конец...»")
            sleep(2)
            print("Он копается в карманах, достаёт странный блестящий амулет.")
            print("Гоблин: «Возьми это. Я слышал, это часть какого-то артефакта... Спасибо.»")
            sleep(2)
            print("Он прихрамывая выходит из зала, оставив вас с мыслями и находкой.")
            sleep(1)
            print("...")

        else:
            print("\nВы решаете не вмешиваться, но остаётесь неподалёку, прислушиваясь.")
            sleep(2)
            print("Грохот внутри продолжается ещё несколько минут... потом наступает тишина.")
            sleep(2)
            print("Через некоторое время дверь скрипит, и наружу выходит хобгоблин.")
            print("Он даже не замечает вас и уходит, насвистывая себе под нос.")
            sleep(2)
            print("Вы заходите в зал.")
            sleep(1.5)
            print("На полу лежит окровавленный гоблин — он уже не дышит.")
            sleep(3)
            print("Вы осматриваете тело и находите странный артефакт, блестящий даже в тусклом свете.")
            sleep(2)
            print("Вы кладёте его в сумку. Какая-то часть вас чувствует вину... но другая — силу.")

        sleep(2)
        print("Вы входите в тренировочный зал.")
        sleep(2)
        print("В центре стоит массивный орк с седыми клыками и прищуром ветерана.")
        sleep(1)
        print("...")
        sleep(3)
        print("Орк: «Ты, должно быть, новенький. Не умер в первый день — уже достижение.»")
        sleep(2)

        vabor_otveta = int(input("1 - Я хочу учиться у вас.\n2 - Просто осматриваюсь.\n> "))
        if vabor_otveta == 1:
            print("Бармотун косо смотрит на тебя: «Учиться? Ты вообще с мечом обращаться умеешь, салага?»")
            sleep(3)
            print("Бармотун усмехается: «Ладно. Побьёшь моего ученика на тренировке — тогда поговорим. Может, и возьмусь за тебя.»")
            sleep(2)
            vubor_trenirovka = int(input("1 - Принять вызов.\n2 - Пока не готов.\n> "))
            if vubor_trenirovka == 1:
                print("Вы идёте за Бармотуном к углу зала, где натянута простая арена из верёвок и старых мешков.")
                sleep(2)
                print("Навстречу выходит гоблин. На первый взгляд — ничем не примечательный, но взгляд у него цепкий.")
                
                prismotrec = int(input("1 - Присмотреться к противнику\n2 - Не тратить время\n> "))

                if prismotrec == 1:
                    if heroi_igr.perception >= 2:
                        print("Ты замечаешь: гоблин прихрамывает, а левый глаз у него будто мутный. В руке — массивный молот, а из доспехов — одна изношенная наплечная пластина.")
                        heroi_igr.oput += 10
                    else:
                        print("Ты пытаешься что-то уловить, но он двигается уверенно и не даёт раскрыть слабые места.")
                else:
                    print("Ты решаешь не терять времени на наблюдение.")
                    sleep(1)

                scukl_fight([heroi_igr], [goblin6])
                heroi_igr.oput += 100
                heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
                print("Бармотун кивает с одобрением: «Хм. Ты меня удивил. Завтра в это же время — начнём по-настоящему.»")
            else:
                print("Бармотун усмехается: «Не готов? Тогда и не мешай. Я с теми, кто вечно сомневается, дел не имею.»")

        else:
            print("Бармотун пожимает плечами: «Ладно, смотри пока. Может, уму-разуму наберёшься.»")

        sleep(2)
        print("\nБармотун усаживается рядом, бросая взгляд по сторонам.")
        sleep(1.5)
        print("Бармотун: «Слушай внимательно, повторять не буду.»")
        sleep(2)

        print(" - Тут четыре главные шайки. С каждым лучше быть осторожным.»")
        sleep(1.5)
        print("   * Бешеные Клыки — орки, головорезы. Им не важно, кто перед ними — лишь бы было с кем драться.")
        sleep(2)
        print("   * Тени Арены — воры, шептуны, ядовитые крысы. Работают из-под тишка. Спину прикрывай.")
        sleep(2)
        print("   * Кровавое Солнце — бывшие вояки. Дисциплина, приказы, честь… Ну, если ты в это ещё веришь.")
        sleep(2)
        print("   * Глас Арены — колдуны, мозголомы. Говорят тихо, делают громко. Со временем все их боятся.")
        sleep(2)

        print(" - Охрану лучше не трогай. Быстро унесут, и никто не спросит, где ты делся.")
        sleep(2.5)
        print(" - После боя оружие остаётся при тебе. Это не школа — тут слабых никто не бережёт.")
        sleep(2.5)
        print(" - Снарягу и новости выдают тут же, в зале. Так что уши держи открытыми.")
        sleep(3)

        vubor_ponat = int(input("\n1 - Понял.\n2 - Не совсем...\n3 - А есть вообще способ выбраться отсюда?\n> "))
        if vubor_ponat == 1:
            print("Бармотун кивает: «Ладно. Значит, башка варит. Завтра увидимся.»")
            heroi_igr.oput += 10
        elif vubor_ponat == 2:
            print("Бармотун усмехается: «Ничего. Тут быстро учатся — или быстро умирают.»")
        elif vubor_ponat == 3:
            print("Бармотун криво усмехается: «Хочешь выбраться? Ну, сначала десяток боёв переживи, потом поговорим.»")
            sleep(2)
            print("Он качает головой: «Хотя... если честно, никто отсюда не уходил. По крайней мере — живым.»")

        sleep(3)
        print("\nК Бармотуну подходит один из охранников и что-то говорит ему тихо на ухо.")
        sleep(2)
        print("Бармотун встаёт, бросая взгляд на тебя через плечо: «Всё, новенький. На сегодня хватит. Иди спать — завтра будет весело.»")

        sleep(3)
        print("Ты возвращаешься в казарму. Ночь опускается на арену. Где-то вдали слышны крики и звон металла…")
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

def blek_market():
        global zolotisshko , heroi_igr , karta
        zolotisshko = 0 
        print("\nВы идёте с ним. Узкий коридор петляет, воздух становится спертым.")
        print("Проходите через ржавую решётку, затем — по покосившемуся тоннелю, где по стенам течёт влага.")
        sleep(2)
        print("Пахнет плесенью, потом гарью... и наконец — тухлым мясом.")
        sleep(2)
        print("Вы оказываетесь в мрачных катакомбах под ареной.")
        sleep(2)
        print("Под стенами, в тени, ютятся десятки фигур: грязные, измождённые, с остекленевшими глазами.")
        sleep(2)
        print("Вы идёте дальше — и всё хуже: запах, крики, стоны, запах дешёвого пойла и плесени.")
        sleep(3)

        print("\nТолпа сгущается. Вы почти продираетесь между людьми.")
        print("Кто-то торгует ржавыми клинками, кто-то — жареными тараканами, а кто-то — информацией.")
        sleep(2)
        print("Хобгоблин: «Добро пожаловать. Это — чёрный рынок. Здесь можно найти всё. Или потерять всё.»")
        sleep(2)
        ubor_igrok = int(input("\n1 - «Отсюда можно выбраться?»\n2 - «Как это всё ещё существует? Почему стража не вмешивается?»\n3 - Молча киваете.\n> "))

        if ubor_igrok == 1:
            print("Хобгоблин качает головой: «Нет. Все под колпаком. Хоть у нас тут и 'вольный рынок', но наружу никто не выходит.»")
            sleep(2)
            print("«Здесь живут по своим законам, но следят — внимательно. Стрыжи. Даже крысы шепчутся об их страхе...»")
        elif ubor_igrok == 2:
            print("Хобгоблин хмыкает: «Контроль тут — жёстче, чем в казармах. Но сверху удобно делать вид, что нас тут нет.»")
            sleep(2)
            print("«Им выгодно: здесь сливаются деньги, грязь и всё, что не должно всплыть на поверхности.»")
        else:
            print("Вы молча идёте рядом. Глаза разбегаются, но вы чувствуете: за вами тоже следят.")

        sleep(2)
        print("\nХобгоблин: «Пошли в бар. Там можно отдохнуть. И... может, бармен что-то знает про выход отсюда. Но на многое не надейся.»")
        sleep(2)
        print("Вы заходите в бар, спрятанный за ржавой железной дверью. Внутри — полумрак, гарь, лампы коптят.")
        sleep(2)
        print("Бармен — одноглазый гоблин с сигарой в зубах — что-то бормочет, протирая кружку.")
        print("Хобгоблин заказывает два пива и кивает вам: «За выживших.»")
        sleep(2)
        print("Вы чокаетесь, пьёте. Пиво тёплое, горькое, но освежает.")

        vibor_v_bare = int(input("\n1 - Подойти к бармену\n2 - Остаться пить с хобгоблином\n> "))

        if vibor_v_bare == 1:
            print("\nВы отставляете кружку и идёте к стойке. Бармен смотрит на вас одним мутным глазом.")
            sleep(2)
            print("Вы спрашиваете его шёпотом: «Мне сказали, ты знаешь, как выбраться отсюда...»")
            sleep(2)
            print("Бармен усмехается, кивая на хобгоблина: «Ты с этим старым пьяницей пришёл? Передай ему привет от Билли.»")
            sleep(2)
            print("Он опирается на стойку, понижая голос: «Есть один. Он знает путь. Но это не прогулка.»")
            sleep(2)
            print("«Имя его — Гарр Великий. Часто ошивается тут. Только учти: он не герой. Он обычно в черном плаше и у него пристольный взгляд. И ты ему ничем не обязан.»")
        else:
            print("\nВы решаете не подниматься. Хобгоблин продолжает болтать:")
            print("«Знаешь, я когда-то тоже был наверху. Потом — проиграл. Потом продали. А теперь вот... рассказываю истории.»")
            sleep(2)
            print("Он смеётся, но глаза у него — мрачные.")
            sleep(2)
            print("Вы сидите так ещё минут двадцать. Тепло от выпивки и тени от усталости. Но ничего нового он не говорит.")

        sleep(2)
        print("\nНаконец, хобгоблин встаёт и зевает.")
        print("Хобгоблин: «Ладно, стар я стал. Пойду спать. А ты сходи к доске с заданиями — может, что заработаешь.»")
        print("Он исчезает в толпе, оставляя вас у входа в бар.")
        sleep(2) 

        ##################################################################################################################
    
        print("Вы подходите к доске. У неё стоит человек в потёртом плаще. Лицо скрыто капюшоном, но от взгляда мороз по коже.")

        znakom_garr = input("Вы узнаёте этого человека? (да/нет) > ").strip().lower() == "да"

        if znakom_garr:
            print("\nВы: «Ты — Гарр Великий? Бармен сказал, ты можешь помочь выбраться.»")
            sleep(2)
            print("Гарр: «Раз сказали — значит, правда. У меня есть путь, но он не бесплатный.»")
        else:
            print("\nГарр (спокойно): «Ты не похож на местного. Все здесь мечтают о свободе. Ты — не исключение.»")
            sleep(2)
            print("Гарр: «Я могу показать дорогу. Но сначала — услуга. Не всем выдают билет из этого ада.»")

        vibor_zadania = int(input("\n1 - Согласиться на задание Гарра\n2 - Отказаться и выбрать обычное задание с доски\n> "))

        if vibor_zadania == 1:
            print("\nГарр: «Отлично. Цель — бывший легионер по имени Клавий. Прячется на заброшенном складе.»")
            sleep(2)
            print("Гарр: «Он перешёл на сторону рабов. Мешает важным людям. За его голову хорошо платят.»")
            sleep(2)
            print("Он кивает вам и уходит в сторону тоннелей. Вы следуете за ним.")
            sleep(2)

            print("\nВы оказываетесь в тёмном районе катакомб. Молчание давит.")
            print("Гарр указывает на старую железную дверь: «Он там. Я за тобой. Не упусти его.»")
            sleep(2)
            print("Вы входите... и слышите, как дверь сзади захлопывается. Гарра нигде нет.")
            sleep(2)

            garr_zaxlop = int(input("\n1 - «Ты здесь?!»\n2 - «Сволочь! Выпусти меня! Мы договаривались о другом!»\n3 - Молчать\n> "))

            if garr_zaxlop == 1:
                print("Тишина. Ни звука.")
            elif garr_zaxlop == 2:
                print("Вы слышите еле различимый смех за дверью.")
            else:
                print("Вы сжимаете кулаки. Похоже, вы попались.")

            print("\nВы решаете идти глубже, искать Клавия...")
            sleep(2)

            brosok_kuba_variativno = brosok_kuba(20 , "strength" , heroi_igr)
            if brosok_kuba_variativno :
                print("Позади внезапно налетает тяжёлая фигура — но вы ловко уворачиваетесь.")
                sleep(2)
                print("Голос из темноты: «Стой! Я не враг!»")
                print("Вы: «А кто ты мне, если на мою голову назначена награда?!»")
                sleep(2)
                pravda_garr = int(input("\n1 - Сказать правду\n2 - Соврать\n> "))
                if pravda_garr == 1:
                    print("Вы: «Гарр сказал, что ты мешаешь. Я должен был убить тебя, иначе он меня не выпустит.»")
                    print("Клавий: «Тварь... всё в его духе. Но ты хоть честен. Значит, я помогу тебе выбраться.»")
                    sleep(2)
                else:
                    print("Вы: «Он запер меня тут... сказал, ты угроза. Но я не знал, что ты просто прячешься.»")
                    print("Клавий: «Лжец. Но ты выглядишь не как убийца. Я дам тебе шанс. Поможешь — и я помогу тебе.»")
                    sleep(2)
            else:
                print("Вы не успеваете увернуться — тяжесть сбивает вас с ног.")
                print("Голос: «Не убивай... я не твой враг. Ты с Гарром, верно?»")
                sleep(2)
                print("Вы киваете. Клавий вытирает кровь с губы.")
                print("Клавий: «Он и тебя использует. Хорошо. Вместе — разберёмся с ним.»")
                sleep(2)


            if brosok_kuba_variativno :
                print("\nПозже вы вдвоём подходите к двери. Вы кричите Гарру, что Клавий мёртв.")
                sleep(2)
                garra_vuxodit = int(input("1 - «Выходи, я убил Клавия!»\n2 - «Гарр, тварь, выходи! Он мёртв!»\n> "))
                print("Дверь открывается — Гарр выглядывает, хочет закрыться снова...")
                sleep(2)
                print("Клавий ловко хватает его за руку, дёргает внутрь и швыряет об стену. Начинается бой!")

                scukl_fight([heroi_igr , klavii], [garra])
                heroi_igr.oput += 300
                heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

                if heroi_igr.agility >= 5:
                    print("\nКлавий: «Вот и всё. Лучшая псина здешнего черного рынка — повержена.»")
                    print("Он забирает у Гарра кобуру и какую-то книгу.")
                    sleep(2)
                    print("Клавий: «Это моё. Ты — можешь взять остальное. И вот — держи карту. Она может помочь выбраться.»")
                    sleep(2)
                    print("Вы копаетесь в мешке:  острый короткий мечь , кожанный плашь с стальными вставками , и карта с запутанными ходами.")
                    heroi_igr.add_item(sword_gara)
                    heroi_igr.add_item(koganaa_gara)
                    heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
                    sleep(2)
                    print("Вы решаете отдать её кому-то, кто умеет читать такие чертежи.")
                    karta = True
                    sleep(2)
                else:
                    print("\nКлавий смотрит на вас подозрительно: «А ну не лезь! Всё моё!»")
                    sleep(2)
                    print("Он хватает из мешка карту и бросает её вам: «Забирай, если хочешь. Но остальное — не твоё.»")
                    karta = True
                    sleep(2)
                    print("Клавий исчезает в тенях.")
                    sleep(2)

                print("\nВы выходите со склада. Тело Гарра осталось лежать на грязном полу. Вы устали и идёте спать.")
                sleep(2)
            else:
                print("Вы пытаетесь обмануть Гарра. Кричите, что Клавий мёртв.")
                sleep(2)
                scukl_fight([heroi_igr], [garra])
                heroi_igr.add_item(sword_gara)
                heroi_igr.add_item(koganaa_gara)
                heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
                print("Дверь приоткрывается, и в следующий миг вы чувствуете резкую боль.")
                sleep(2)
                print("Последнее, что вы слышите — шепот Гарра: «Я не делаю исключений.»")
                sleep(2)
                print("Вы теряете сознание и просыпаетесь в грязной комнате, с головной болью и ощущением предательства.")
                sleep(2)
                print("возврашение в казарму")

        else:
            print("\nВы выбираете простое задание: переноска мешков с провизией.")
            sleep(2)
            print("Придя на место, вы видите таверну и массивного толстяка.")
            sleep(2)
            print("Толстяк (ворчливо): «А, по заданию? Вон те мешки — тащи в таверну!»")
            sleep(2)
            print("Вы начинаете переноску. Работа тяжёлая, но понятная.")
            sleep(2)
            print("Во время таскания вы находите кожаный кошель. Он приятно тяжёлый.")

            brosok_kuba_variativno = brosok_kuba(5 , "perception" , heroi_igr)
            if brosok_kuba_variativno :
                wallet_choice = int(input("1 - Забрать деньги\n2 - Оставить как есть\n> "))
                if wallet_choice == 1:
                    print("Вы решаете: выживание важнее. Деньги в кармане — сердце спокойней.")
                    zolotisshko += 112
                    print("кошель с золотом очень много весит")
                else:
                    print("Вы возвращаете кошель, где нашли. Лучше спать спокойно, чем оглядываться.")
            else:
                pass

            print("Закончив, вы получаете 4 монет.")
            zolotisshko += 4
            print("Толстяк: «Неплохо, гоблин. А теперь проваливай — у тебя рожа клиентов пугает!»")
            sleep(2)

            print("\nС монетами в кармане вы направляетесь в оружейную.")
            sleep(2)
            print("У входа — табличка: «Лавка Билли Бонса».")
            sleep(2)
            print("Огры-охранники переглядываются, как только вы подходите.")
            vuxod_lavka = int(input("\n1 - Показать деньги\n2 - Сказать: «Я не бедный!»\n3 - Молча стоять\n> "))
            if vuxod_lavka == 1:
                print("Вы достаёте кошель. Один из охранников кряхтит: «Ладно. Только быстро.»")
                sleep(2)
                print("Вы проходите в лавку. Полки ломятся от оружия. Но всё дорого...")
                asortiment_blek_market(zolotisshko)
                print("возврашение в казарму")
            else:
                print("Огры хмурятся. Один хватает вас за шкирку и выкидывает наружу.")
                sleep(2)
                print("«Проваливай, оборвыш!» — слышите вы вслед.")
                sleep(2)
                print("У вас нет выбора — возвращаетесь в казарму спать.")
def katakombu():
    global heroi_igr
    foliant == True
    print("Вы отказываетесь от предложения хобгоблина и следуете по наводке в канализацию...")
    sleep(2)
    print("Тоннели узкие, вонючие, полные влаги, гнили и крысиного помета.")
    sleep(2)
    print("Через некоторое время вы оказываетесь в гнилой, заброшенной комнате под ареной.")
    sleep(2)
    print("В углу шевелится гора мусора — из неё вдруг выскакивает стая крыс!")
    scukl_fight([heroi_igr], [krisa1 , krisa2 , krisa3 , krisa4 , krisa5])
    heroi_igr.oput += 200
    heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
    print("Вы запыхались, но живы. После схватки замечаете свечение из-под обломков.")
    print("Там, среди мусора, пульсирует светом древний фолиант — книга в металлическом переплёте.")
    f_choice = int(input("1 - Открыть фолиант\n2 - Не открывать \n> "))
    has_light = False

    if f_choice == 1:
        print("Вы аккуратно открываете фолиант. Сам по себе он перелистывает страницы и замирает на 234-й.")
        f_choice_tekst = int(input("1 - Прочитать\n2 - Не читать \n> "))
        if f_choice_tekst == 1:
            print("Слова пульсируют светом, будто зовут вас. Вы читаете вслух.")
            sleep(2)
            print("Становится холодно. Вы чувствуете, как часть вашей энергии уходит.")
            has_light = True
            print("Над страницами загорается светлячок — магический. Он кружит вокруг вас, освещая путь.")
            sleep(2)
        else:
            print("Вы закрываете книгу и кладёте её в сумку. Свет угасает.")
    else:
        print("Вы не трогаете фолиант. Но теперь вокруг царит почти кромешная тьма.")

    sleep(2)
    print("Через пару часов брожения в темноте вы попадаете в огромное, прогнившее помещение.")
    sleep(2)
    print("Пол — в гнили, стены — в грибке, воздух — тяжёлый от вони. Среди мусора валяются останки.")
    if has_light:
        print("Благодаря светлячку вы замечаете флакон с яркой оранжевой смесью.")

        brosok_kuba_variativno = brosok_kuba(15 , "Intelligence" , heroi_igr)
        if brosok_kuba_variativno :
            print("Вы узнаёте: это огнесмесь. Очень опасная штука.")
        print("Вы берёте флакон, держа его наготове.")

    sleep(2)
    print("В другом конце комнаты вы замечаете пьедестал. На нём — амулет, похожий на половину солнечного круга.")
    sleep(2)
    print("Вы делаете шаг вперёд — но вдруг слышите шорохи.")
    sleep(2)
    print("Из груды костей и тряпья поднимается гигантская гнилая крыса — с полусгнившей мордой и глазами, как у мертвеца!")

    if has_light:
        print("Не колеблясь, вы бросаете флакон в тварь. Вспышка! Пламя охватывает крысиную тушу!")
    scukl_fight([heroi_igr], [krisamytant])
    heroi_igr.oput += 300
    heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    print("Вы подходите к пьедесталу. Амулет всё ещё тёплый и чуть вибрирует, будто живой.")
    sleep(2)
    print("Вы осторожно снимаете его и прячете в сумку.")

    brosok_kuba_variativno = brosok_kuba(20 , "perception" , heroi_igr)
    if has_light and brosok_kuba_variativno :
        print("Светлячок вдруг резко улетает в сторону. Вы следуете за ним и замечаете рукоять, торчащую из трещины в стене.")
        print("Вы тянетесь — и вытаскиваете меч. Он тут же вспыхивает светом.")
        if heroi_igr.Intelligence >= 3:
            print("Вы узнаёте: это меч Серафима, воина света времён Первого Погребения.")
            heroi_igr.add_item(word_faire)
            heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

            sleep(2)
        print("Вы забираете меч и амулет.")
    else:
        print("Свет слишком тусклый, а вы слишком устали. Вы берёте только амулет.")

    sleep(2)
    print("Вы выбираетесь обратно. Спустя полчаса выбираетесь на поверхность.")
    sleep(2)
    print("У выхода — два знакомых гоблина. Вы слышите обрывки разговора...")

    brosok_kuba_variativno = brosok_kuba(10 , "perception" , heroi_igr)
    if brosok_kuba_variativno :
        print("— Он лапух, сделает всю работу, а мы просто заберём амулет.")
        sleep(2)
        print("— Если не отдаст — зарежем, как остальных.")

    print("Они поворачиваются к вам. Один из них ухмыляется:")
    sleep(2)
    print("— Отдай амулет. По-хорошему.")

    otdat_artefakt = int(input("1 - Отдать\n2 - Не отдавать\n> "))
    if otdat_artefakt == 1:
        print("Вы не хотите конфликтов и отдаёте артефакт.")
        sleep(2)
        print("Гоблины складывают его с другим амулетом. Яркая вспышка — и они исчезают.")
        sleep(2)
        print("Вы остаетесь стоять в тишине. Вас снова обвели вокруг пальца.")
        sleep(2)
        print("Вы идёте в казарму. Усталость наваливается. Вам нужен сон.")
    else:
        print("Вы прижимаете амулет к груди и рычите: «Не получите!»")
        sleep(2)
        print("Гоблины бросаются на вас!")
        scukl_fight([heroi_igr], [goblin8 , goblin9])
        heroi_igr.oput += 300
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Вы побеждаете. Ранены, но живы.")
        sleep(2)
        print("Вы соединяете две части амулета. Вспышка света ослепляет вас...")
        sleep(2)
        print("...и вы исчезаете.")
        quit()

def day3_sequence():
    global vubor_vmeshatca , zolotisshko , heroi_igr
    print("Вы просыпаетесь. В комнате пусто — все уже разошлись, кроме одного обитателя.")
    sleep(2)
    print("У стены сидит орк — тот самый, что спал на нижней койке. Он смотрит на вас и кивает.")
    sleep(2)
    
    vibor_dialoga = int(input("1 - Подойти и заговорить\n2 - Промолчать и собираться\n> "))

    if vibor_dialoga == 1:
        heroi_igr.oput += 20
        print("Вы подходите к орку. Он лениво поднимает на вас тяжёлый взгляд.")
        sleep(1.5)
        print("Орк ухмыляется: «Живой, значит. Остальные уже свалили — кто хавать, кто разминаться.»")
        sleep(3)

        print("Он чешет подбородок и добавляет: «Говорят, сегодня в зале будет объявление. Стража что-то мутит.»")
        sleep(2)

        print("1 - Пошли вместе?\n2 - Что за объявление?\n3 - А ты вообще кто такой?")
        otvet_orc = int(input("> "))
        
        if otvet_orc == 1:
            print("Орк встаёт, хрустя шеей, и хлопает себя по броне: «Ладно. Вдвоём — меньше шансов, что нас выберут первыми.»")
        elif otvet_orc == 2:
            print("Орк понижает голос: «Поговаривают, будет бой. Не простой — с тварью из Пустошей. Мутант, говорят, здоровенный.»")
            sleep(2)
            print("...")
            sleep(2)
            print("Он криво усмехается: «Выберут кого-то из нас. Вернее, тех, кого не жалко.»")
            sleep(2)
            print("Орк: «Пошли, лучше сами всё услышим. Тут слухам верить — последнее дело.»")
        else:
            print("Орк хмыкает: «Имя тебе ничего не скажет. А вот если я прикрою тебе спину — запомнишь.»")
            sleep(2.5)
            print("Он направляется к выходу: «Давай, не зевай. Сейчас начнётся самое интересное.»")
    else:
        print("Вы собираете свои вещи, краем глаза следя за орком. Он только молча кивает и выходит вместе с вами.")
        sleep(2)

    sleep(2)
    print("Толпа скапливается у стены, где уже стоит хмурый охранник. Рядом с ним — начальник смены с табличкой.")
    sleep(3)
    print("Страж резко рявкает: «Тишина! Слушать всем!»")
    sleep(1.5)
    print("Он оглядывает толпу, затем громко:")
    print("«Через три дня — особый бой. В Пустошах поймали мутировавшего орка. Живого.»")
    sleep(2)
    print("«Выступать будут добровольцы… или те, кто сильно достал руководство. Выбирайте, что лучше.»")
    sleep(3)
    print("Толпа зашевелилась: кто-то усмехается, кто-то тихо матерится, кто-то отходит к стене, побледнев.")

    sleep(3)
    print("Из толпы выходит Бармотун — молча, спокойно. Остановившись перед охраной, он поворачивается к арене.")
    sleep(2)
    print("Бармотун: «Раз языки трепать умеете — значит, силы ещё есть.»")
    sleep(1.5)
    print("Он обводит всех тяжёлым взглядом.")
    print("«Завтра — отборочные бои. Потом день отдыха. А потом — мутант. Готовьтесь.»")
    sleep(4)

    print("\nВы подходите к Бармотуну.")
    print("Герой: «Вы говорили что-то про тренировку...»")
    sleep(2)
    print("...")
    sleep(2)

    if vabor_otveta == 1:
        print("Бармотун кивает: «Обещал — значит, будет. Пошли, время не ждёт.»")
        heroi_igr.oput += 20
        sleep(3)
        print("...")

        sleep(2)
        print("Вы проходите изнурительную тренировку: удары, падения, боль и крики. Бармотун не щадит никого.")
        sleep(3)
        print("К концу дня мышцы гудят, но вы чувствуете — стали крепче, быстрее, злее.")
        heroi_igr.oput += 200
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    else:
        print("Бармотун прищуривается: «Учиться? Хех… Ты вообще знаешь, с какой стороны меч держать, салага?»")
        sleep(2)
        print("Он бросает взгляд в сторону тренировочной площадки.")
        print("Бармотун: «Победишь в поединке — посмотрим, стоит ли тратить на тебя своё время.»")
        sleep(4)

        prismotrec = int(input("1 - Присмотреться к противнику\n2 - Не тратить время\n> "))
        if prismotrec == 1:
            if heroi_igr.perception >= 2:
                print("Ты внимательно оцениваешь противника: гоблин крепкий, но прихрамывает, и левый глаз будто не видит.")
                sleep(2)
                print("В руке у него тяжёлый молот, доспех — потрёпанный, почти бесполезный.")
            else:
                print("Ты пытаешься рассмотреть гоблина, но ничего особенного не замечаешь.")
        else:
            print("Ты решаешь не терять времени на разглядывания.")
            sleep(2)

        scukl_fight([heroi_igr], [goblin6])
        heroi_igr.oput += 100
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

        sleep(2)
        print("Бармотун хмыкает: «Жив остался — уже неплохо. Ладно, начнём с основ.»")
        sleep(2)
        print("...")

        sleep(2)
        print("Тренировка изматывающая. Бармотун бьёт, кричит, заставляет вставать снова и снова.")
        sleep(3)
        print("Ты учишься быстро — от этого зависит, останешься ли жив.")
        sleep(2)
        heroi_igr.oput += 200
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    sleep(2)
    print("Бармотун бросает тебе полотенце: «Слабоват, но потенциал есть. мы продолжим.»")
    sleep(2)

    print("=== Вечер. Возвращение в казарму ===")
    sleep(2)
    print("На подходе к казарме ты замечаешь троих гоблинов в углу. Тихо шепчутся, косятся в твою сторону.")
    sleep(3)

    vubor_vmeshatca = int(input("1 - Подслушать\n2 - Вмешаться открыто\n3 - Пройти мимо\n> "))
    if vubor_vmeshatca == 1:
        print("Вы притаились за ящиком и внимательно слушаете.")
        sleep(2)
        print("Гоблин 1: «Если бы найти все три части артефакта, можно было бы телепортнуться за стены!»")
        sleep(1.5)
        print("Гоблин 2: «Одна уже у нас. Вторую вчера кто-то вытащил из драки... вроде гоблин. Третья — в канализации.»")
        sleep(2)
        print("Гоблин 3: «Надо действовать. Времени мало, скоро начнётся бой с тем мутантом.»")
        sleep(2)
        print("Вы решаете пока держать это при себе... но мысль уже засела в голове.")

        vubor_vmeshatca_dal = int(input("1 - Подойти к ним\n2 - Всё же пройти мимо\n> "))
        if vubor_vmeshatca_dal == 1:
            heroi_igr.oput += 20
            print("\nВы выходите из тени. Гоблины вздрагивают и поворачиваются к вам.")
            sleep(1.5)
            print("Гоблин 1 (подозрительно): «Ты нас подслушивал?»")
            sleep(1.5)
            print("Герой: «Да. И я могу вам помочь. Одна часть артефакта у меня.»")
            sleep(3)
            print("Вы достаёте амулет — глаза гоблинов загораются.")
            print("Гоблин 2: «Вот это поворот... Ладно. Тогда слушай.»")
            sleep(2)
            print("Гоблин 3: «У тебя есть три дня. Не найдёшь последнюю часть — уйдём без тебя.»")
            sleep(3)
            print("Гоблин 1: «Канализация под блоком С, решётка за прачечной. Но там не прогулка...»")
            sleep(2)
            print("Вы кивнули. Возможность выбраться появилась. Осталось только выжить...")
        else:
            print("\nВы решаете не вмешиваться. Лучше не лезть, пока не уверен.")
            sleep(2)
            print("...")
            sleep(2)

    elif vubor_vmeshatca == 2:
        heroi_igr.oput += 20
        print("\nВы уверенно подходите к гоблинам. Те мгновенно замирают и уставились на вас.")
        podhod = int(input("1 - «Расслабьтесь. Я не стукач.»\n2 - «Побег, значит, замышляете?»\n> "))
        if podhod == 1:
            print("Гоблины переглядываются, затем один кивает.")
            sleep(1.5)
            print("Гоблин 2: «Если так — слушай.»")
            sleep(1.5)
            print("Они рассказывают о побеге и трёх частях артефакта. Упоминают, что одна уже у вас.")
            vubor_govor_art = int(input("1 - Рассказать о своём артефакте\n2 - Промолчать\n> "))
            if vubor_govor_art == 1:
                print("Вы достаёте артефакт. Гоблины оживляются.")
                sleep(1.5)
                print("Гоблин 1: «Отлично. Осталась одна часть — в канализации. У тебя три дня.»")
                print("Гоблин 2: «Вход — за прачечной, у блока С. Только смотри в оба — там не одни крысы.»")
                sleep(3)
                print("Вы почувствовали, что стали частью чего-то большего... или опасного.")
            else:
                print("Вы решаете не раскрывать всех карт.")
                print("Гоблины заканчивают рассказ и уходят, бросив на вас последний взгляд.")
        else:
            print("Гоблин 3 (с холодом): «Не твоё дело. Катись, пока цел.»")
            print("Вы поняли намёк и отошли, не провоцируя лишнего.")
            print("...")
            sleep(2)
    else:
        print("Вы решаете не вмешиваться. Может, и к лучшему — слишком много шума сегодня.")
        sleep(2)
        print("...")
        sleep(2)
    sleep(3)
    print("\nВы заходите в свою коморку и ложитесь на койку.")
    sleep(3.5)
    print("Завтра будет ещё один бой... или шанс.")
    heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

def day4_sequence():
    global zolotisshko , heroi_igr
    heroi_igr.oput += 40
    print("Вы просыпаетесь от глухого удара гонга. День начинается.")
    sleep(2)
    print("На этот раз вас не зовут — вы уже знаете, куда идти.")
    sleep(2)
    print("Направляетесь в тренировочный зал. Там вас уже ждёт знакомое, но сейчас особенно мрачное лицо...")
    sleep(2)
    print("...")
    sleep(1)

    print("\nИнквизитор, тот самый, что сопровождал вас на первую арену, встречает взглядом, полный презрения.")
    sleep(2)
    print("Сегодня он в простой броне и без знаков отличия — понижение, как он сам сказал, из-за вас.")
    sleep(2)
    print('Инквизитор (со злой усмешкой): «Ну что, зеленокожая мерзость... Меня понизили. Из-за тебя, сукин ты ребёнок!»')
    sleep(3)
    print('«Выбирай снаряжение, и не тупи — другого шанса не будет. Не то изобью лично.»')
    sleep(2)

    print("\n1 - Кожанный доспех и старый клинок из вердана")
    print("2 - Ржавая кольчуга и двуручный топор")
    print("3 - Доспех легионера, ржавый и с дырами, с мечом и щитом")
    print("4 - Ламеллярный поваренный доспех с двуручным мечом")
    vibor_broni = int(input("> "))

    if vibor_broni == 1:
        print('Инквизитор ухмыляется: «Ха! Легкий и жалкий, как крыса в углу. Надеюсь, хватит твоей жалкой ловкости, чтобы не упасть на лицо.»')
        heroi_igr.add_item(weapon1)
        heroi_igr.add_item(torso1)
        heroi_igr.add_item(helmet1)
        heroi_igr.add_item(boots1)
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    elif vibor_broni == 2:
        print('Инквизитор злобно кивает: «Грубая сила, как у дикого кабана. Главное — не перережь себе ногу этим топором, ублюдок.»')
        heroi_igr.add_item(weapon2)
        heroi_igr.add_item(torso2)
        heroi_igr.add_item(helmet2)
        heroi_igr.add_item(boots2)
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    elif vibor_broni == 3:
        print('Инквизитор насмешливо: «Думаешь, станешь легионером? Мечтай дальше, тварь. Ты никогда не будешь достоин.»')
        heroi_igr.add_item(weapon3)
        heroi_igr.add_item(torso3)
        heroi_igr.add_item(helmet3)
        heroi_igr.add_item(boots3)
        heroi_igr.add_item(shield3)
        heroi_igr.oput += 40
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    elif vibor_broni == 4:
        print('Инквизитор скалится, голос холоден: «Ламеллярный доспех? Смотри, чтобы не утонул в нём, зеленый позор.»')
        heroi_igr.add_item(weapon4)
        heroi_igr.add_item(torso4)
        heroi_igr.add_item(helmet4)
        heroi_igr.add_item(boots4)
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    else:
        print('Инквизитор с презрением: «Не берёшь ничего? Тогда вали отсюда, балбес. Не мешай другим готовиться к смерти.»')
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    print("\nИнквизитор кивает и уходит прочь. Из соседней очереди слышится громкий крик — кто-то явно не доволен.")
    sleep(2)
    print("Стражник: «Следующий! Живей!»")
    sleep(2)

    print("\nК вам подходит орк-тренер Бармотун.")
    sleep(1)
    print("...")
    sleep(2)
    print("Бармотун: «Слушай, ты справишься. Главное — не теряй головы. В прямом смысле.»")
    sleep(2)

    print("Издалека раздаётся суровый голос стражника.")
    sleep(2)
    print("Стражник (кричит): «Эй, номер 87! Время вышло — подходи к арене!»")
    sleep(3)
    print("\n--- Ты направляешься к арене. Зрители гудят, замирают в ожидании. Бой начинается! ---")
    sleep(2)
    print("Ты выходишь на арену. Противник уже готов драться насмерть. Взгляд встречается — сегодня не будет пощады.")
    sleep(3)

    prismoter_protivnik = int(input("1 - Осмотреть гоблина\n2 - Не присматриваться\n> "))  

    brosok_kuba_variativno = brosok_kuba(5 , "perception" , heroi_igr)
    if prismoter_protivnik == 1 and brosok_kuba_variativno:
        print(
            "Вы внимательно осматриваете противника:\n"
            "У него в руках два кинжала — он выглядит ловким и быстрым.\n"
            "На нём лёгкая кожаная броня с металлическими вставками — надёжная, но не слишком тяжёлая."
        )
        heroi_igr.oput += 20
    else:
        print("Вы не замечаете ничего особенного.")

    scukl_fight([heroi_igr], [goblin7])
    heroi_igr.oput += 200
    heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

    sleep(2)
    print("\n--- Победа! Противник повержен. Ты снова выжил. ---")
    sleep(2)

    print("Вы выходите с арены, дрожащие руки сжимаются в кулаки. Стражники кивают и отводят в комнату гладиаторов.")
    sleep(2)
    print("...")
    sleep(2)
    print("В помещении с гладиаторами вас встречает знакомый хобгоблин — тот, что говорил с вами в столовой.")
    sleep(3)
    print("Хобгоблин (шёпотом): «Ты справился. Я знал. Пошли... в одно место, покажу кое-что.»")
    sleep(3)

    if  vubor_vmeshatca == 1 or vubor_vmeshatca == 2 :
        otvet_idti_kyda = int(input("1 - идти за ним \n 2 - кивнуть в знак согласия  \n 3 - я занят давай потом"))
        if otvet_idti_kyda == 1:
            print("Хобгоблин коротко кивает и ведёт вас через узкий коридор за складскими ящиками.")
            sleep(2)
            print("Вы почти крадётесь. Вскоре вас поглощает полумрак катакомб...")
            heroi_igr.oput += 40
            blek_market()
            return


        if otvet_idti_kyda == 2:
            print("Хобгоблин оглядывается: «Возможно. У некоторых там есть информация. Главное — не нарываться.»")
            sleep(2)
            print("Он делает знак рукой. «Идём через склады. Там один проход вниз — в катакомбы под ареной.»")
            heroi_igr.oput += 40
            blek_market()
            return

        elif otvet_idti_kyda == 3:
            print("Хобгоблин усмехается: «Твоя воля. Но я пойду. Если передумаешь — ищи вход у южной стены склада.»")
            sleep(2)
            print("Он скрывается за дверью. А вы остаетесь стоять в тишине.")
            sleep(2)
            katakombu()
            return
        else:
            print("Вы тормозите слишком долго, и хобгоблин, фыркнув, уходит один.")
            print("Возможность упущена.")
            sleep(3)
            katakombu()
            return
    else:
        print("Хобгоблин коротко кивает и ведёт вас через узкий коридор за складскими ящиками.")
        sleep(2)
        print("Вы почти крадётесь. Вскоре вас поглощает полумрак катакомб...")
        heroi_igr.oput += 40
        blek_market()
        return

brosok_kuba_variativno = False

def day5_podgotovka():
    global zolotisshko , heroi_igr , pokazat_karty
    print("Вы просыпаетесь от громкого стука в дверь.")
    sleep(2)
    print("— Эй, проснись, соня! — знакомый голос хобгоблина.")
    sleep(2)
    print("Вы открываете дверь. Перед вами стоит ваш старый знакомый, слегка хмельной, но бодрый как всегда.")
    sleep(3)
    print("— Через пару часов будет объявление в тренировочном зале. Пойдём заранее, потолкуем по пути.")
    sleep(4)
    print("Он ждёт вашего ответа.")


    if foliant :
        choice_5day_1 = int(input("1 - Пойти с хобгоблином сразу\n2 - Остаться, прочитать фолиант\n> "))
        if choice_5day_1 == 1:
            print("Вы киваете. — Ладно, пошли.")
            heroi_igr.oput += 40
            sleep(2)
            print("Вы идёте по коридорам арены. Хобгоблин что-то болтает о пиве, тренировках, о свободе.")
            sleep(2)
            print("В тренировочном зале вас встречает орк-тренер. Он молча машет рукой.")
            sleep(3)
            print("Вы втроём о чём-то разговариваете, пока зал постепенно заполняется.")
            sleep(2)
        else:
            print("— Я пока останусь. У меня… свои дела.")
            sleep(2)
            print("Хобгоблин ухмыляется и уходит.")
            sleep(2)
            print("Вы достаёте фолиант. Слова пульсируют, переливаются.")
            sleep(2)
            print("Вы читаете древние заклинания. Что-то в вашей душе меняется.")
            heroi_igr.oput += 100
            sleep(2)
            maagia_izushenie()
            sleep(2)
            print("Спустя время дверь резко открывается. Это Бармотун.")
            sleep(3)
            print("— Идём. Собрание. Не опоздай.")
    else:
        print("Вы киваете. — Ладно, пошли.")
        heroi_igr.oput += 40
        sleep(2)
        print("Вы идёте по коридорам арены. Хобгоблин что-то болтает о пиве, тренировках, о свободе.")
        sleep(2)
        print("В тренировочном зале вас встречает орк-тренер. Он молча машет рукой.")
        sleep(3)
        print("Вы втроём о чём-то разговариваете, пока зал постепенно заполняется.")
        sleep(2)

    print("...")
    sleep(2)
    print("\n--- ТРЕНИРОВОЧНЫЙ ЗАЛ ---")
    print("Внезапно двери открываются. В зал входят двое стражников в чёрных доспехах.")
    sleep(4)
    brosok_kuba_variativno = brosok_kuba(10 , "perception" , heroi_igr)
    if brosok_kuba_variativno:
        print(
        "Вы замечаете детали:\n"
        "Оба стражника закованы в мефриловые латы с головы до пят.\n"
        "Один держит в руках люцернский молот, другой — огромный двуручный меч, похожий на клеймор.\n"
        "На их доспехах видны знаки отличия — это воины aрката."
        )
        sleep(5)
        heroi_igr.oput += 40

    print("Один из стражников выходит вперёд и начинает зачитывать приказ, голос звучит холодно и отстранённо:")
    sleep(2)
    print("«Завтра на арене — бой с мутантом. Сражение будет состоять из трёх фаз.»")
    sleep(3)
    print("«Сначала — подготовка. Затем — атака тварей, чтобы проверить слабейших. В финале — бой с мутантом. Участвуют все. Без исключений.»")
    sleep(3)
    print("«Решайте сами, кто выйдет первым. Время пошло.»")
    sleep(2)
    print("Стражники разворачиваются и уходят, не дожидаясь реакции.")
    print("...")
    sleep(4)

    print("Толпа оживает — гул, ругань, шепот. Напряжение сгущается, как перед бурей.")
    sleep(3)
    print("Голос Бармотуна разрывает шум:")
    sleep(2)
    print("— ВСЕ В СТОЛОВУЮ! СЕЙЧАС ЖЕ! БУДЕМ РЕШАТЬ, КАК НЕ СДОХНУТЬ ЗАВТРА!")
    print("...")
    sleep(3)

    print("Вы двигаетесь вместе с остальными, сквозь шум и взгляды, полные тревоги.")
    sleep(1)
    print("...")
    sleep(3)

    print("\n--- СТОЛОВАЯ ---")
    print("Бармотун собирает лидеров группировок за один стол: хобгоблин, садзури, 'Тёмный клык' и другие.") 
    sleep(2)
    print("Вы пока держитесь в стороне. Ждёте.")
    sleep(2)
    print("Разговор становится всё громче. Кто-то размахивает картой.")
    sleep(4)
    print("Решение принято почти единогласно — вооружённый побег.")
    sleep(2)
    if karta :
        pokazat_karty = int(input("1 - Рассказать про карту\n2 - Промолчать\n> "))
        if pokazat_karty == 1:
            print("Вы достаёте карту и протягиваете её Бармотуну.")
            sleep(2)
            print("Бармотун хмурится: «Что это?»")
            sleep(3)
            print("Вы: «Я убил Гарра. У него была эта карта. Думаю, она может помочь нам сбежать.»")
            sleep(3)
            print("Бармотун молчит, затем произносит: «Ты... убил Гарра?.. Это же был лучший охотник...»")
            sleep(2)
            print("Он качает головой: «Знаешь что, лучше не рассказывай. Не хочу знать, как ты это сделал.»")
            sleep(4)

            print("Он разворачивает карту и показывает её остальным.")
            sleep(2)
            print("Бармотун: «Это карта Гарра. Я знал его. Он не стал бы носить фальшивку. Смотрим внимательно.»")
            sleep(3)
            print("...")

            sleep(2)
            print("Один из бойцов указывает пальцем: «Вот! Здесь может быть проход... старый склеп!»")
            sleep(2)
            print("Другой кивает: «Он завален, но завал неглубокий. Разобрать можно, если быстро работать.»")
            sleep(3)

            print(f"Бармотун: «Решено. Двигаемся по карте. Все — вооружайтесь. Это не будет лёгкая прогулка. {heroi_igr.Name}, ты поведёшь группу к завалу.»")
            sleep(4)
            print("Бармотун: «Остальные — на прикрытие. Гоблинов надо защитить. Без них мы не выберемся.»")
            sleep(3)
            print("Бармотун громко: «Всё ясно?!»")
            sleep(1.5)
            print("С разных сторон слышатся голоса: «Да точно!», «Поняли!», «Будет сделано!»")
            sleep(2)
            print("...")
            sleep(3)


        else:
            pokazat_karty = 2
            sleep(1)
            print("...")
            sleep(1)
    else:
        pokazat_karty = 2
        print("...")
        sleep(1)
    print("Бармотун говорит: — План таков. Будет ТРИ группы. Две штурмовые. Одна диверсионная.")
    sleep(3)

    print("\n1-я штурмовая:")
    print("— Пройдёт через тренировочный зал. Там есть решётка, за которой — оружейка, потом темница, и сеть туннелей, ведущих к поверхности.")
    print("— Её охраняют двое. Мы заложим взрывчатку, прорвёмся.")
    sleep(6)
    print("— Также там проходит патруль из стражников. Меняются часто — нужно действовать точно.")
    sleep(3)
    print("— Один из наёмников показывает карту:")
    print("  'После решётки — направо, потом вверх по винтовой лестнице. Там, в сторожевой коморке, заложим второй заряд.'")
    sleep(3)
    print("  'Через пролом в стене будет раздвоение: влево — узкий коридор, он ведёт к центральному выходу. Вправо — к казармам стражи.'")
    sleep(4)
    print("— Придётся действовать очень быстро. Если нас заметят — вся стража сбежится, и выхода уже не будет.")

    print("\n2-я штурмовая:")
    print("— Пройдёт через столовую. Там охраны меньше, но сложный доступ.")
    sleep(3)
    print("— Устроим потасовку. Когда охрана выйдет, перебьём её. Затем через склады — к выходу.")
    sleep(4)

    print("\nДиверсионная группа:")
    print("— Отправится в катакомбы. Их задача — достать взрывчатку, устроить там панику.")
    sleep(3)
    print("— Это отвлечёт половину стражи от главного зала.")
    sleep(3)

    print("\nБармотун поворачивается к вам:")
    sleep(2)
    print(f"— {heroi_igr.Name} поведёшь первую штурмовую группу.")
    sleep(3)
    print("— Вторая — за мной и Садзури.")
    sleep(4)
    print("— Третья — хобгоблин и Тёмный Клык.")

    print("Они продолжают спорить о маршрутах, схемах, отвлекающих манёврах. Вы теряетесь в деталях...")
    sleep(1)
    print("...")
    sleep(3)

    print("\nСпустя время Бармотун подходит к вам отдельно:")
    sleep(3)
    print("— Если хочешь — зайди ко мне. Подготовлю тебя к настоящей драке. Устроим спарринг.")
    if foliant :
        choice_training = int(input("1 - Пойти тренироваться с Бармотуном\n2 - Потренироваться магии в одиночестве\n> "))

        if choice_training == 1:
            print("Вы идёте с бармотуном в тренеровочный зал он говорит идти на ринг а он пока оденитца спустя пару минут он заходит на ринг.")
            sleep(2)
            print("он в ламелярной броне она хорошо ухожена также есть литые чясти доспеха как шлем или поножы полностью сделаны из хорошей стали заметно что ето чясти другого доспеха в руках он держыт огромный цвайхандер ")
            sleep(4)
            print("— Не жди поблажек. Сегодня ты гладиатор, а не новичок.")
            sleep(3)
            scukl_fight([heroi_igr], [barmotun])
            heroi_igr.oput += 400 
            heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
            print("Вы возвращаетесь в казарму, вы решаете расшифровать карту сами.")
            sleep(5)
        else:
            print("Вы решаете остаться у себя. Ваша магия требует внимания.")
            sleep(3)
            print("Вы зажигаете свечи, кладёте фолиант перед собой и начинаете практиковать заклинания.")
            sleep(2)
            heroi_igr.oput += 300
            maagia_izushenie()
            heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
            sleep(2)
            print("После изучения заклинаний вы приступаете к изучению карты.")
            sleep(5)

    else:
        print("Вы идёте с бармотуном в тренеровочный зал он говорит идти на ринг а он пока оденитца спустя пару минут он заходит на ринг.")
        sleep(2)
        print("он в ламелярной броне она хорошо ухожена также есть литые чясти доспеха как шлем или поножы полностью сделаны из хорошей стали заметно что ето чясти другого доспеха в руках он держыт огромный цвайхандер ")
        sleep(5)
        print("— Не жди поблажек. Сегодня ты гладиатор, а не новичок.")
        sleep(3)
        scukl_fight([heroi_igr], [barmotun])
        heroi_igr.oput += 400 
        heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)
        if pokazat_karty == 2:
            print("Вы возвращаетесь в казарму, вы решаете расшифровать карту сами.")
        else:
            pass
        sleep(5)
        

def day6_podgotovka():
    global zolotisshko , heroi_igr
    karta
    print("Наступает шестой день...")
    sleep(1)
    print(f" {heroi_igr.Name} просыпается раньше всех. Его блок ещё спит.")
    sleep(3)
    if karta :
        print("1 — Следовать по карте, найденной ранее.")
        sleep(2)
        print("2 — Разбудить Бармотуна и начать штурм.")
        choice = int(input("\nЧто вы выберете?\n> "))
        if choice == 1:
            print("\nВы выбираете путь по карте... Один.")
            sleep(1)
            print("Шаги гулко раздаются в тишине подземелий. Никого рядом. Только вы и каменные стены.")
            sleep(2)
            print("Через узкие, пыльные тоннели вы добираетесь до старого провала — зияющей дыры в полу.")
            sleep(2)
            print("Он ведёт вниз, туда, где спят мёртвые... В древнюю гробницу.")
            sleep(1.5)
            print("Вы спрыгиваете, и звук падения гулко отражается от каменных сводов.")
            sleep(1)
            print("Бродя по запылённым коридорам, вы чувствуете, как напряжение нарастает. С каждой тенью — всё больше тревоги.")
            sleep(2)
            print("Вдруг сзади слышится шорох. Вы оборачиваетесь.")
            sleep(1.5)
            print("Скрип костей. Треск крышек гробов. Из мрака поднимаются скелеты — с древним оружием и пустыми глазницами.")
            sleep(2)
            print("Сражение начинается! И вы один против троих...")
            scukl_fight([heroi_igr], [skelet1, skelet2, skelet3])

            heroi_igr.oput += 700
            heroi_igr = meny_persong(heroi_igr, mob_hp_parts1=None)

            print("После тяжёлой схватки вы, задыхаясь, осматриваете останки.")
            sleep(1.5)
            print("Среди обломков костей и ржавого металла — странный ключ. Тяжёлый, старинный, с символами, которых вы не знаете.")
            sleep(2)
            print("Вы понимаете — он от чего-то важного.")
            sleep(1.5)
            print("Продвигаясь дальше, вы упираетесь в обвал.")
            sleep(1)
            print("По старой книге, которую вы когда-то читали, вы вспоминаете: этот завал — не случайность. Его устроили, чтобы никто не сбежал.")
            sleep(2)
            print("Один, в полном мраке, вы начинаете разгребать камни, по чуть-чуть освобождая путь.")
            sleep(1.5)
            print("Время тянется. Ваши руки в крови. Воздух тяжёлый. Слышны только собственное дыхание и стук сердца.")
            sleep(2)
            print("Где-то над вами — глухие звуки взрывов, топот, крики. Штурм уже начался.")
            sleep(2)
            print("Спустя час неумолимого труда — проход открыт.")
            sleep(1.5)
            print("Вы выбираетесь наружу, весь в пыли и ссадинах.")
            sleep(2)
            print("Свет бьёт в глаза.")
            print("Солнце.")
            sleep(1)
            print("Свобода.")
            sleep(1)
            print("Вы один. Но вы выжили.")
            print("Конец.")
            return
        else:
            print("\nВы решаете разбудить Бармотуна.")
            sleep(1)
            print("вы выходите из своей комноты")
            sleep(2)
            print("идете по кородорм к бармотуну вспоминая о том что сегодня решытца судьба ")
            sleep(2)
            print("заходя к бармотуну вы видите как он разминаетца")
            sleep(1)
            print("бармотун о ты уже неспиш я какраз хотел идтик тибе пара будить остальных  ")

            if pokazat_karty == 1:
                print("Вы идёте вместе с Бармотуном, собирая отряды.")
                sleep(2)
                print("...")
                sleep(2)
                print("Бармотун: Все в сборе! Готовимся выступать! — говорит он. — Бери тот отряд гоблинов, они отличные бойцы. Идите прочищать проход, мы пойдём за вами.")
                sleep(2)
                print("Вы подходите к гоблинам.")
                goblin_vybor = int(input("1 - За мной \n2 - Выступаем \n3 - Идёмте, нам предстоит работа\n"))
                print("Гоблины поднимаются и хором отвечают: Так точно, командир!")
                sleep(2)
                print("Вы осматриваете гоблинов: их всего 5. Выглядят неплохо — все вооружены добротными тесаками и топорами.")
                sleep(2)
                print("Броня у них довольно крепкая: на кожаных доспехах нашиты стальные пластины, а на головах — стальные шлемы.")
                sleep(2)
                print("Вы направляетесь к проходу под Колизеем.")
                sleep(2)
                print("Бармотун: А ну, стоять! Куда пошёл? Карту забыл!")
                sleep(2)
                print("Он подходит к вам, лает и показывает карту, указывая куда идти.")
                sleep(2)
                print("...")
                sleep(2)
                print("Вы уже блуждаете по катакомбам этого чёрного рынка.")
                sleep(2)
                print("Подходите к чёрному провалу в полу — там ничего не видно.")
                sleep(2)
                print("Вы подаёте знак гоблинам, что пора спускаться, и прыгаете вниз.")
                sleep(2)
                print("За вами прыгают союзники, они зажигают факелы.")
                brosok_kuba_variativno = brosok_kuba(15, "perception", heroi_igr)

                if brosok_kuba_variativno:
                    print("Вокруг вас десятки гробов. Все они запечатаны — видно, что к ним не прикасалась рука человека уже десятилетиями.")
                    sleep(2)
                    print("Вы узнаёте это место — погребение древних героев.")
                    sleep(2)
                    print("...")
                else:
                    print("Вокруг вас десятки гробов. Все они запечатаны — видно, что к ним не прикасалась рука человека уже десятилетиями.")
                    sleep(2)
                    print("...")

                sleep(2)
                print("Вы идёте вдоль гробов к концу гробницы — там должен быть проход.")
                print("...")
                print("Гоблин из отряда кричит: Сзади! Скелеты! Они поднимаются!")
                sleep(2)
                print("Вы оборачиваетесь и видите, как из гробов восстают скелеты древних героев.")
                sleep(2)
                scukl_fight([heroi_igr , goblin_couz1 , goblin_couz2 , goblin_couz3 , goblin_couz4 , goblin_couz5], [skelet1, skelet2, skelet3 , skelet4 , skelet5 , skelet6])
                print("Вы чудом одолели толпу нежити, но нужно идти дальше.")
                sleep(2)
                print("...")
                sleep(2)
                print("Вы подходите к завалу из мусора, приказываете гоблинам разбирать завал, а сами направляетесь к дыре, через которую попали сюда, чтобы помочь.")
                sleep(2)
                print("...")
                sleep(2)
                print("Вы слышите топот, звуки боя, крики.")
                sleep(2)
                print("Выбираетесь из расщелины и наблюдаете, как идёт бой гоблинов со стражниками.")
                sleep(2)
                scukl_fight([heroi_igr ,goblin_couz10 , goblin_couz11 , goblin_couz12 , goblin_couz13 , goblin_couz14 , goblin_couz15 , barmotun2 ], [streg10, streg11, streg12 , streg13 , streg14 , streg15 , guard3])
                print("Вы чудом выбрались из этой передряги. К вам подходит раненый Бармотун.")
                sleep(2)
                print("Бармотун: Если бы не ты — нас бы перебили как кучу крыс. Ты освободил нам проход?.")
                sleep(2)
                print(f"{heroi_igr.Name}: Да, мы его расчистили. Можем уходить.")
                sleep(2)
                print("...")
                sleep(2)
                print("Стоя у прохода на поверхность, вы задумываетесь: как выбраться из города? Но это уже потом.")
                sleep(2)
                print("Главное — вы выбрались.")
                sleep(2)
                print("Бармотун поторапливает вас: Пора! Потом будешь вспоминать.")
                sleep(2)
                print("Конец")
                sleep(2)
                return

            else:
                print("Вы идёте вместе с Бармотуном, собирая отряды.")
                sleep(2)
                print("...")
                sleep(2)
                print("Бармотун: Все в сборе! Готовимся выступать! — говорит он. — Бери тот отряд гоблинов, они отличные бойцы. Идите к тренировочной площадке, там к вам должен подойти гоблин и передать взрывчатку.")
                sleep(5)
                print("Вы подходите к гоблинам.")
                goblin_vybor = int(input("1 - За мной \n2 - Выступаем \n3 - Идёмте, нам предстоит работа\n"))
                print("Гоблины поднимаются и хором отвечают: Так точно, командир!")
                sleep(2)
                print("Вы осматриваете гоблинов: их всего пятеро. Выглядят неплохо — все вооружены добротными тесаками и топорами.")
                sleep(2)
                print("Броня у них прочная: на кожаных доспехах нашиты стальные пластины, головы защищают стальные шлемы.")
                sleep(3)
                sleep(1)

                print("Вы направляетесь вместе с отрядом к тренировочному залу.")
                sleep(2)
                print("...")
                sleep(2)
                print("Вы ждёте у входа. Вдруг слышите топот из коридора.")
                sleep(2)
                print("К вам бежит маленький гоблин с огромным рюкзаком за спиной.")
                sleep(2)
                print('Он, задыхаясь, говорит: "Тут... взрывчатка... кинешь — БУ-БУМ!"')
                sleep(3)
                print("Вы принимаете взрывчатку, и гоблин сразу убегает, исчезая в темноте.")
                sleep(2)
                print("Вы киваете своему отряду: Всё готово. Можно начинать.")
                sleep(2)
                print("Вы подходите к решётчатым воротам. На карауле стоят двое стражников.")
                sleep(3)
                print("Они не успевают и слова вымолвить, как вы бросаете в них взрывчатку.")
                sleep(2)
                print("Оглушительный взрыв сотрясает коридор!")
                sleep(2)

                print("Когда облако пыли оседает, вы с удивлением видите, что один из стражников всё ещё стоит на ногах.")
                sleep(3)
                scukl_fight([heroi_igr , goblin_couz1 , goblin_couz2 , goblin_couz3 , goblin_couz4 , goblin_couz5], [guard1, guard2])

                print("Вы побеждаете стражу, но это был непростой бой.")
                sleep(2)
                print("Внутри вы заходите в оружейную. Вдоль стен стоят стеллажи, забитые оружием.")
                sleep(3)
                print("Вы быстро осматриваете помещение и двигаетесь дальше.")
                sleep(2)

                print("Коридор ведёт к развилке: одна сторона — к казармам стражи, другая — в темницу.")
                sleep(2)
                print("Согласно плану, в темнице можно подорвать стену — и выйти почти сразу наружу.")
                sleep(3)
                print("Вы решаете идти в темницу...")
                sleep(2)

                print("Но не успеваете добраться — из-за угла выбегает патруль, привлечённый шумом.")
                sleep(3)
                print('Инквизитор: "А ну стоять, рабы!"')
                sleep(2)
                print("К вам бежит Инквизитор — тот самый, которого вы видели на арене — и за ним толпа стражников.")
                sleep(2)
                scukl_fight([heroi_igr , goblin_couz1 , goblin_couz2 , goblin_couz3 , goblin_couz4 , goblin_couz5], [inquisitor, streg1, streg2 , streg10, streg11, streg12 , streg13 , streg14 , streg15])

                print("Вы одерживаете победу, но этот бой стоил вашему отряду слишком дорого.")
                sleep(2)
                print("Все изранены, на ногах держатся из последних сил.")
                sleep(2)
                print("Но останавливаться нельзя — вы идёте дальше сквозь залы, коридоры, помещения, имён которых уже не вспомнить.")
                print("...")
                sleep(5)

                print("Наконец вы добираетесь до стены. Крепко зажав взрывчатку, бросаете её в нужное место.")
                sleep(2)
                print("Громкий взрыв — и перед вами открывается новый проход.")
                sleep(2)
                print("Вы пробираетесь через пыльное отверстие в стене.")
                sleep(2)
                print("На полу лежит разорванный труп, но вы лишь отводите взгляд — сейчас не до этого.")
                sleep(2)
                print("Вы продолжаете путь к центральному выходу.")
                sleep(2)

                print("...")
                sleep(2)
                print("Вы открываете тяжёлую металлическую дверь.")
                sleep(2)
                print("За ней — город.")
                sleep(2)
                print("Но это не тот город, что вы знали.")
                sleep(2)
                print("Весь в огне. По улицам бродят демоны.")
                sleep(2)
                print("Над зданиями зияют межмерные врата — из них бесконечным потоком выходят твари из Ада.")
                sleep(2)
                print("Это не свобода. Это только начало.")
                sleep(6)

                print("Конец")
                sleep(2)
                return
                




    else:
        print("вы выходите из своей комноты")
        sleep(3)
        print("идете по кородорм к бармотуну вспоминая о том что сегодня решытца судьба ")
        sleep(4)
        print("заходя к бармотуну вы видите как он разминаетца")
        sleep(3)
        print("бармотун о ты уже неспиш я какраз хотел идтик тибе пара будить остальных  ")
        sleep(4)

        print("Вы идёте вместе с Бармотуном, собирая отряды.")
        sleep(3)
        print("...")
        sleep(1.5)
        print("Бармотун: Все в сборе! Готовимся выступать! — говорит он. — Бери тот отряд гоблинов, они отличные бойцы. Идите к тренировочной площадке, там к вам должен подойти гоблин и передать взрывчатку.")
        sleep(5)
        print("Вы подходите к гоблинам.")
        sleep(3)
        goblin_vybor = int(input("1 - За мной \n2 - Выступаем \n3 - Идёмте, нам предстоит работа\n"))
        print("Гоблины поднимаются и хором отвечают: Так точно, командир!")
        sleep(3)
        print("Вы осматриваете гоблинов: их всего пятеро. Выглядят неплохо — все вооружены добротными тесаками и топорами.")
        sleep(4)
        print("Броня у них прочная: на кожаных доспехах нашиты стальные пластины, головы защищают стальные шлемы.")
        sleep(4)

        print("Вы направляетесь вместе с отрядом к тренировочному залу.")
        sleep(2)
        print("...")
        sleep(1.5)
        print("Вы ждёте у входа. Вдруг слышите топот из коридора.")
        sleep(3)
        print("К вам бежит маленький гоблин с огромным рюкзаком за спиной.")
        sleep(3)
        print('Он, задыхаясь, говорит: "Тут... взрывчатка... кинешь — БУ-БУМ!"')
        sleep(3)
        print("Вы принимаете взрывчатку, и гоблин сразу убегает, исчезая в темноте.")
        sleep(3)
        print("Вы киваете своему отряду: Всё готово. Можно начинать.")
        sleep(3)
        print("Вы подходите к решётчатым воротам. На карауле стоят двое стражников.")
        sleep(3)
        print("Они не успевают и слова вымолвить, как вы бросаете в них взрывчатку.")
        sleep(3)
        print("Оглушительный взрыв сотрясает коридор!")
        print("...")
        sleep(4)

        print("Когда облако пыли оседает, вы с удивлением видите, что один из стражников всё ещё стоит на ногах.")
        sleep(3)
        scukl_fight([heroi_igr , goblin_couz1 , goblin_couz2 , goblin_couz3 , goblin_couz4 , goblin_couz5], [guard1, guard2])

        print("Вы побеждаете стражу, но это был непростой бой.")
        sleep(3)
        print("Внутри вы заходите в оружейную. Вдоль стен стоят стеллажи, забитые оружием.")
        sleep(4)
        print("Вы быстро осматриваете помещение и двигаетесь дальше.")
        sleep(3)

        print("Коридор ведёт к развилке: одна сторона — к казармам стражи, другая — в темницу.")
        sleep(4)
        print("Согласно плану, в темнице можно подорвать стену — и выйти почти сразу наружу.")
        sleep(4)
        print("Вы решаете идти в темницу...")
        sleep(3)

        print("Но не успеваете добраться — из-за угла выбегает патруль, привлечённый шумом.")
        sleep(3)
        print('Инквизитор: "А ну стоять, рабы!"')
        sleep(3)
        print("К вам бежит Инквизитор — тот самый, которого вы видели на арене — и за ним толпа стражников.")
        sleep(4)
        scukl_fight([heroi_igr , goblin_couz1 , goblin_couz2 , goblin_couz3 , goblin_couz4 , goblin_couz5], [inquisitor, streg1, streg2 , streg10, streg11, streg12 , streg13 , streg14 , streg15])

        print("Вы одерживаете победу, но этот бой стоил вашему отряду слишком дорого.")
        sleep(4)
        print("Все изранены, на ногах держатся из последних сил.")
        sleep(3)
        print("Но останавливаться нельзя — вы идёте дальше сквозь залы, коридоры, помещения, имён которых уже не вспомнить.")
        sleep(4)
        print("...")
        sleep(1.5)

        print("Наконец вы добираетесь до стены. Крепко зажав взрывчатку, бросаете её в нужное место.")
        sleep(4)
        print("Громкий взрыв — и перед вами открывается новый проход.")
        sleep(3)
        print("Вы пробираетесь через пыльное отверстие в стене.")
        sleep(3)
        print("На полу лежит разорванный труп, но вы лишь отводите взгляд — сейчас не до этого.")
        sleep(4)
        print("Вы продолжаете путь к центральному выходу.")
        sleep(3)

        print("...")
        sleep(1.5)
        print("Вы открываете тяжёлую металлическую дверь.")
        sleep(3)
        print("За ней — город.")
        sleep(3)
        print("Но это не тот город, что вы знали.")
        sleep(3)
        print("Весь в огне. По улицам бродят демоны.")
        sleep(4)
        print("Над зданиями зияют межмерные врата — из них бесконечным потоком выходят твари из Ада.")
        sleep(5)
        print("Это не свобода. Это только начало.")
        sleep(6)

        print("Конец")
        sleep(2)
        return



def brosok_kuba(kc , modefikator , heroi):
    print(f"сложность броска: | {kc} |")
    print(f"проверка на: {modefikator}")
    modefikator = getattr(heroi, modefikator, 0)
    bros_kuba = input("🎲 ")
    sleep(1)

    kub_d20 = randint(1 , 20) + modefikator
    if kub_d20 >= kc:
        print(f"✅ успех: kc{kc} | {kub_d20}")
        sleep(2)
        return True
    else:
        print(f"❌ провал: kc{kc} | {kub_d20} ")
        sleep(2)
        return False
    


if heroi_igr.Background == 6:
    magia_heroi.append(kislotnaa)
    magia_heroi.append(led_shup)



meny_igru()


day1_igru_test()
day2_igru_test()
day3_sequence()
day4_sequence()
day5_podgotovka()
day6_podgotovka()


