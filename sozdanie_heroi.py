import json
from random import *
from time import *
import copy

from klasu import *

def Character_Creation_Menu():
    print("╔════════════════════════════════════════════════════════════╗")
    print("║               ВЫБОР РАСЫ ГЕРОЯ                             ║")
    print("╠════════╦════════════════════╦══════════════════════════════╣")
    print("║   №    ║      Раса          ║     Бонусы                   ║")
    print("╠════════╬════════════════════╬══════════════════════════════╣")
    print("║   1    ║ Гоблин             ║ Ловкость +1, Восприятие +1   ║")
    print("║   2    ║ Хобгоблин          ║ Сила +1, Выносливость +1     ║")
    print("║   3    ║ Теневой гоблин     ║ Интеллект +1, Восприятие +1  ║")
    print("║   4    ║ Пещерный гоблин    ║ Выносливость +2, Броня +5    ║")
    print("╚════════╩════════════════════╩══════════════════════════════╝")
    rasa_Heroi = int(input("Введите номер выбранной расы > "))

    print("\n╔══════════════════════════════════════════════════════════════════════════════════╗")
    print("║                              ВЫБОР ПРЕДЫСТОРИИ                                   ║")
    print("╠════════╦══════════════════════════════╦══════════════════════════════════════════╣")
    print("║   №    ║       Предыстория            ║               Бонусы                     ║")
    print("╠════════╬══════════════════════════════╬══════════════════════════════════════════╣")
    print("║   1    ║ странник                     ║ Ловкость +2 Восприятие +1                ║")
    print("║   2    ║ следопыт                     ║ Ловкость+2 Выносливость+1 бонус к броскам║")
    print("║   3    ║ монах                        ║ Сила +1, Ловкость +1,                    ║")
    print("║   4    ║ воин                         ║ Сила +2, Ловкость +1 бонус к броскам     ║")
    print("║   5    ║ паладин Абсолюта             ║ Сила +1, Интеллект +2,                   ║")
    print("║   6    ║ маг                          ║ Интеллект +4, 2 базовых заклинания       ║")
    print("╚════════╩══════════════════════════════╩══════════════════════════════════════════╝")
    сhoose_a_Background = int(input("Введите номер выбранной предыстории > "))    
    name_Heroi = input("выберите имя вышего персонажа: \n > ")
    stats_Heroi = {
            "strength":1 ,
            "agility":1 ,
            "perception":1 ,
            "Endurance":1 ,
            "Intelligence":1 ,
            "armor":1 ,
            "point":5 
            
        }
    if rasa_Heroi == 1 :
        stats_Heroi["perception"] += 1
        stats_Heroi["agility"] += 1
    elif rasa_Heroi == 2 :
        stats_Heroi["strength"] += 1
        stats_Heroi["Endurance"] += 1
    elif rasa_Heroi == 3 :
        stats_Heroi["perception"] += 1
        stats_Heroi["Intelligence"] += 1
    elif rasa_Heroi == 4 :
        stats_Heroi["Endurance"] += 2
        stats_Heroi["armor"] += 5
        

    if сhoose_a_Background == 1 : 
        stats_Heroi["agility"] += 2
        stats_Heroi["perception"] += 1    
    elif сhoose_a_Background == 2 :
        stats_Heroi["agility"] += 2
        stats_Heroi["Endurance"] += 1
    elif сhoose_a_Background == 3 : # удары за уровень получяют 1 д 4 урона монах
        stats_Heroi["strength"] += 1
        stats_Heroi["agility"] += 1
    elif сhoose_a_Background == 4 : #воин 
        stats_Heroi["strength"] += 2
        stats_Heroi["agility"] += 1
    elif сhoose_a_Background == 5 : # каждые два уровня урон повышаетца 1 д 8 урона паладин
        stats_Heroi["Intelligence"] += 2
        stats_Heroi["strength"] += 1
    elif сhoose_a_Background == 6 : # получяет заклинания маг
        stats_Heroi["Intelligence"] += 4


    while True:
        izmenitel = input(
            "выбирите какой параметр хотите изменить \n"
            f" 1 - сила {stats_Heroi['strength']} \n"
            f" 2 - ловкость {stats_Heroi['agility']} \n"
            f" 3 - восприятие {stats_Heroi['perception']} \n"
            f" 4 - выносливость {stats_Heroi['Endurance']} \n"
            f" 5 - интеллект {stats_Heroi['Intelligence']} \n >"
        )

        if izmenitel not in ['1', '2', '3', '4', '5' , '6']:
            print("Неверный ввод.")
            continue

        if stats_Heroi["point"] <= 0:
            print("Нет свободных очков для распределения.")
            zakon_pers = "да"
            

        izmenitel = int(izmenitel)

        if izmenitel == 1:
            dobavitel = int(input(f"На сколько хотите увеличить силу, очков {stats_Heroi['point']}: "))
            stats_Heroi["strength"] += dobavitel
        elif izmenitel == 2:
            dobavitel = int(input(f"На сколько хотите увеличить ловкость, очков {stats_Heroi['point']}: "))
            stats_Heroi["agility"] += dobavitel
        elif izmenitel == 3:
            dobavitel = int(input(f"На сколько хотите увеличить восприятие, очков {stats_Heroi['point']}: "))
            stats_Heroi["perception"] += dobavitel
        elif izmenitel == 4:
            dobavitel = int(input(f"На сколько хотите увеличить выносливость, очков {stats_Heroi['point']}: "))
            stats_Heroi["Endurance"] += dobavitel
        elif izmenitel == 5:
            dobavitel = int(input(f"На сколько хотите увеличить интеллект, очков {stats_Heroi['point']}: "))
            stats_Heroi["Intelligence"] += dobavitel

        stats_Heroi["point"] -= dobavitel

        zakon_pers = input("Если хотите закончить распределение очков характеристик персонажа, скажите 'да': \n> ").lower()
        if zakon_pers == "да":
            base = (stats_Heroi["Endurance"] * stats_Heroi["strength"]) + (stats_Heroi["agility"] * stats_Heroi["Endurance"])
            head = base + 10 * stats_Heroi["Endurance"]
            torso = base + 25 * stats_Heroi["Endurance"]
            left_leg = right_leg = base + 15 * stats_Heroi["Endurance"]
            left_arm = right_arm = base + 16 * stats_Heroi["Endurance"]

            # 💡 Новый код: создаём словари
            body_parts = {
                "head": head,
                "torso": torso,
                "left_leg": left_leg,
                "right_leg": right_leg,
                "left_arm": left_arm,
                "right_arm": right_arm
            }
            body_parts_max = body_parts.copy()

            heroi_igr = Heroi(
                Name=name_Heroi,
                Hp=(head + torso + left_leg * 2 + left_arm * 2) // 2,
                Mana=stats_Heroi["Intelligence"] * 25,
                rasa=rasa_Heroi,
                Background=сhoose_a_Background,
                inventory=[],
                strength=stats_Heroi["strength"],
                agility=stats_Heroi["agility"],
                armor=stats_Heroi["armor"],
                level=1,
                perception=stats_Heroi["perception"],
                Stamina=stats_Heroi["Endurance"] * 10 + stats_Heroi["Endurance"] * stats_Heroi["strength"],
                Endurance=stats_Heroi["Endurance"],
                Intelligence=stats_Heroi["Intelligence"],
                head=head,
                torso=torso,
                left_leg=left_leg,
                right_leg=right_leg,
                right_arm=right_arm,
                left_arm=left_arm,
                demage=stats_Heroi["strength"] + stats_Heroi["agility"],
                skill1="дробящий",
                skill2="дробящий",
                skill3="дробящий",
                size=10,
                helmet=None,
                armor_tors=None,
                boots=None,
                weapon_1=None,
                weapon_2=None,
                oput=0,

                body_parts=body_parts,
                body_parts_max=body_parts_max
            )
            
            with open("data_igrok.json", "w", encoding="utf-8") as file:
                json.dump(heroi_igr.__dict__, file, ensure_ascii=False, indent=4)

            print("Персонаж успешно создан и сохранён.")
            return heroi_igr
        
def load_heroi_from_json():
    try:
        with open("data_igrok.json", "r", encoding="utf-8") as file:
            data = json.load(file)

            # Получаем части тела
            body_parts = data.get("body_parts", {})
            body_parts_max = data.get("body_parts_max", body_parts.copy())

            # Получаем экипировку
            equipment = data.get("equipment", {})

            return Heroi(
                Name=data["Name"],
                Hp=data["Hp"],
                Mana=data["Mana"],
                rasa=data["rasa"],
                Background=data["Background"],
                inventory=data.get("inventory", []),
                strength=data["strength"],
                agility=data["agility"],
                armor=data["armor"],
                level=data["level"],
                perception=data["perception"],
                Stamina=data["Stamina"],
                Endurance=data["Endurance"],
                Intelligence=data["Intelligence"],
                head=body_parts.get("head", 0),
                torso=body_parts.get("torso", 0),
                left_leg=body_parts.get("left_leg", 0),
                right_leg=body_parts.get("right_leg", 0),
                right_arm=body_parts.get("right_arm", 0),
                left_arm=body_parts.get("left_arm", 0),
                demage=data["demage"],
                skill1=data.get("skill1"),
                skill2=data.get("skill2"),
                skill3=data.get("skill3"),
                size=data["size"],
                helmet=item_from_dict(equipment.get("helmet")),
                armor_tors=item_from_dict(equipment.get("armor_tors")),
                boots=item_from_dict(equipment.get("boots")),
                weapon_1=item_from_dict(equipment.get("weapon_1")),
                weapon_2=item_from_dict(equipment.get("weapon_2")),
                oput=data["oput"],
                body_parts=body_parts,
                body_parts_max=body_parts_max
            )

    except FileNotFoundError:
        print("Файл с данными персонажа не найден.")
        return None
    except KeyError as e:
        print(f"Ошибка загрузки данных персонажа: отсутствует ключ {e}")
        return None
    except Exception as e:
        print(f"Произошла ошибка при загрузке персонажа: {e}")
        return None
    
def powusitel_yrown(goblin_1):
    with open("data_igrok.json", "r", encoding="utf-8") as file:
            data = json.load(file)

    

    equipment = data.get("equipment", {})
    stats_Heroi = {
            "strength":goblin_1.strength ,
            "agility":goblin_1.agility ,
            "perception":goblin_1.perception ,
            "Endurance":goblin_1.Endurance ,
            "Intelligence":goblin_1.Intelligence ,
            "point":1 
            
        }
    while True:
        izmenitel = input(
            "выбирите какой параметр хотите изменить \n"
            f" 1 - сила {stats_Heroi['strength']} \n"
            f" 2 - ловкость {stats_Heroi['agility']} \n"
            f" 3 - восприятие {stats_Heroi['perception']} \n"
            f" 4 - выносливость {stats_Heroi['Endurance']} \n"
            f" 5 - интеллект {stats_Heroi['Intelligence']} \n >"
        )

        if izmenitel not in ['1', '2', '3', '4', '5' , '6']:
            print("Неверный ввод.")
            continue

        if stats_Heroi["point"] <= 0:
            print("Нет свободных очков для распределения.")
            zakon_pers = "да"
            

        izmenitel = int(izmenitel)

        if izmenitel == 1:
            dobavitel = int(input(f"На сколько хотите увеличить силу, очков {stats_Heroi['point']}: "))
            stats_Heroi["strength"] += dobavitel
        elif izmenitel == 2:
            dobavitel = int(input(f"На сколько хотите увеличить ловкость, очков {stats_Heroi['point']}: "))
            stats_Heroi["agility"] += dobavitel
        elif izmenitel == 3:
            dobavitel = int(input(f"На сколько хотите увеличить восприятие, очков {stats_Heroi['point']}: "))
            stats_Heroi["perception"] += dobavitel
        elif izmenitel == 4:
            dobavitel = int(input(f"На сколько хотите увеличить выносливость, очков {stats_Heroi['point']}: "))
            stats_Heroi["Endurance"] += dobavitel
        elif izmenitel == 5:
            dobavitel = int(input(f"На сколько хотите увеличить интеллект, очков {stats_Heroi['point']}: "))
            stats_Heroi["Intelligence"] += dobavitel

        stats_Heroi["point"] -= dobavitel

        zakon_pers = input("Если хотите закончить распределение очков характеристик персонажа, скажите 'да': \n> ").lower()
        if zakon_pers == "да":
            
            base = (stats_Heroi["Endurance"] * stats_Heroi["strength"]) + (stats_Heroi["agility"] * stats_Heroi["Endurance"])
            head = base + 10 * stats_Heroi["Endurance"]
            torso = base + 25 * stats_Heroi["Endurance"]
            left_leg = right_leg = base + 15 * stats_Heroi["Endurance"]
            left_arm = right_arm = base + 16 * stats_Heroi["Endurance"]

            
            heroi_igr = Heroi(
                Name=goblin_1.Name,
                Hp=(head + torso + left_leg * 2 + left_arm * 2) // 2,
                Mana=stats_Heroi["Intelligence"] * 10,
                rasa=goblin_1.rasa,
                Background=goblin_1.Background,
                inventory=[],
                strength=stats_Heroi["strength"],
                agility=stats_Heroi["agility"],
                armor=0,
                level=goblin_1.level,
                perception=stats_Heroi["perception"],
                Stamina=stats_Heroi["Endurance"] * 10 + stats_Heroi["Endurance"] * stats_Heroi["strength"],
                Endurance=stats_Heroi["Endurance"],
                Intelligence=stats_Heroi["Intelligence"],
                head=head,
                torso=torso,
                left_leg=left_leg,
                right_leg=right_leg,
                right_arm=right_arm,
                left_arm=left_arm,
                demage=stats_Heroi["strength"] + stats_Heroi["agility"],
                skill1="дробящий",
                skill2="дробящий",
                skill3="дробящий",
                size=10,
                helmet=item_from_dict(equipment.get("helmet")),
                armor_tors=item_from_dict(equipment.get("armor_tors")),
                boots=item_from_dict(equipment.get("boots")),
                weapon_1=item_from_dict(equipment.get("weapon_1")),
                weapon_2=item_from_dict(equipment.get("weapon_2")),
                oput=0
            )

            # Добавим словари частей тела
            body_parts = {
                "head": head,
                "torso": torso,
                "left_leg": left_leg,
                "right_leg": right_leg,
                "right_arm": right_arm,
                "left_arm": left_arm
            }
            body_parts_max = body_parts.copy()

            # Сохраняем вместе с ними
            heroi_dict = heroi_igr.__dict__.copy()
            heroi_dict["body_parts"] = body_parts
            heroi_dict["body_parts_max"] = body_parts_max

            equipment = {
                "helmet": goblin_1.equipment.get("helmet").to_dict() if goblin_1.equipment.get("helmet") else None,
                "armor_tors": goblin_1.equipment.get("armor_tors").to_dict() if goblin_1.equipment.get("armor_tors") else None,
                "boots": goblin_1.equipment.get("boots").to_dict() if goblin_1.equipment.get("boots") else None,
                "weapon_1": goblin_1.equipment.get("weapon_1").to_dict() if goblin_1.equipment.get("weapon_1") else None,
                "weapon_2": goblin_1.equipment.get("weapon_2").to_dict() if goblin_1.equipment.get("weapon_2") else None,
            }
            heroi_dict["equipment"] = equipment


            for key in list(heroi_dict.keys()):
                if not isinstance(heroi_dict[key], (int, float, str, list, dict, bool, type(None))):
                    del heroi_dict[key]

            with open("data_igrok.json", "w", encoding="utf-8") as file:
                json.dump(heroi_dict, file, ensure_ascii=False, indent=4)
            if heroi_igr.level == 5:
                print("вам доступна бонусная атака: ")
                sleep(2)
            if heroi_igr.level == 3 : 
                if heroi_igr.Background == 1 :
                    ymenie_personag.append(lovkii_vupad)
                    print(f"получено умение: {lovkii_vupad.print_umenie()}")
                elif heroi_igr.Background == 2 :
                    ymenie_personag.append(aidovit)
                    print(f"получено умение: {aidovit.print_umenie()}")
                elif heroi_igr.Background == 3 :
                    ymenie_personag.append(grad_ydara)
                    print(f"получено умение: {grad_ydara.print_umenie()}")
                elif heroi_igr.Background == 4 :
                    ymenie_personag.append(lovkii_vupad)
                    print(f"получено умение: {lovkii_vupad.print_umenie()}")
                elif heroi_igr.Background == 5 :
                    ymenie_personag.append(kara_paladina)
                    print(f"получено умение: {kara_paladina.print_umenie()}")

            elif heroi_igr.level == 5 : 
                if heroi_igr.Background == 1 :
                    ymenie_personag.append(rwan_porez)
                    print(f"получено умение: {rwan_porez.print_umenie()}")
                elif heroi_igr.Background == 2 :
                    ymenie_personag.append(aidovit_kingal)
                    print(f"получено умение: {aidovit_kingal.print_umenie()}")
                elif heroi_igr.Background == 3 :
                    ymenie_personag.append(potok_cu)
                    print(f"получено умение: {potok_cu.print_umenie()}")
                elif heroi_igr.Background == 4 :
                    ymenie_personag.append(cokrushenie)
                    print(f"получено умение: {cokrushenie.print_umenie()}")
                elif heroi_igr.Background == 5 :
                    ymenie_personag.append(gromashaa_kara)
                    print(f"получено умение: {gromashaa_kara.print_umenie()}")

            elif heroi_igr.level == 10 : 
                if heroi_igr.Background == 1 :
                    ymenie_personag.append(ogn_vsplesk)
                    print(f"получено умение: {ogn_vsplesk.print_umenie()}")
                elif heroi_igr.Background == 2 :
                    ymenie_personag.append(aidovit_karabas_barabas)
                    print(f"получено умение: {aidovit_karabas_barabas.print_umenie()}")
                elif heroi_igr.Background == 3 :
                    ymenie_personag.append(ydar_serdce)
                    print(f"получено умение: {ydar_serdce.print_umenie()}")
                elif heroi_igr.Background == 4 :
                    ymenie_personag.append(gromadina)
                    print(f"получено умение: {gromadina.print_umenie()}")
                elif heroi_igr.Background == 5 :
                    ymenie_personag.append(ogn_kara)
                    print(f"получено умение: {ogn_kara.print_umenie()}")
                
            sleep(3)
            print("Персонаж успешно сохранён.")
            heroi_igr.reset_stats_to_base()

            for slot in ["helmet", "armor_tors", "boots", "weapon_1", "weapon_2"]:
                item = heroi_igr.equipment.get(slot)
                if item and hasattr(item, "apply_effect"):
                    item.apply_effect(heroi_igr)
            return heroi_igr

          
def item_from_dict(data):
    if not isinstance(data, dict):
        return None

    class_name = data.get("class")

    if class_name == "Weapon":
        return Weapon(
            name=data["name"],
            item_type=data["item_type"],
            slots_required=data["slots_required"],
            demage=data["demage"],
            skill1=data["skill1"],
            skill2=data["skill2"],
            skill3=data["skill3"],
            atribut1=data["atribut1"],
            atribut2=data["atribut2"],
            atribut3=data["atribut3"],
            atribut4=data["atribut4"],
            rarity=data["rarity"]
        )
    elif class_name == "Armor":
        return Armor(
            name=data["name"],
            item_type=data["item_type"],
            slot=data["slot"],
            armor_value=data["armor_value"],
            rarity=data["rarity"]
        )
    elif class_name == "Item":
        return Item(
            name=data["name"],
            item_type=data["item_type"],
            rarity=data["rarity"]
        )
    return None

def restore_equipment(equipment_data):
    restored = {}
    for slot, item in equipment_data.items():
        if item is None:
            restored[slot] = None
        elif item["class"] == "Weapon":
            restored[slot] = Weapon(
                name=item["name"],
                item_type=item["item_type"],
                slots_required=item["slots_required"],
                demage=item["demage"],
                skill1=item["skill1"],
                skill2=item["skill2"],
                skill3=item["skill3"],
                atribut1=item["atribut1"],
                atribut2=item["atribut2"],
                atribut3=item["atribut3"],
                atribut4=item["atribut4"],
                rarity=item["rarity"]
            )
        elif item["class"] == "Armor":
            restored[slot] = Armor(
                name=item["name"],
                item_type=item["item_type"],
                slot=item["slot"],
                armor_value=item["armor_value"],
                rarity=item["rarity"]
            )
    return restored

heroi_igr = load_heroi_from_json()