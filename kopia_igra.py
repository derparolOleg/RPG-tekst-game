import json
from random import *
from time import *
import copy




class Human():
    def __init__(self, Name , Hp, Mana, inventory, strength, agility, armor, level , perception):
        self.Name = Name
        self.Hp = Hp
        self.Mana = Mana
        self.inventory = inventory
        self.strength = strength
        self.agility = agility
        self.armor = armor
        self.level = level
        self.perception = perception

        


class Goblin(Human):
    def __init__(self, Name ,Hp, Mana,  inventory, strength, agility, armor , level, perception ,skill1, skill2, skill3 , demage , head , torso ,  left_leg , right_leg , right_arm , left_arm):
        super().__init__(Name , Hp, Mana,  inventory, strength, agility, armor, level , perception)
        self.skill1 = skill1
        self.skill2 = skill2
        self.skill3 = skill3
        self.demage = demage

        self.body_parts = {
            "head": head,
            "torso": torso,
            "left_leg": left_leg,
            "right_leg": right_leg,
            "right_arm": right_arm,
            "left_arm": left_arm
        }

    def item_print_goblin(self):
        inventory_info = ', '.join(item.item_print() for item in self.inventory)
        return f"{self.Name}| Инвентарь: [{inventory_info}]"
    
class Heroi:
    def __init__(self, Name, Hp, Mana, rasa, Background, inventory, strength, agility, armor, level, perception, Stamina, Endurance, Intelligence,
                 head, torso, left_leg, right_leg, right_arm, left_arm, demage, skill1, skill2, skill3, size,
                 helmet, armor_tors, boots, weapon_1, weapon_2 , oput):

        self.Name = Name
        self.Hp = Hp
        self.Mana = Mana
        self.rasa = rasa
        self.Background = Background
        self.inventory = inventory
        self.strength = strength
        self.agility = agility
        self.armor = armor
        self.level = level
        self.perception = perception
        self.Stamina = Stamina
        self.Endurance = Endurance
        self.Intelligence = Intelligence

        self.head = head
        self.torso = torso
        self.left_leg = left_leg
        self.right_leg = right_leg
        self.right_arm = right_arm
        self.left_arm = left_arm

        self.body_parts = {
            "head": self.head,
            "torso": self.torso,
            "left_leg": self.left_leg,
            "right_leg": self.right_leg,
            "right_arm": self.right_arm,
            "left_arm": self.left_arm
        }

        self.demage = demage
        self.skill1 = skill1
        self.skill2 = skill2
        self.skill3 = skill3
        self.size = size

        self.equipment = {
            "helmet": helmet,
            "armor_tors": armor_tors,
            "boots": boots,
            "weapon_1": weapon_1,
            "weapon_2": weapon_2
        }

        self.base_stats = {
            "demage": self.demage,
            "skill1": self.skill1,
            "skill2": self.skill2,
            "skill3": self.skill3,
            "strength": self.strength,
            "agility": self.agility,
            "perception": self.perception,
            "Intelligence": self.Intelligence
        }
        self.oput = oput
        self.update_armor()

    def get_item_by_name(self, name):
        for item in self.inventory:
            if isinstance(item, Item) and item.name.lower() == name.lower():
                return item
        return None

    def update_armor(self):
        total_armor = 0
        for part in ["helmet", "armor_tors", "boots"]:
            item = self.equipment.get(part)
            if item and hasattr(item, "armor_value"):
                total_armor += item.armor_value
        self.armor = total_armor

    def equip_item(self, item):
        if item not in self.inventory:
            print("Сначала добавьте предмет в инвентарь.")
            return False

        if item.item_type == "броня":
            if self.equipment[item.slot] is None:
                self.equipment[item.slot] = item
                self._remove_from_inventory(item)
                self.update_armor()
                return True

        elif item.item_type == "оружие":
            if item.slots_required == 2:
                if self.equipment["weapon_1"] is None and self.equipment["weapon_2"] is None:
                    self.equipment["weapon_1"] = item
                    self.equipment["weapon_2"] = item
                    self._remove_from_inventory(item)

                    self.demage = item.demage
                    self.skill1 = item.skill1
                    self.skill2 = item.skill2
                    self.skill3 = item.skill3

                    self.strength += item.atribut1 if isinstance(item.atribut1, int) else 0
                    self.agility += item.atribut2 if isinstance(item.atribut2, int) else 0
                    self.perception += item.atribut3 if isinstance(item.atribut3, int) else 0
                    self.Intelligence += item.atribut4 if isinstance(item.atribut4, int) else 0
                    return True

            elif item.slots_required == 1:
                if self.equipment["weapon_1"] is None:
                    self.equipment["weapon_1"] = item
                    self._remove_from_inventory(item)
                elif self.equipment["weapon_2"] is None:
                    self.equipment["weapon_2"] = item
                    self._remove_from_inventory(item)
                else:
                    print("Обе руки уже заняты оружием!")
                    return False

                # Складываем урон
                self.demage += item.demage

                # Уникальные скиллы (без дубликатов)
                skills = set()
                for s in [self.skill1, self.skill2, self.skill3]:
                    if s and s != "None":
                        skills.add(s)

                for s in [item.skill1, item.skill2, item.skill3]:
                    if s and s != "None":
                        skills.add(s)

                # Обновляем скиллы
                skills = list(skills)
                self.skill1 = skills[0] if len(skills) > 0 else None
                self.skill2 = skills[1] if len(skills) > 1 else None
                self.skill3 = skills[2] if len(skills) > 2 else None

                # Атрибуты
                self.strength += item.atribut1 if isinstance(item.atribut1, int) else 0
                self.agility += item.atribut2 if isinstance(item.atribut2, int) else 0
                self.perception += item.atribut3 if isinstance(item.atribut3, int) else 0
                self.Intelligence += item.atribut4 if isinstance(item.atribut4, int) else 0

                return True

        return False

    def _remove_from_inventory(self, item):
        if item in self.inventory:
            self.inventory.remove(item)
            return True
        else:
            print("Предмет не найден в инвентаре!")
            return False

    def equipment_print(self):
        result = []
        for slot, item in self.equipment.items():
            if item:
                result.append(f"{slot}: {item.item_print()}")
            else:
                result.append(f"{slot}: [ ]")
        return "\n".join(result)

    def unequip_item(self, slot):
        if slot not in self.equipment:
            print("Нет такого слота.")
            return False

        item = self.equipment[slot]
        if item is None:
            print("В слоте ничего нет.")
            return False

        if item.item_type == "оружие":
            # Снимаем предмет
            if slot.startswith("weapon") and item.slots_required == 2:
                self.equipment["weapon_1"] = None
                self.equipment["weapon_2"] = None
            else:
                self.equipment[slot] = None

            # Пересчитываем урон и типы урона от оставшегося оружия
            total_damage = 0
            skill_set = set()
            for wslot in ["weapon_1", "weapon_2"]:
                weapon = self.equipment.get(wslot)
                if weapon and isinstance(weapon, Weapon):
                    total_damage += weapon.demage
                    for sk in [weapon.skill1, weapon.skill2, weapon.skill3]:
                        if sk and sk != "None":
                            skill_set.add(sk)

            # Если ничего не осталось — возвращаем базовые значения
            if total_damage == 0:
                self.demage = self.base_stats["demage"]
                self.skill1 = self.base_stats["skill1"]
                self.skill2 = self.base_stats["skill2"]
                self.skill3 = self.base_stats["skill3"]
            else:
                self.demage = total_damage
                skills = list(skill_set)
                self.skill1 = skills[0] if len(skills) > 0 else None
                self.skill2 = skills[1] if len(skills) > 1 else None
                self.skill3 = skills[2] if len(skills) > 2 else None

        elif item.item_type == "броня":
            self.equipment[slot] = None
            self.update_armor()

        return self.add_item(item)

    def item_heroi_print(self):
        result = []
        for item in self.inventory:
            if item is None:
                result.append("[ ]")
            else:
                if hasattr(item, "item_print"):
                    result.append(item.item_print())
                else:
                    result.append(str(item))
        return "  ".join(result)

    def add_item(self, item):
        if len(self.inventory) < 20:
            self.inventory.append(item)
            return True
        else:
            print("Инвентарь полон!")
            return False

    def delete_item(self, index):
        if 0 <= index < len(self.inventory):
            self.inventory[index] = None


class Item:
    def __init__(self, name, item_type, rarity):
        self.name = name
        self.item_type = item_type
        self.rarity = rarity


class Weapon(Item):
    def __init__(self, name, item_type, slots_required, demage, skill1, skill2, skill3, atribut1, atribut2, atribut3, atribut4, rarity):
        super().__init__(name, item_type, rarity)
        self.slots_required = slots_required
        self.demage = demage
        self.skill1 = skill1
        self.skill2 = skill2
        self.skill3 = skill3
        self.atribut1 = atribut1
        self.atribut2 = atribut2
        self.atribut3 = atribut3
        self.atribut4 = atribut4

    def item_print(self):
        return f"[{self.name}:{self.item_type}|место: {self.slots_required}]"


class Armor(Item):
    def __init__(self, name, item_type, slot, armor_value, rarity):
        super().__init__(name, item_type, rarity)
        self.slot = slot
        self.armor_value = armor_value

    def item_print(self):
        return f"[{self.name}:{self.item_type}|слот: {self.slot}]"
     

def powusitel_yrown(goblin_1):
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

            
            Heroi_igrok = Heroi(
                Name=goblin_1.Name,
                Hp=(head + torso + left_leg * 2 + left_arm * 2) // 2,
                Mana=stats_Heroi["Intelligence"] * 10,
                rasa=goblin_1.rasa,
                Background=goblin_1.Background,
                inventory=[],
                strength=stats_Heroi["strength"],
                agility=stats_Heroi["agility"],
                armor= 0,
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
                demage=stats_Heroi["strength"] + stats_Heroi["agility"] , 
                skill1="дробящий",  
                skill2="дробящий",  
                skill3="дробящий" , 
                size=10 ,
                helmet= None,
                armor_tors= None,
                boots= None,
                weapon_1= None,
                weapon_2= None , 
                oput = 0             
            )

            with open("data_igrok.json", "w", encoding="utf-8") as file:
                json.dump(Heroi_igrok.__dict__, file, ensure_ascii=False, indent=4)

            print("Персонаж успешно сохранён.")
            return Heroi_igrok
            break
    
def Character_Creation_Menu():
    rasa_Heroi = int(input("выберите расу героя из предоставленныйх: \n 1 - гоблин  \n 2 - хобгоблин \n 3 - теневой гоблин \n 4 - пешерный гоблин  \n  >"))
    сhoose_a_Background = int(input("выберите предысторию: \n 1 - гоблин попрошайка  \n 2 - странствуюший гоблин \n 3 - гоблин задира \n 4 - гоблин торговец \n 5 - гоблин вождь \n 6 - посланец орды \n >"))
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
        stats_Heroi["perception"] -= 1
        stats_Heroi["Endurance"] += 2
        stats_Heroi["armor"] += 5
        

    if сhoose_a_Background == 1 :
        stats_Heroi["agility"] += 1    
    elif сhoose_a_Background == 2 :
        stats_Heroi["perception"] += 1
    elif сhoose_a_Background == 3 :
        stats_Heroi["strength"] += 1
    elif сhoose_a_Background == 4 :
        stats_Heroi["Intelligence"] += 1
    elif сhoose_a_Background == 5 :
        stats_Heroi["Intelligence"] += 1
        stats_Heroi["strength"] += 1
    elif сhoose_a_Background == 6 :
        stats_Heroi["Endurance"] += 1
        stats_Heroi["agility"] += 1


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

            
            Heroi_igrok = Heroi(
                Name=name_Heroi,
                Hp=(head + torso + left_leg * 2 + left_arm * 2) // 2,
                Mana=stats_Heroi["Intelligence"] * 10,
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
                demage=stats_Heroi["strength"] + stats_Heroi["agility"] , 
                skill1="дробящий",  
                skill2="дробящий",  
                skill3="дробящий" , 
                size=10 ,
                helmet= None,
                armor_tors= None,
                boots= None,
                weapon_1= None,
                weapon_2= None , 
                oput = 0             
            )

            with open("data_igrok.json", "w", encoding="utf-8") as file:
                json.dump(Heroi_igrok.__dict__, file, ensure_ascii=False, indent=4)

            print("Персонаж успешно создан и сохранён.")
            return Heroi_igrok
def load_heroi_from_json( ):
    try:
        with open("data_igrok.json", "r", encoding="utf-8") as file:
            data = json.load(file)

            # Защита от отсутствующих вложенных ключей
            body_parts = data.get("body_parts", {})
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
                skill1=data.get("skill1") if isinstance(data.get("skill1"), str) else (data.get("skill1")[0] if data.get("skill1") else "дробящий"),
                skill2=data.get("skill2") if isinstance(data.get("skill2"), str) else (data.get("skill2")[0] if data.get("skill2") else "дробящий"),
                skill3=data.get("skill3") if isinstance(data.get("skill3"), str) else (data.get("skill3")[0] if data.get("skill3") else "дробящий"),
                size=data["size"],
                helmet=equipment.get("helmet"),
                armor_tors=equipment.get("armor_tors"),
                boots=equipment.get("boots"),
                weapon_1=equipment.get("weapon_1"),
                weapon_2=equipment.get("weapon_2"),
                oput=data["oput"]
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


def fight_ydar_1goblina(goblin_1_ataker, goblin_2_defendor ,  mob_hp_parts2_gob_2):
    global input_stoiki
    print(f"атакует:{goblin_1_ataker.Name}") 
    print("-------------------------------------------------------------------------")
    sleep(1)
    #------------урон расчет1------------------------------------------------
    random_modifiket_damage = (goblin_1_ataker.strength + goblin_1_ataker.agility) / 5 + (goblin_1_ataker.demage / 2) # минемальный показатель урона
    random_modifiket_damage_ful = goblin_1_ataker.demage + ((goblin_1_ataker.strength + goblin_1_ataker.agility) / 2) # максемальный показатель урона
    damage_ataker = goblin_1_ataker.demage + randint(int(random_modifiket_damage), int(random_modifiket_damage_ful)) +  randint(goblin_1_ataker.agility , (goblin_1_ataker.strength + goblin_1_ataker.agility))  # итоговый урон
    #------------урон расчет2-------------------------------------------------
    if input_stoiki == 3:
        damage_ataker = round(damage_ataker / 100 * 55)


    if randint(1 , 21) >= 20 : # криты
        damage_ataker += random_modifiket_damage
        print(f"Kрит: {damage_ataker}")


    if goblin_1_ataker.body_parts["right_arm"] <= 0 or goblin_1_ataker.body_parts["left_arm"] <= 0: # отсутствме рук урон снижен
        damage_ster = damage_ataker
        damage_ataker /= 2
        print(f"{goblin_1_ataker.Name} ранен урон снижен:{damage_ataker} , исходный урон:{damage_ster}"  )
    #------------вывидение шансов попадания-------------------------------------------------

    defendor_agility2 = randint(7 , 10) + goblin_2_defendor.agility + goblin_2_defendor.level
    successful_rolls = 0
    spisok_shansov_popad = [15 , 21 , 18 , 18 , 17 , 17]
    spisok_prcent_popad = []

    for max_roll in spisok_shansov_popad:
        successful_rolls = 0
        total_rolls = max_roll  

        for roll in range(1, max_roll + 1):
            if roll + goblin_1_ataker.agility + goblin_1_ataker.level >= defendor_agility2:
                successful_rolls += 1

        shans_popadania = successful_rolls / total_rolls * 100
        spisok_prcent_popad.append(shans_popadania)
   

    skill = choice([goblin_1_ataker.skill1, goblin_1_ataker.skill2, goblin_1_ataker.skill3]) # выбор типа атаки

    part_choice = input(
            f"урон: {damage_ataker} |Выберите конечность для атаки:\n"
            f" 1 - голова {round(spisok_prcent_popad[0], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 0.9, 1)}\n"
            f" 2 - торс {round(spisok_prcent_popad[1], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.6, 1)}\n"
            f" 3 - левая рука {round(spisok_prcent_popad[2], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.1, 1)}\n"
            f" 4 - правая рука {round(spisok_prcent_popad[3], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.1, 1)}\n"
            f" 5 - левая нога {round(spisok_prcent_popad[4], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.2, 1)}\n"
            f" 6 - правая нога {round(spisok_prcent_popad[5], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.2, 1)}\n"
            f"> "
        ) 
    #------------расчет шансов попадания-------------------------------------------------       
    if part_choice == "1":
        part = "head"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"выбрано:|{ataker_agility1}|")
            else:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"выбрано:|{ataker_agility1}|")
        else:   
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 0.9

    elif part_choice == "2":
        part = "torso"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"выбрано:|{ataker_agility1}|")
            else:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"выбрано:|{ataker_agility1}|")
        else:   
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.6

    elif part_choice == "3":
        part = "left_arm"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"выбрано:|{ataker_agility1}|")
            else:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"выбрано:|{ataker_agility1}|")
        else:   
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.1

    elif part_choice == "4":
        part = "right_arm"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"выбрано:|{ataker_agility1}|")
            else:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"выбрано:|{ataker_agility1}|")
        else:   
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.1

    elif part_choice == "5":
        part = "left_leg"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"выбрано:|{ataker_agility1}|")
            else:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"выбрано:|{ataker_agility1}|")
        else:   
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.2

    elif part_choice == "6":
        part = "right_leg"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"выбрано:|{ataker_agility1}|")
            else:
                print(f"атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"выбрано:|{ataker_agility1}|")
        else:   
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.2


    #------------расчет типов урона-------------------------------------------------

    print(f"урон: {damage_ataker} , тип урона: {skill} , цель: {part}")   
    sleep(1)

    if skill == "колющий":
        armor_block = armor_block_1 * 0.8
    elif skill == "режущий":
        armor_block = armor_block_1
    elif skill == "дробящий":
        armor_block = armor_block_1 * 0.5
    elif skill == "огненный":
        armor_block = armor_block_1 * 0.3
    elif skill == "пронзающий":
        armor_block = armor_block_1 * 0.7
    elif skill == "разрывающий":
        armor_block = armor_block_1 * 0.9
    elif skill == "колюще-дробящий":
        armor_block = armor_block_1 * 0.65
    elif skill == "режущий-дробящий":
        armor_block = armor_block_1 * 0.75
    elif skill == "режущий огненный":
        armor_block = armor_block_1 * 0.4
    elif skill == "колющий огненный":
        armor_block = armor_block_1 * 0.35
    elif skill == "режущий-дробящий огненный":
        armor_block = armor_block_1 * 0.25
    elif skill == "кусающий":
        armor_block = armor_block_1 * 0.6
    elif skill == "когти":
        armor_block = armor_block_1 * 0.7
    elif skill == "блок":
        armor_block = armor_block_1 * 0.7
    else:
        print("урон не известен")
        armor_block = armor_block_1

    #------------нанесение урона-------------------------------------------------
    
    if ataker_agility1 >= defendor_agility2:
        print(f"попадание {goblin_1_ataker.Name}:{ataker_agility1} , {goblin_2_defendor.Name}:{defendor_agility2}")
        real_damage = max(damage_ataker - armor_block, 0)
        goblin_2_defendor.Hp = max(goblin_2_defendor.Hp - round(real_damage, 0), 0)
        goblin_2_defendor.body_parts[part] = max(goblin_2_defendor.body_parts[part] - round(real_damage, 0), 0)
        print(f"урон по здоровью: {real_damage}")
        print(f"текущее здоровье {goblin_2_defendor.Name}: {goblin_2_defendor.Hp} , {part}: {goblin_2_defendor.body_parts[part]}/{mob_hp_parts2_gob_2[part]}")
    else:
        print(f"промах {goblin_1_ataker.Name}:{ataker_agility1} , {goblin_2_defendor.Name}:{defendor_agility2}")
    print("====================== Ход закончен ======================")
    sleep(2)

def fight_ydar_2goblina(goblin_1_defendor, goblin_2_ataker ,mob_hp_parts1_gob_1 ,):
    global input_stoiki
    print(f"Атакует {goblin_2_ataker.Name}")
    print("-------------------------------------------------------------------------")
    sleep(1)

    #------------урон расчет1-------------------------------------------------
    random_modifiket_damage = (goblin_2_ataker.strength + goblin_2_ataker.agility ) / 5 + (goblin_2_ataker.demage / 2) # минемальный показатель урона
    random_modifiket_damage_ful = goblin_2_ataker.demage + ((goblin_2_ataker.strength + goblin_2_ataker.agility) / 2) # максемальный показатель урона
    damage_ataker = goblin_2_ataker.demage + randint(int(random_modifiket_damage), int(random_modifiket_damage_ful)) + (randint(goblin_2_ataker.agility , (goblin_2_ataker.strength + goblin_2_ataker.agility ))) # итоговый урон
    #------------урон расчет2-------------------------------------------------

    if randint(1, 21) >= 20: # крит
        damage_ataker += random_modifiket_damage
        print(f"Kрит: {damage_ataker}")
    
    if goblin_2_ataker.body_parts["right_arm"] <= 0 or goblin_2_ataker.body_parts["left_arm"] <= 0:
        damage_start = damage_ataker
        damage_ataker /= 2
        print(f"{goblin_2_ataker.Name} ранен, урон снижен: {damage_ataker}, исходный урон: {damage_start}")

    skill = choice([goblin_2_ataker.skill1, goblin_2_ataker.skill2, goblin_2_ataker.skill3])
    part = choice(list(goblin_1_defendor.body_parts.keys()))
    print(f"Урон: {damage_ataker}, тип урона: {skill}, цель: {part}")
  
    #------------тип урона-------------------------------------------------

    if skill == "колющий":
        armor_block = goblin_1_defendor.armor * 0.8
    elif skill == "режущий":
        armor_block = goblin_1_defendor.armor * 1.0
    elif skill == "дробящий":
        armor_block = goblin_1_defendor.armor * 0.5
    elif skill == "огненный":
        armor_block = goblin_1_defendor.armor * 0.3
    elif skill == "пронзающий":
        armor_block = goblin_1_defendor.armor * 0.7
    elif skill == "разрывающий":
        armor_block = goblin_1_defendor.armor * 0.9
    elif skill == "колюще-дробящий":
        armor_block = goblin_1_defendor.armor * 0.65
    elif skill == "режущий-дробящий":
        armor_block = goblin_1_defendor.armor * 0.75
    elif skill == "режущий огненный":
        armor_block = goblin_1_defendor.armor * 0.4
    elif skill == "колющий огненный":
        armor_block = goblin_1_defendor.armor * 0.35
    elif skill == "режущий-дробящий огненный":
        armor_block = goblin_1_defendor.armor * 0.25
    elif skill == "кусающий":
        armor_block = goblin_1_defendor.armor * 0.6
    elif skill == "когти":
        armor_block = goblin_1_defendor.armor * 0.7
    elif skill == "блок":
        armor_block = goblin_1_defendor.armor * 0.7
    else:
        armor_block = goblin_1_defendor.armor 

    #------------просчет ловкости-------------------------------------------------
    if input_stoiki == 2:
        armor_block = armor_block + goblin_1_defendor.agility 
        defendor_agility2 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        defendor_agility1 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        if defendor_agility2 >= defendor_agility1:
            print(f"помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"выбрано:{defendor_agility2}")
        else:
            print(f"помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"выбрано:{defendor_agility1}")
            defendor_agility2 = defendor_agility1

    if input_stoiki == 3:
        defendor_agility2 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        defendor_agility1 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        if defendor_agility2 >= defendor_agility1:
            print(f"помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"выбрано:{defendor_agility2}")
        else:
            print(f"помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"выбрано:{defendor_agility1}")
            defendor_agility2 = defendor_agility1
    else:
        defendor_agility2 = randint(5, 20) + goblin_1_defendor.agility + goblin_1_defendor.level

    ataker_agility1 = randint(1, 20) + goblin_2_ataker.agility + goblin_2_ataker.level

    #------------вывод расчет урона -------------------------------------------------
    if ataker_agility1 >= defendor_agility2:
        real_damage = max(damage_ataker - armor_block, 0)
        goblin_1_defendor.Hp = max(goblin_1_defendor.Hp - round(real_damage), 0)
        goblin_1_defendor.body_parts[part] = max(goblin_1_defendor.body_parts[part] - round(real_damage), 0)
        print(f"Урон по здоровью: {real_damage}")
        print(f"Текущее здоровье {goblin_1_defendor.Name}: {goblin_1_defendor.Hp}, {part}: {goblin_1_defendor.body_parts[part]}/{mob_hp_parts1_gob_1[part]}")
    else:
        print(f"Промах {goblin_2_ataker.Name}: {ataker_agility1} : {goblin_1_defendor.Name}: {defendor_agility2}")

    print("====================== Ход закончен ======================")
    sleep(2)

def is_alive(goblin):
    return goblin.Hp > 0 and goblin.body_parts["head"] > 0 and goblin.body_parts["torso"] > 0

def scukl_fight(team_1, team_2):
    global control_player, input_stoiki
    control_player = input("взять управление на себя:'да' ")

    mob_hp_parts_all = {g: g.body_parts.copy() for g in team_1 + team_2}
    input_stoiki = 1

    while True:
        print("======================= Новый раунд =============================")
        sleep(1)

        # Удаление мертвых
        team_1 = [g for g in team_1 if is_alive(g)]
        team_2 = [g for g in team_2 if is_alive(g)]

        if not team_1:
            print("Все бойцы из команды 1 пали! Победа команды 2!")
            break
        if not team_2:
            print("Все бойцы из команды 2 пали! Победа команды 1!")
            break

        # Вывод состава
        print("\nСостав команды 1:")
        for g in team_1:
            print(f" - {g.Name}")
        print("Состав команды 2:")
        for g in team_2:
            print(f" - {g.Name}")

        # Инициатива
        perception_team1 = randint(1, 6)
        perception_team2 = randint(1, 6)

        if perception_team1 >= perception_team2:
            print("------------------------------------------------------------------------------------------")
            print(f"Команда игрока ходит первой (инициатива: {perception_team1} vs {perception_team2})")
            print("------------------------------------------------------------------------------------------")
            sleep(2)
########################################################################################## команда игрока ход
            for attacker in team_1: # удар игрока
                if attacker == heroi_igr:
                    print("\nВыберите цель для атаки:")
                    for idx, enemy in enumerate(team_2):
                        print(f"{idx + 1}: {enemy.Name}")

                    defender = None
                    try:
                        user_input = input("> ").strip()
                        if user_input.isdigit():
                            idx = int(user_input) - 1
                            if 0 <= idx < len(team_2):
                                defender = team_2[idx]
                            else:
                                print("Неверный номер цели.")
                        else:
                            for e in team_2:
                                if e.Name.lower() == user_input.lower():
                                    defender = e
                                    break
                            if defender is None:
                                print("Цель не найдена по имени.")

                    except Exception as e:
                        print(f"Неверный ввод, ход пропущен ({type(e)}).")

                    if defender:
                        input_stoiki = int(input("Выберите стойку:\n1 - атакующая\n2 - защитная\n3 - подготовка к атаке \n > "))
                        print(f"DEBUG: Атакующий: {attacker.Name}, Защитник: {defender.Name}")
                        if attacker.agility >= 10:
                            fight_ydar_1goblina(attacker, defender, mob_hp_parts_all[defender])
                            fight_ydar_1goblina(attacker, defender, mob_hp_parts_all[defender])
                        else:
                            fight_ydar_1goblina(attacker, defender, mob_hp_parts_all[defender])
                else:  # удар союзника
                    print(f"Ходит союзник: {attacker.Name}")
                    sleep(1)

                    if control_player:
                        # Управляем союзником вручную
                        print("Выберите цель для союзника:")
                        for idx, enemy in enumerate(team_2):
                            print(f"{idx + 1}: {enemy.Name}")
                        defender = None
                        try:
                            user_input = input("> ").strip()
                            if user_input.isdigit():
                                idx = int(user_input) - 1
                                if 0 <= idx < len(team_2):
                                    defender = team_2[idx]
                                else:
                                    print("Неверный номер цели.")
                            else:
                                for e in team_2:
                                    if e.Name.lower() == user_input.lower():
                                        defender = e
                                        break
                            if defender is None:
                                print("Цель не найдена по имени.")
                            else:
                                if attacker.agility >= 10:
                                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                                else:
                                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                        except Exception as e:
                            print(f"Неверный ввод, ход пропущен ({type(e)}).")

                    else:
                        # Авто-атака союзника
                        defender = choice(team_2)
                        if attacker.agility >= 10:
                            fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                            fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                        else:
                            fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
            print("======================= ход групы закончен =============================")
            sleep(1)

            for attacker in team_2: # атака противника ответка
                print("атакует противник")
                sleep(1)
                defender = choice(team_1)
                if attacker.agility >= 10:
                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                else:
                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
            print("======================= ход групы закончен =============================")
            sleep(1)

        else: # ходит противник #############################################################################################################################
            print("------------------------------------------------------------------------------------------")
            print(f"Команда противника ходит первой (инициатива: {perception_team2} vs {perception_team1})")
            print("------------------------------------------------------------------------------------------")
            sleep(2)
            # удар 2 команды противника
            for attacker in team_2:
                print("атакует противник")
                sleep(1)
                defender = choice(team_1)
                if attacker.agility >= 10:
                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                else:
                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
            print("======================= ход групы закончен =============================")
            sleep(1)
           
            for attacker in team_1: # ответка от нас
                if attacker == heroi_igr:
                    print("\nВыберите цель для атаки:")
                    for idx, enemy in enumerate(team_2):
                        print(f"{idx + 1}: {enemy.Name}")

                    defender = None
                    try:
                        user_input = input("> ").strip()
                        if user_input.isdigit():
                            idx = int(user_input) - 1
                            if 0 <= idx < len(team_2):
                                defender = team_2[idx]
                            else:
                                print("Неверный номер цели.")
                        else:
                            for e in team_2:
                                if e.Name.lower() == user_input.lower():
                                    defender = e
                                    break
                            if defender is None:
                                print("Цель не найдена по имени.")

                        if defender:
                            input_stoiki = int(input("Выберите стойку:\n1 - атакующая\n2 - защитная\n3 - подготовка к атаке \n > "))
                            print(f"DEBUG: Атакующий: {attacker.Name}, Защитник: {defender.Name}")
                            if attacker.agility >= 10:
                                fight_ydar_1goblina(attacker, defender, mob_hp_parts_all[defender])
                                fight_ydar_1goblina(attacker, defender, mob_hp_parts_all[defender])
                            else:
                                fight_ydar_1goblina(attacker, defender, mob_hp_parts_all[defender])

                    except Exception as e:
                        print(f"Неверный ввод, ход пропущен ({type(e)}).")
                else:  # удар союзника
                    print(f"Ходит союзник: {attacker.Name}")
                    sleep(1)

                    if control_player:
                        # Управляем союзником вручную
                        print("Выберите цель для союзника:")
                        for idx, enemy in enumerate(team_2):
                            print(f"{idx + 1}: {enemy.Name}")
                        defender = None
                        try:
                            user_input = input("> ").strip()
                            if user_input.isdigit():
                                idx = int(user_input) - 1
                                if 0 <= idx < len(team_2):
                                    defender = team_2[idx]
                                else:
                                    print("Неверный номер цели.")
                            else:
                                for e in team_2:
                                    if e.Name.lower() == user_input.lower():
                                        defender = e
                                        break
                            if defender is None:
                                print("Цель не найдена по имени.")
                            else:
                                if attacker.agility >= 10:
                                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                                else:
                                    fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                        except Exception as e:
                            print(f"Неверный ввод, ход пропущен ({type(e)}).")

                    else:
                        # Авто-атака союзника
                        defender = choice(team_2)
                        if attacker.agility >= 10:
                            fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                            fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
                        else:
                            fight_ydar_2goblina(defender, attacker, mob_hp_parts_all[defender])
            print("======================= ход групы закончен =============================")
            sleep(1)
###################################################################################### команда противника

        # Отображение здоровья
        print("\nЗдоровье команд:")
        max_len = max(len(team_1), len(team_2))
        for i in range(max_len):
            line = ""
            if i < len(team_1):
                g = team_1[i]
                bp = g.body_parts
                line += f"{g.Name:<12} | HP: {g.Hp:<3} | Head: {bp['head']} Torso: {bp['torso']}"
            else:
                line += " " * 45

            line += "  ||  "

            if i < len(team_2):
                g = team_2[i]
                bp = g.body_parts
                line += f"{g.Name:<12} | HP: {g.Hp:<3} | Head: {bp['head']} Torso: {bp['torso']}"

            print(line)

        sleep(2)

  

goblin2 = Goblin(
    Name = "горанди",
    Hp=215,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=3,   
    armor=3,  
    level=1,
    perception = 2 , 
    skill1="колющий",  
    skill2="режущий",  
    skill3="дробящий", 
    demage=14 ,
    head=     35, 
    torso=    70, 
    left_leg= 40, 
    right_leg=40, 
    right_arm=45, 
    left_arm= 45
)

goblin3 = Goblin(
    Name = "сармочело",
    Hp=150,
    Mana=0,
    inventory=[],
    strength=3, 
    agility=2,   
    armor=5,  
    level=3,
    perception = 2 , 
    skill1="дробящий",  
    skill2="режущий",  
    skill3="дробящий", 
    demage=5 ,
    head=     55, 
    torso=    80, 
    left_leg= 60, 
    right_leg=60, 
    right_arm=65, 
    left_arm= 65
)


goblin4 = Goblin(
    Name = "харитон",
    Hp=300,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=5,   
    armor=15,  
    level=3,
    perception = 2 , 
    skill1="дробящий",  
    skill2="колющий",  
    skill3="дробящий", 
    demage=18 ,
    head=     65, 
    torso=    90, 
    left_leg= 60, 
    right_leg=60, 
    right_arm=65, 
    left_arm= 65
)

goblin5 = Goblin(
    Name = "сатиску",
    Hp=125,
    Mana=0,
    inventory=[],
    strength=2, 
    agility=3,   
    armor=4,  
    level=1,
    perception = 2 , 
    skill1="дробящий",  
    skill2="колющий",  
    skill3="дробящий", 
    demage=7 ,
    head=     65, 
    torso=    90, 
    left_leg= 60, 
    right_leg=60, 
    right_arm=65, 
    left_arm= 65
)

goblin6 =  Goblin(
    Name = "гаргин",
    Hp = 200,
    Mana=0,
    inventory=[],
    strength=9, 
    agility=1,   
    armor=7,  
    level=2,
    perception = 1 , 
    skill1="дробящий",  
    skill2="дробящий",  
    skill3="дробящий", 
    demage=11 ,
    head=     75, 
    torso=    110, 
    left_leg= 45, 
    right_leg=60, 
    right_arm=70, 
    left_arm= 70
)

goblin7 = Goblin(
    Name = "саиндиль",
    Hp = 95,
    Mana=0,
    inventory=[],
    strength=3, 
    agility=7,   
    armor=11,  
    level=4,
    perception = 1 , 
    skill1="колющий",  
    skill2="колющий",  
    skill3="пронзающий", 
    demage=19 ,
    head=     55, 
    torso=    90, 
    left_leg= 45, 
    right_leg=60, 
    right_arm=65, 
    left_arm= 65
)

barmotun = Goblin(
    Name = "бармотун",
    Hp = 225,
    Mana=0,
    inventory=[],
    strength=9, 
    agility=10,   
    armor=31,  
    level=6,
    perception = 5 , 
    skill1="режущий-дробящий",  
    skill2="разрывающий",  
    skill3="пронзающий", 
    demage=27 ,
    head=     85, 
    torso=    120, 
    left_leg= 75, 
    right_leg=75, 
    right_arm=80, 
    left_arm= 80
)

klavii = Goblin(
    Name = "клавий",
    Hp = 200,
    Mana=0,
    inventory=[],
    strength=8, 
    agility=6,   
    armor=21,  
    level=5,
    perception = 4 , 
    skill1="режущий",  
    skill2="колющий",  
    skill3="пронзающий", 
    demage=22 ,
    head=     85, 
    torso=    110, 
    left_leg= 75, 
    right_leg=75, 
    right_arm=80, 
    left_arm= 80
)

garra = Goblin(
    Name = "гарра",
    Hp = 275,
    Mana=0,
    inventory=[],
    strength=8, 
    agility=10,   
    armor=27,  
    level=7,
    perception = 7 , 
    skill1="режущий",  
    skill2="колющий",  
    skill3="колющий-огненный", 
    demage=34 ,
    head=     95, 
    torso=    115, 
    left_leg= 75, 
    right_leg=75, 
    right_arm=80, 
    left_arm= 80
    )

krisa1 = Goblin(
    Name = "крыса1",
    Hp = 35,
    Mana=0,
    inventory=[],
    strength=2, 
    agility=3,   
    armor=3,  
    level=1,
    perception = 1 , 
    skill1="кусающий",  
    skill2="кусающий",  
    skill3="когти", 
    demage=5 ,
    head=     20, 
    torso=    30, 
    left_leg= 15, 
    right_leg=15, 
    right_arm=15, 
    left_arm= 15
    )
krisa2 = Goblin(
    Name = "крыса2",
    Hp = 35,
    Mana=0,
    inventory=[],
    strength=2, 
    agility=3,   
    armor=3,  
    level=1,
    perception = 1 , 
    skill1="кусающий",  
    skill2="кусающий",  
    skill3="когти", 
    demage=5 ,
    head=     20, 
    torso=    30, 
    left_leg= 15, 
    right_leg=15, 
    right_arm=15, 
    left_arm= 15
    )
krisa3 = Goblin(
    Name = "крыса3",
    Hp = 35,
    Mana=0,
    inventory=[],
    strength=2, 
    agility=3,   
    armor=3,  
    level=1,
    perception = 1 , 
    skill1="кусающий",  
    skill2="кусающий",  
    skill3="когти", 
    demage=5 ,
    head=     20, 
    torso=    30, 
    left_leg= 15, 
    right_leg=15, 
    right_arm=15, 
    left_arm= 15
    )
krisa4 = Goblin(
    Name = "крыса4",
    Hp = 35,
    Mana=0,
    inventory=[],
    strength=2, 
    agility=3,   
    armor=3,  
    level=1,
    perception = 1 , 
    skill1="кусающий",  
    skill2="кусающий",  
    skill3="когти", 
    demage=5 ,
    head=     20, 
    torso=    30, 
    left_leg= 15, 
    right_leg=15, 
    right_arm=15, 
    left_arm= 15
    )
krisa5 = Goblin(
    Name = "крыса5",
    Hp = 35,
    Mana=0,
    inventory=[],
    strength=2, 
    agility=3,   
    armor=3,  
    level=1,
    perception = 1 , 
    skill1="кусающий",  
    skill2="кусающий",  
    skill3="когти", 
    demage=5 ,
    head=     20, 
    torso=    30, 
    left_leg= 15, 
    right_leg=15, 
    right_arm=15, 
    left_arm= 15
    )

krisamytant = Goblin(
    Name = "крыса мутант",
    Hp = 350,
    Mana=0,
    inventory=[],
    strength=5, 
    agility=5,   
    armor=15,  
    level=5,
    perception = 3 , 
    skill1="кусающий",  
    skill2="кусающий",  
    skill3="когти", 
    demage=15 ,
    head=     110, 
    torso=    160, 
    left_leg= 130, 
    right_leg=130, 
    right_arm=120, 
    left_arm= 120
    )

goblin8 = Goblin(
    Name = "сайки",
    Hp = 130,
    Mana=0,
    inventory=[],
    strength=7, 
    agility=6,   
    armor=11,  
    level=4,
    perception = 5 , 
    skill1="колющий",  
    skill2="колющий",  
    skill3="пронзающий", 
    demage=22 ,
    head=     65, 
    torso=    100, 
    left_leg= 65, 
    right_leg=65, 
    right_arm=70, 
    left_arm= 70
)

goblin9 = Goblin(
    Name = "сундзы",
    Hp = 140,
    Mana=0,
    inventory=[],
    strength=8, 
    agility=4,   
    armor=15,  
    level=4,
    perception = 5 , 
    skill1="колющий",  
    skill2="колющий",  
    skill3="пронзающий", 
    demage=24 ,
    head=     65, 
    torso=    100, 
    left_leg= 65, 
    right_leg=65, 
    right_arm=70, 
    left_arm= 70
)


heroi_igr = load_heroi_from_json()



def meny_persong(goblin_1, mob_hp_parts1):
    if mob_hp_parts1 is None:
        mob_hp_parts1 = goblin_1.body_parts.copy()

    while True:
        bp = goblin_1.body_parts
        equipment_lines = goblin_1.equipment_print().splitlines()
        inventory_lines = goblin_1.item_heroi_print().splitlines()
        left_column = [
            f"Имя: {goblin_1.Name}|Уровень: {goblin_1.level}",
            f"Расса: {goblin_1.rasa}",
            f"опыт: {goblin_1.oput }/{goblin_1.level * 100}",
        ] + equipment_lines + [
            f"Инвентарь{goblin_1.Background}:"
        ] + inventory_lines + [
            f"Броня: {goblin_1.armor}",
            f"Урон: {goblin_1.demage}|типы урона: {goblin_1.skill1}, {goblin_1.skill2}, {goblin_1.skill3}",
        ]

        right_column = [
            f"{'сила:':<14}{goblin_1.strength}",
            f"{'ловкость:':<14}{goblin_1.agility}",
            f"{'восприятие:':<14}{goblin_1.perception}",
            f"{'выносливость:':<14}{goblin_1.Endurance}",
            f"{'интеллект:':<14}{goblin_1.Intelligence}",
        ]

        print("———————————————————————————————————————————————————————————————————————————————————————————")
        for i in range(max(len(left_column), len(right_column))):
            left = left_column[i] if i < len(left_column) else ""
            right = right_column[i] if i < len(right_column) else ""
            print(f"{left:<45}{right:>45}")
        print("———————————————————————————————————————————————————————————————————————————————————————————")

        print(
            f"Здоровье конечностей {goblin_1.Name}:\n"
            f"[Голова:     {bp['head']}/{mob_hp_parts1['head']}]   [Торс:       {bp['torso']}/{mob_hp_parts1['torso']}]\n"
            f"[Левая рука: {bp['left_arm']}/{mob_hp_parts1['left_arm']}]   [Правая рука: {bp['right_arm']}/{mob_hp_parts1['right_arm']}]\n"
            f"[Левая нога: {bp['left_leg']}/{mob_hp_parts1['left_leg']}]   [Правая нога: {bp['right_leg']}/{mob_hp_parts1['right_leg']}]\n"
            f"ХП: {goblin_1.Hp} | Мана: {goblin_1.Mana}|выносливость: {goblin_1.Stamina}"
        )
        print("———————————————————————————————————————————————————————————————————————————————————————————")
        try:
            vubor_deistvi_usera = int(input("выберете действия:\n 1 - надеть предмет \n 2 - снять предмет  \n 3 - выкинуть предмет \n 4 - повысить уровень \n 5 - выйти из меню \n > "))
        except ValueError:
            print("Введите корректное число.")
            continue

        if vubor_deistvi_usera == 1:
            print("Инвентарь:")
            print(goblin_1.item_heroi_print())

            kakoe_imya = input("Введите точное имя предмета, который хотите надеть: ").strip()
            item = goblin_1.get_item_by_name(kakoe_imya)

            if item:
                if goblin_1.equip_item(item):
                    print(f"Предмет '{item.name}' успешно надет.")
                else:
                    print("Не удалось надеть предмет.")
            else:
                print("Такого предмета нет в инвентаре.")

        elif vubor_deistvi_usera == 2:
            print("Слоты с экипировкой:")
            print(goblin_1.equipment_print())

            slot = input("Введите слот, из которого хотите снять предмет (helmet, armor_tors, boots, weapon_1, weapon_2): ").strip()

            if slot in goblin_1.equipment:
                success = goblin_1.unequip_item(slot)
                if success:
                    print(f"Предмет из слота '{slot}' успешно снят и добавлен в инвентарь.")
                else:
                    print("Не удалось снять предмет.")
            else:
                print("Такого слота не существует.")

        elif vubor_deistvi_usera == 3:
            print("Ваш инвентарь:")
            for i, item in enumerate(goblin_1.inventory):
                if item is not None:
                    print(f"{i}: {item.item_print()}")
                else:
                    print(f"{i}: [пусто]")

            try:
                index = int(input("Введите номер предмета, который хотите выкинуть: "))
                if 0 <= index < len(goblin_1.inventory):
                    item = goblin_1.inventory[index]
                    if item is not None:
                        goblin_1.delete_item(index)
                        print(f"Предмет '{item.name}' был выброшен.")
                    else:
                        print("Там ничего нет.")
                else:
                    print("Неверный номер.")
            except ValueError:
                print("Введите число.")

        elif vubor_deistvi_usera == 4:
            if goblin_1.oput >= goblin_1.level * 100:
                goblin_1.level += 1  
                print(f"Поздравляем! Ваш уровень теперь: {goblin_1.level}")
                updated_hero = powusitel_yrown(goblin_1)  
                goblin_1 = updated_hero                   
            else:
                print("Недостаточно опыта.")

        elif vubor_deistvi_usera == 5:
            print("выход:")
            break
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
            heroi_igr = Character_Creation_Menu()
            meny_persong(heroi_igr, mob_hp_parts1=None)  
        elif choice == '2':
            print("персонаж загружен")
            heroi_igr = load_heroi_from_json()
            if heroi_igr:
                meny_persong(heroi_igr, mob_hp_parts1=None) 
        elif choice == '3':
            print("До встречи!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

word_faire = Weapon("Меч из крыла феникса", "оружие", 2, 42,"режущий-дробящий-огненный", "режущий-огненный", "колющий-огненный", 3, 5, 2, 2, "легендарный")

kopio = Weapon("Ржавое копьё", "оружие", 2, 14,"дробящий", "колющий", "колющий", 0, 0, 0, 0, "обычный")
lom_sword = Weapon("Обломок длинного меча", "оружие", 1, 12,"дробящий", "режущий", None, 0, 0, 0, 0, "обычный")
sword_mini = Weapon("Старый солдатский кинжал", "оружие", 1, 20,"колющий", "режущий", None, 0, 1, 0, 0, "необычный")
stal_sword = Weapon("Стальной меч", "оружие", 1, 21,"режущий", "колющий", None, 0, 1, 0, 0, "необычный")


pilum = Weapon("Пилум", "оружие", 2, 23,"колющий", "колющий", "пронзающий", 0, 1, 0, 0, "необычный")
boi_cep = Weapon("Боевой цеп", "оружие", 2, 34,"колюще-дробящий", "разрывающий", "режущий", 1, 2, 0, 0, "редкий")
skimitar = Weapon("Скимитар", "оружие", 1, 22,"режущий", "разрывающий", None, 0, 1, 1, 0, "необычный")
lucu_molot = Weapon("Люцернский молот", "оружие", 2, 38,"дробящий", "пронзающий", "колюще-дробящий", 3, 0, 0, 0, "редкий")
klin_kopio = Weapon("Клинковое копьё", "оружие", 2, 34,"режущий", "колющий", "колюще-дробящий", 0, 0, 1, 1, "необычное")
cvaishander = Weapon("Цвайхандер", "оружие", 2, 28,"режущий", "колющий", "режущий-дробящий", 2, 0, 0, 0, "необычное")

shild2 = Weapon("шыпастый шит", "оружие", 1, 5,None, None, "блок", 1, 0, 0, 0, "необычное")
shild3 = Weapon("квадратный легионерский шит", "оружие", 1, 4 ,None, None, "блок", 2, 0, 0, 0, "необычное")
shild4 = Weapon("рыцарский шит", "оружие", 1, 7 ,None, None, "блок", 1, 0, 0, 0, "необычное")


koganaa = Armor("кожаная броня" , "броня" , "armor_tors" , 6 , "обычный")
koganaa_shelm = Armor("кожаный шлем" , "броня" , "helmet" , 3 , "обычный")
koganaa_bot = Armor("кожаные ботнки" , "броня" , "boots" , 3 , "обычный")

koganaa_pol_latnaa = Armor("кожаная броня с латными вставками" , "броня" , "armor_tors" , 11 , "обычный")

kolchuga_latnaa = Armor("кольчужнaя броня броня" , "броня" , "armor_tors" , 10 , "обычный")
kolchuga_latnaa_shelm = Armor("кольчужный полу латный шлем" , "броня" , "helmet" , 6 , "обычный")

lamelar_dospeh = Armor("стальная ламелярная броня" , "броня" , "armor_tors" , 19 , "редкий")

rucar_dospex = Armor("рыцарская кираса " , "броня" , "armor_tors" , 16 , "необычное")
rucar_dospex_shelm  = Armor("рыцарский шлем " , "броня" , "helmet" , 9 , "необычное")
rucar_dospex_bot = Armor("рыцарские поножы" , "броня" , "boots" , 7 , "необычное")

latnui_dospex = Armor("латный доспех гвардии" , "броня" , "armor_tors" , 14 , "необычное")
latnui_dospex_shelm = Armor("латный шлем гвардии" , "броня" , "helmet" , 9 , "необычное")
latnui_dospex_bot = Armor("латные ботинки гвардии" , "броня" , "boots" , 5 , "необычное")


sword_gara = Weapon("домастцкий мечь из адамантита", "оружие", 1, 35,"разрывающий", "пронзающий", None, 0, 3, 0, 1, "редкий")
koganaa_gara = Armor("накидка гара " , "броня" , "armor_tors" , 13 , "редкий")

def day1_igru_test():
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
        meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Хочешь держать всех на расстоянии? Тебе это не поможет выжить!", "Надзиратель")
    elif vubor_orugua == "2":
        heroi_igr.add_item(sword_mini)
        meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Вором заделался? Или просто любишь лёгкую смерть?", "Надзиратель")
    elif vubor_orugua == "3":
        heroi_igr.add_item(lom_sword)
        meny_persong(heroi_igr, mob_hp_parts1=None)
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

    heroi_igr.oput += 90 
    meny_persong(heroi_igr, mob_hp_parts1=None)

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
        print("3 - Расходники (пусто)")
        print("4 - Меню персонажа / Выход")
        print("5 - Выход")
        razdel_tovarov = input("> ").strip()

        if razdel_tovarov == "1":
            spisok = pridmet_sword
        elif razdel_tovarov == "2":
            spisok = pridmet_armor
        elif razdel_tovarov == "3":
            spisok = pridmet_item
        elif razdel_tovarov == "4":
            meny_persong(heroi_igr, mob_hp_partss1)
        elif razdel_tovarov == "5":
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

mob_hp_partss1 = heroi_igr.body_parts.copy()
mob_hp_partss2 = goblin2.body_parts.copy()
mob_hp_partss3 = goblin3.body_parts.copy()
mob_hp_partss4 = goblin4.body_parts.copy()
mob_hp_partss5 = goblin5.body_parts.copy()
mob_hp_partss6 = goblin6.body_parts.copy()
mob_hp_partss7 = goblin7.body_parts.copy()
mob_hp_partss8 = barmotun.body_parts.copy()
mob_hp_partss9 = klavii.body_parts.copy()
mob_hp_partss10 = garra.body_parts.copy()
mob_hp_partss11 = krisa1.body_parts.copy()
mob_hp_partss12 = krisa2.body_parts.copy()
mob_hp_partss13 = krisa3.body_parts.copy()
mob_hp_partss14 = krisa4.body_parts.copy()
mob_hp_partss15 = krisa5.body_parts.copy()
mob_hp_partss16 = krisamytant.body_parts.copy()
mob_hp_partss17 = goblin8.body_parts.copy()
mob_hp_partss18 = goblin9.body_parts.copy()

#scukl_fight([heroi_igr , goblin3], [goblin2 , goblin4])

def day2_igru_test():
    global vabor_otveta
    print("Вы просыпаетесь и направляетесь к двери каюты. За ней начинается новый день.")
    sleep(2)
    vsbor_kyda_idti = int(input("Куда пойти?\n1 - В столовую (встретиться с хобгоблином)\n2 - В тренировочный зал\n> "))

    if vsbor_kyda_idti == 1:
        print("Вы идёте по коридору в сторону столовой.")
        sleep(2)
        print("Внезапно из-за угла выбегает гоблин!")
        sleep(2)

        if heroi_igr.agility >= 4:
            print("Вы успеваете отпрыгнуть в сторону.")
            sleep(2)
            print("Гоблин: «Смотри куда прёшь, дылда!» — быстро скрывается за поворотом.")
            sleep(2)
        else:
            print("Гоблин врезается в вас и падает.")
            sleep(2)
            print(f"гоблин: «Ах ты, мерзкий {heroi_igr.rasa}! Я тебе кишки выпущу!»")
            sleep(2)
            print("Он замахивается заточкой, но вы успеваете увернуться.")
            sleep(2)
            print("Гоблин: «Ну, щенок... мы ещё встретимся!» — скрывается в коридоре.")

        sleep(2)
        print("Вы продолжаете путь и входите в столовую. Хобгоблин сидит за дальним столом.")
        sleep(2)
        print("Хобгоблин: «Эй, 87-й! Иди сюда!»")
        sleep(2)
        print("Вы подходите и садитесь за стол напротив него.")
        sleep(2)

        vubor_diolog_xobgoblin = int(input("1 - Зачем ты меня позвал?\n2 - Говори.\n3 - У вас тут все такие агрессивные?\n> "))
        if vubor_diolog_xobgoblin in [1, 2, 3]:
            print("Хобгоблин: «Хочу, чтоб ты выжил. А значит, тебе нужно кое-что знать.»")
            sleep(2)

            vubor_vugodu_xobgoblin = int(input("1 - А в чём твоя выгода?\n2 - …\n> "))
            if vubor_vugodu_xobgoblin == 1:
                print("Хобгоблин: «Ты мне понравился. Да и живые новички полезнее мёртвых.»")
            else:
                print("Хобгоблин: «Главное — не зли охрану, не трогай чужое и не мешай бандам.»")
            sleep(2)

            print("Хобгоблин: «Предвижу твой вопрос — тут есть 4 основные группировки...»")
            sleep(2)
            print(" - Бешеные Клыки: орки, живут ради драки. Жестокие, но честные.")
            sleep(2)
            print(" - Тени Арены: воры, убийцы, лазутчики. Работают из тени.")
            sleep(2)
            print(" - Кровавое Солнце: бывшие солдаты. Дисциплина, порядок.")
            sleep(2)
            print(" - Глас Арены: маги и интеллектуалы. Манипуляторы, стратеги.")
            sleep(2)

            vubor_fraki_xobgoblin = int(input("1 - А ты к кому примыкаешь?\n2 - …\n> "))
            if vubor_fraki_xobgoblin == 1:
                print("Хобгоблин: «Я держусь в стороне. Нейтралитет — лучшая броня.»")
            else:
                print("Хобгоблин: «Ты и сам поймёшь, кто есть кто. Но держи ухо востро.»")
            sleep(2)

            print("Хобгоблин: «Теперь о тренировочном зале...»")
            sleep(2)
            print("«Им заведует старый орк по прозвищу Бармотун. Он строгий, но знает своё дело.»")
            sleep(2)
            print("«У него можно попроситься в ученики, но берёт он далеко не всех.»")
            sleep(2)
            print("«Перед первым боем ты получишь снаряжение именно там.»")
            sleep(2)

            vubor_boi_xobgoblin = int(input("1 - А разве оружие не забирают после боёв?\n2 - …\n> "))
            if vubor_boi_xobgoblin == 1:
                print("Хобгоблин: «Нет. Им нравится, как мы режем друг друга в коридорах.»")
                sleep(2)
                vubor_boia_xobgoblin = int(input("1 - А если кого-то убить вне арены?\n2 - …\n> "))
                if vubor_boia_xobgoblin == 1:
                    print("Хобгоблин: «Если поймают — получишь. Но если никто не увидит... труп просто уберут.»")
                    sleep(2)
                    print("«Ты чего, уже кого-то хлопнул?» — он усмехается. — «Ладно, молчи.»")
                else:
                    print("Вы прерываете хобгоблина.")
                    print("Герой: «Подожди... А как отсюда выбраться?»")
            else:
                print("Вы прерываете хобгоблина.")
                print("Герой: «Подожди... А как отсюда выбраться?»")

            sleep(2)
            print("Хобгоблин встаёт и бросает через плечо: «Не грей душу мечтами. После боя поговорим.»")
            sleep(2)
            print("Он уходит, оставив вас в раздумьях.")

            print("Вы возвращаетесь в казарму. По пути вы замичяете труп гоблина на полу ")
            print("Вы осматриваете тело и находите странный артефакт, блестящий даже в тусклом свете.")
            sleep(2)
            print("Вы кладёте его в сумку. Какая-то часть вас чувствует вину... но другая — силу.")
            sleep(2)
            print("...")
            sleep(2)
            print("Внутри уже лежат трое: гоблин, ящер, хобгоблин и молодой орк.")
            sleep(2)

            vubor_vxod_v_komnota = int(input("1 - Тихо лечь спать.\n2 - Громко поприветствовать всех.\n> "))
            if vubor_vxod_v_komnota == 1:
                print("Вы молча ложитесь на свободную кровать. Завтрашний день обещает быть нелёгким.")
            else:
                print("Вы громко бросаете: «Всем привет!»")
                sleep(2)
                print("Соседи вздрагивают и смотрят на вас с недоумением.")
                sleep(2)
                print("Кто-то что-то бурчит, кто-то отворачивается.")
                print("Вы ложитесь в постель, решив, что завтра начнёте со свежей головы.")

    else:
        print("Вы направляетесь в сторону тренировочного зала.")
        sleep(2)
        print("Из-за одной из дверей слышны глухие удары, крики и приглушённые стоны.")
        sleep(2)

    vubor_zaiti = int(input("1 - Заглянуть внутрь\n2 - Подождать\n> "))
    if vubor_zaiti == 1:
        print("\nВы осторожно приоткрываете дверь.")
        sleep(1.5)
        print("Внутри хобгоблины с явным удовольствием избивает худощавого собрата.")
        sleep(2)
        print("На полу уже кровь. Гоблин пытается прикрыться, но удары продолжаются.")
        sleep(1.5)
        print("Вы не можете это так оставить.")
        sleep(1)
        scukl_fight([heroi_igr ], [goblin3 , goblin5])
        meny_persong(heroi_igr, mob_hp_parts1=None)

        print("\nПобитый гоблин с трудом поднимается, опираясь о стену.")
        sleep(2)
        print("Гоблин (хрипло): «Ты... ты спас меня. Если бы не ты — мне конец...»")
        sleep(2)
        print("Он копается в карманах, достаёт странный блестящий амулет.")
        print("Гоблин: «Возьми это. Я слышал, это часть какого-то артефакта... Спасибо.»")
        sleep(2)
        print("Он прихрамывая выходит из зала, оставив вас с мыслями и находкой.")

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
        sleep(2)
        print("Вы осматриваете тело и находите странный артефакт, блестящий даже в тусклом свете.")
        sleep(2)
        print("Вы кладёте его в сумку. Какая-то часть вас чувствует вину... но другая — силу.")

    sleep(2)
    print("Вы входите в тренировочный зал.")
    sleep(2)
    print("В центре стоит массивный орк с седыми клыками и прищуром ветерана.")
    sleep(2)
    print("Орк: «Ты, должно быть, новенький. Не умер в первый день — уже достижение.»")
    sleep(2)

    vabor_otveta = int(input("1 - Я хочу учиться у вас.\n2 - Просто осматриваюсь.\n> "))
    if vabor_otveta == 1:
        print("Бармотун: «Обучаться? Хех... Ты хоть драться умеешь, салага?»")
        sleep(2)
        print("Бармотун: «Победишь в тренировочном поединке — подумаю, стоит ли тратить на тебя время.»")
        sleep(2)
        vubor_trenirovka = int(input("1 - Принять вызов.\n2 - Отложить бой.\n> "))
        if vubor_trenirovka == 1:
            print("Вы направляетесь за ним в угол зала, к небольшой тренировочной арене.")
            sleep(2)
            print("Против вас выходит гоблин.")

            prismotrec = int(input("1 - Присмотреться к противнику\n2 - Забить\n> "))

            if prismotrec == 1:
                if heroi_igr.perception >= 2:
                    print("Гоблин выглядит опасным, но заметно, что он хромает на одну ногу и, похоже, частично слеп. "
                        "В руках у него тяжёлый молот, а одежда изношена — настоящей брони почти нет.")
                else:
                    print("Вы пытаетесь рассмотреть противника, но не замечаете ничего особенного.")
            else:
                print("Вы решаете не тратить время на наблюдение.")
                sleep(1)
            scukl_fight([heroi_igr], [goblin6])
            print("Бармотун (похмыливаясь): «Хорошо держался. Завтра в это же время — начинаем настоящие тренировки.»")
        else:
            print("Бармотун: «Боишься? Ладно, но тренироваться с трусами я не буду.»")

    else:
        print("Бармотун: «Молчишь? Ну, значит пока просто смотри и запоминай.»")

    sleep(2)
    print("\nБармотун рассказывает вам основы:")
    sleep(1)
    print(" - В арене четыре основные группировки:")
    sleep(1.5)
    print("   * Бешеные Клыки — орки, живут ради драки. Жестокие, но прямолинейные.")
    sleep(1.5)
    print("   * Тени Арены — воры, убийцы, шпионы. Действуют в тени.")
    sleep(1.5)
    print("   * Кровавое Солнце — бывшие солдаты. Строгая дисциплина и иерархия.")
    sleep(1.5)
    print("   * Глас Арены — бывшие маги, интеллектуалы и манипуляторы.")
    sleep(2)
    print(" - Охрану лучше не злить.")
    sleep(1.5)
    print(" - Оружие после боёв не изымается — тут выживает сильнейший.")
    sleep(1.5)
    print(" - Экипировка и новости выдаются здесь, в зале.")
    sleep(2)

    vubor_ponat = int(input("\n1 - Всё понял.\n2 - Не совсем...\n3 - А как можно выбраться отсюда?\n> "))
    if vubor_ponat == 1:
        print("Бармотун: «Хорошо. Значит, не тупой. Увидимся завтра.»")
    elif vubor_ponat == 2:
        print("Бармотун: «Со временем разберёшься. Тут всё просто: выжил — молодец.»")
    elif vubor_ponat == 3:
        print("Бармотун хмыкает: «Выбраться? Ага. Только сначала выиграй пару десятков боёв, стань чемпионом, а потом... может быть.»")
        time.sleep(2)
        print("Бармотун: «Хотя, если честно — никто отсюда не уходит. Живым, во всяком случае.»")

    sleep(2)
    print("\nВ этот момент к Бармотуну подходит охранник и зовёт его.")
    sleep(2)
    print("Бармотун: «Иди спать, новенький. Завтра будет весело.»")

    sleep(2)
    print("Вы отправляетесь обратно в казарму. Ночь опускается на арену.")
    meny_persong(heroi_igr, mob_hp_parts1=None)

def blek_market():
        global zolotisshko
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

            if heroi_igr.agility >= 5:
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

            if heroi_igr.agility >= 5 or pravda_garr == 1:
                print("\nПозже вы вдвоём подходите к двери. Вы кричите Гарру, что Клавий мёртв.")
                sleep(2)
                garra_vuxodit = int(input("1 - «Выходи, я убил Клавия!»\n2 - «Гарр, тварь, выходи! Он мёртв!»\n> "))
                print("Дверь открывается — Гарр выглядывает, хочет закрыться снова...")
                sleep(2)
                print("Клавий ловко хватает его за руку, дёргает внутрь и швыряет об стену. Начинается бой!")

                scukl_fight([heroi_igr , klavii], [garra])
                meny_persong(heroi_igr, mob_hp_parts1=None)

                if heroi_igr.agility >= 5:
                    print("\nКлавий: «Вот и всё. Лучшая псина здешнего черного рынка — повержена.»")
                    print("Он забирает у Гарра кобуру и какую-то книгу.")
                    sleep(2)
                    print("Клавий: «Это моё. Ты — можешь взять остальное. И вот — держи карту. Она может помочь выбраться.»")
                    sleep(2)
                    print("Вы копаетесь в мешке:  острый короткий мечь , кожанный плашь с стальными вставками , и карта с запутанными ходами.")
                    heroi_igr.add_item(sword_gara)
                    heroi_igr.add_item(koganaa_gara)
                    meny_persong(heroi_igr, mob_hp_parts1=None)
                    sleep(2)
                    print("Вы решаете отдать её кому-то, кто умеет читать такие чертежи.")
                    sleep(2)
                else:
                    print("\nКлавий смотрит на вас подозрительно: «А ну не лезь! Всё моё!»")
                    sleep(2)
                    print("Он хватает из мешка карту и бросает её вам: «Забирай, если хочешь. Но остальное — не твоё.»")
                    sleep(2)
                    print("Клавий исчезает в тенях.")
                    sleep(2)

                print("\nВы выходите со склада. Тело Гарра осталось лежать на грязном полу. Вы устали и идёте спать.")
                sleep(2)
            else:
                print("Вы пытаетесь обмануть Гарра. Кричите, что Клавий мёртв.")
                sleep(2)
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
            wallet_choice = int(input("1 - Забрать деньги\n2 - Оставить как есть\n> "))
            if wallet_choice == 1:
                print("Вы решаете: выживание важнее. Деньги в кармане — сердце спокойней.")
                zolotisshko += 112
                print("кошель с золотом очень много весит")
            else:
                print("Вы возвращаете кошель, где нашли. Лучше спать спокойно, чем оглядываться.")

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
    print("Вы отказываетесь от предложения хобгоблина и следуете по наводке в канализацию...")
    sleep(2)
    print("Тоннели узкие, вонючие, полные влаги, гнили и крысиного помета.")
    sleep(2)
    print("Через некоторое время вы оказываетесь в гнилой, заброшенной комнате под ареной.")
    sleep(2)
    print("В углу шевелится гора мусора — из неё вдруг выскакивает стая крыс!")
    scukl_fight([heroi_igr], [krisa1 , krisa2 , krisa3 , krisa4 , krisa5])
    meny_persong(heroi_igr, mob_hp_parts1=None)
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
        if heroi_igr.Intelligence >= 4:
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
    meny_persong(heroi_igr, mob_hp_parts1=None)

    print("Вы подходите к пьедесталу. Амулет всё ещё тёплый и чуть вибрирует, будто живой.")
    sleep(2)
    print("Вы осторожно снимаете его и прячете в сумку.")

    if has_light and heroi_igr.perception >= 3:
        print("Светлячок вдруг резко улетает в сторону. Вы следуете за ним и замечаете рукоять, торчащую из трещины в стене.")
        print("Вы тянетесь — и вытаскиваете меч. Он тут же вспыхивает светом.")
        if heroi_igr.Intelligence >= 3:
            print("Вы узнаёте: это меч Серафима, воина света времён Первого Погребения.")
            sleep(2)
        print("Вы забираете меч и амулет.")
    else:
        print("Свет слишком тусклый, а вы слишком устали. Вы берёте только амулет.")

    sleep(2)
    print("Вы выбираетесь обратно. Спустя полчаса выбираетесь на поверхность.")
    sleep(2)
    print("У выхода — два знакомых гоблина. Вы слышите обрывки разговора...")

    if heroi_igr.Intelligence >= 4:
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
        meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Вы побеждаете. Ранены, но живы.")
        sleep(2)
        print("Вы соединяете две части амулета. Вспышка света ослепляет вас...")
        sleep(2)
        print("...и вы исчезаете.")
        quit()

def day3_sequence():
    global vubor_vmeshatca
    print("Вы просыпаетесь. В комнате пусто — все уже разошлись, кроме одного обитателя.")
    sleep(2)
    print("У стены сидит орк — тот самый, что спал на нижней койке. Он смотрит на вас и кивает.")
    sleep(2)
    
    vibor_dialoga = int(input("1 - Подойти и поговорить\n2 - Промолчать и собираться\n> "))

    if vibor_dialoga == 1:
        print("Вы подходите к орку. Он поднимает голову.")
        sleep(1.5)
        print("Орк: «С добрым утром, живчик. Остальные уже ушли — кто в столовую, кто в зал.»")
        sleep(2)

        print("Орк: «Я слышал, сегодня в зале будет объявление. Стража что-то готовит.»")
        sleep(2)

        print("1 - Сходим вместе?\n2 - А что за объявление?\n3 - Кто ты вообще такой?")
        otvet_orc = int(input("> "))
        if otvet_orc == 1:
            print("Орк встаёт и хлопает себя по броне: «Пошли. Лишние уши пригодятся.»")
        elif otvet_orc == 2:
            print("Орк: «Поговаривают... на пятый день — бой. Не обычный. С мутантом. С Пустошей.»")
            print("Орк: «Скорее всего выберут смертников. То есть нас.»")
            sleep(2)
            print("Орк: «Пошли лучше, сами всё услышите.»")
        else:
            print("Орк хмыкает: «Тебе имя моё ничего не скажет. Главное — держись рядом.»")
            sleep(1.5)
            print("Орк: «Пошли, а то всё интересное пропустим.»")
    else:
        print("Вы собираетесь, мельком перекинувшись взглядом с орком. Он следует за вами молча.")
        sleep(2)

    sleep(2)
    print("Толпа собралась у стены, где стоит охранник. Рядом с ним — один из начальников смены.")
    sleep(2)
    print("Страж: «Тишина! Слушаем внимательно!»")
    sleep(1.5)
    print("«Через три дня на Арене состоится особый бой. В Пустошах пойман мутант-орк.»")
    sleep(2)
    print("«Для боя будут выбраны смертники. Или те, кто больше всех мешает жить.»")
    sleep(2)
    print("В зале поднимается ропот. Кто-то смеётся, кто-то ругается шёпотом.")

    sleep(3)
    print("Орк-ветеран Бармотун выходит вперёд и молчять!")
    print("Бармотун: «Раз шумите — значит, силы есть. Завтра будет бои потом день отдыха и бой с мутантом.»")
    sleep(2)

    print("\nВы подходите к Бармотуну. вы говорили про тренеровку .")
    if vabor_otveta == 1:
        print("Обещял значит будем ")
        sleep(2)
        print("...")
        sleep(2)
        print("вы прошли сложную тренеровку вы научиль многому ")
        heroi_igr.oput += 200 
        meny_persong(heroi_igr, mob_hp_parts1=None)

    else:
        print("Бармотун: «Обучаться? Хех... Ты хоть драться умеешь, салага?»")
        sleep(2)
        print("Бармотун: «Победишь в тренировочном поединке — подумаю, стоит ли тратить на тебя время.»")

        prismotrec = int(input("1 - Присмотреться к противнику\n2 - Забить\n> "))
        if prismotrec == 1:
            if heroi_igr.perception >= 2:
                print("Гоблин выглядит опасным, но заметно, что он хромает на одну ногу и, похоже, частично слеп. "
                    "В руках у него тяжёлый молот, а одежда изношена — настоящей брони почти нет.")
            else:
                print("Вы пытаетесь рассмотреть противника, но не замечаете ничего особенного.")
        else:
            print("Вы решаете не тратить время на наблюдение.")
            sleep(1)
        scukl_fight([heroi_igr], [goblin6])
        meny_persong(heroi_igr, mob_hp_parts1=None)

        sleep(2)
        print("молодец выйграл ... Начнем тренеровку")
        sleep(2)
        print("...")
        sleep(2)
        print("вы прошли сложную тренеровку вы научиль многому ")
        heroi_igr.oput += 200 
        meny_persong(heroi_igr, mob_hp_parts1=None)

    sleep(2)
    print("Бармотун (после боя): «Хорошо. Слабоват, но учиться можно.»")
    sleep(2)
    print("=== Вечер. Возвращение в казарму ===")
    sleep(2)
    print("На подходе к казарме вы замечаете троих гоблинов в углу. Перешёптываются.")
    sleep(2)

    vubor_vmeshatca = int(input("1 - Подслушать\n2 - Вмешаться открыто\n3 - Пройти мимо\n> "))
    if vubor_vmeshatca == 1:
        print("Вы притаились за ящиком и внимательно слушаете.")
        sleep(2)
        print("Гоблин 1: «Если бы найти все три части артефакта, можно было бы телепортнуться за стены!»")
        sleep(1.5)
        print("Гоблин 2: «Одна уже у нас. Вторую вчера кто-то вытащил из драки... вроде гоблин. Третья — в канализации.»")
        sleep(2)
        print("Гоблин 3: «Надо действовать. Времени мало, на пятый день начнётся бой с тем мутантом.»")
        sleep(2)
        print("Вы решаете пока держать это при себе... но мысль уже засела в голове.")

        vubor_vmeshatca_dal = int(input("1 - Подойти к ним\n2 - Всё же пройти мимо\n> "))
        if vubor_vmeshatca_dal == 1:
            print("\nВы выходите из тени. Гоблины вздрагивают и поворачиваются к вам.")
            sleep(1.5)
            print("Гоблин 1 (подозрительно): «Ты нас подслушивал?»")
            sleep(1.5)
            print("Герой: «Да. И я могу вам помочь. Одна часть артефакта у меня.»")
            sleep(2)
            print("Вы достаёте амулет — глаза гоблинов загораются.")
            print("Гоблин 2: «Вот это поворот... Ладно. Тогда слушай.»")
            sleep(2)
            print("Гоблин 3: «У тебя есть три дня. Не найдёшь последнюю часть — уйдём без тебя.»")
            sleep(2)
            print("Гоблин 1: «Канализация под блоком С, решётка за прачечной. Но там не прогулка...»")
            sleep(2)
            print("Вы кивнули. Возможность выбраться появилась. Осталось только выжить...")
        else:
            print("\nВы решаете не вмешиваться. Лучше не лезть, пока не уверен.")
            sleep(2)

    elif vubor_vmeshatca == 2:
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
                sleep(2)
                print("Вы почувствовали, что стали частью чего-то большего... или опасного.")
            else:
                print("Вы решаете не раскрывать всех карт.")
                print("Гоблины заканчивают рассказ и уходят, бросив на вас последний взгляд.")
        else:
            print("Гоблин 3 (с холодом): «Не твоё дело. Катись, пока цел.»")
            print("Вы поняли намёк и отошли, не провоцируя лишнего.")

    else:
        print("Вы решаете не вмешиваться. Может, и к лучшему — слишком много шума сегодня.")

    sleep(2)
    print("\nВы заходите в свою коморку и ложитесь на койку.")
    sleep(1.5)
    print("Завтра будет ещё один бой... или шанс.")

def day4_sequence():
    print("Вы просыпаетесь от глухого удара гонга. День начинается.")
    sleep(2)
    print("На этот раз вас не зовут — вы знаете, куда идти.")
    sleep(2)
    print("Вы направляетесь в тренировочный зал. Там уже ждёт знакомое лицо...")
    sleep(2)

    print("\nИнквизитор, тот самый, что сопровождал вас на первую арену, встречает взглядом.")
    print("Но сегодня он в простой броне,  и без знаков отличия.")
    print("Инквизитор: «Вот ты где зеленокожая тварь... Меня понизили. сволочь ИЗ-ЗА ТЕБЯ!... .")
    print("Выбирай снаряжение сука — другого шанса не будет.»")
    sleep(2)

    print("\n1 - Обмотки из кожи и старый клинок ")
    print("2 - Ржавая кольчуга и двуручный топор ")
    print("3 - Доспех легионера ржавый и с дырками с мечом и щитом ")
    print("4 - Ламеллярный повартый доспех  доспех с двуручным мечом ")
    vibor_broni = int(input("> "))

    if vibor_broni == 1:
        print("Инквизитор ухмыляется: «Ха. Лёгкий и дерзкий. Как крыса в щели. Надеюсь, хватит ловкости.»")
        weapon = Weapon("Старый клинок", "оружие", 1, 14, "режущий", "режущий", None, 0, 0, 0, 0, "обычный")
        torso = Armor("Кожаные обмотки", "броня", "armor_tors", 4, "обычный")
        helmet = Armor("Повязка на голову", "броня", "helmet", 1, "обычный")
        boots = Armor("Обмотки на ноги", "броня", "boots", 2, "обычный")
        heroi_igr.add_item(weapon)
        heroi_igr.add_item(torso)
        heroi_igr.add_item(helmet)
        heroi_igr.add_item(boots)
        meny_persong(heroi_igr, mob_hp_parts1=None)
    elif vibor_broni == 2:
        print("Инквизитор кивает: «Грубая сила — сученыш. Главное — не урони этот топор себе на ногу.»")
        weapon = Weapon("Ржавая секира", "оружие", 2, 17, "рубящий", "дробящий", "рубящий", 0, 0, 0, 0, "обычный")
        torso = Armor("Ржавая кольчуга", "броня", "armor_tors", 8, "обычный")
        helmet = Armor("Старый железный шлем", "броня", "helmet", 4, "обычный")
        boots = Armor("Жестяные ботинки", "броня", "boots", 3, "обычный")
        heroi_igr.add_item(weapon)
        heroi_igr.add_item(torso)
        heroi_igr.add_item(helmet)
        heroi_igr.add_item(boots)
        meny_persong(heroi_igr, mob_hp_parts1=None)

    elif vibor_broni == 3:
        print("Инквизитор: «на легионера косиш тибе им никогда не стать . .»")
        weapon = Weapon("Гладиус легионера", "оружие", 1, 22, "режущий", "колющий", None, 1, 0, 0, 0, "необычный")
        shield = Weapon("Квадратный щит легиона старый", "оружие", 1, 3, None, None, "блок", 1, 0, 0, 0, "обычный")  
        torso = Armor("Доспех легионера поломанный", "броня", "armor_tors", 10, "необычный")
        helmet = Armor("Шлем легионера расколотый", "броня", "helmet", 3, "обычный")
        boots = Armor("поножы с вмятинами", "броня", "boots", 3, "обычный")
        heroi_igr.add_item(weapon)
        heroi_igr.add_item(torso)
        heroi_igr.add_item(helmet)
        heroi_igr.add_item(boots)
        heroi_igr.add_item(shield)
        meny_persong(heroi_igr, mob_hp_parts1=None)
    elif vibor_broni == 4:
        print("Инквизитор усмехается:»")
        weapon = Weapon("двуручный мечь с зазубринами", "оружие", 2, 25, "режуший-дробящий", "колющий", "дробящий", 1, 0, 0, 0, "необычный")
        torso = Armor("Ламеллярный поворотный доспех", "броня", "armor_tors", 13, "необычный")
        helmet = Armor("Закрытый ламеллярный шлем", "броня", "helmet", 5, "необычный")
        boots = Armor("Стальные ламеллярные сапоги", "броня", "boots", 4, "необычный")
        heroi_igr.add_item(weapon)
        heroi_igr.add_item(torso)
        heroi_igr.add_item(helmet)
        heroi_igr.add_item(boots)
        meny_persong(heroi_igr, mob_hp_parts1=None)
    else:
        print("Инквизитор: вали от сюда раз брать ничего не будешь»")
        weapon = Weapon("Старый клинок с ржавчиной", "оружие", 1, 6, "режущий", "режущий", None, 0, 0, 0, 0, "обычный")
        torso = Armor("Кожаные обмотки", "броня", "armor_tors", 4, "обычный")
        helmet = Armor("Повязка на голову", "броня", "helmet", 1, "обычный")
        boots = Armor("Обмотки на ноги", "броня", "boots", 2, "обычный")
        heroi_igr.add_item(weapon)
        heroi_igr.add_item(torso)
        heroi_igr.add_item(helmet)
        heroi_igr.add_item(boots)
        meny_persong(heroi_igr, mob_hp_parts1=None)
    

    print("\nИнквизитор кивает и уходит прочь. Кто-то громко орёт из соседней очереди.")
    print("Стражник: «Следующий! Живей!»")
    sleep(2)

    print("\nК вам подходит орк-тренер Бармотун.")
    print("Бармотун: «Слушай, ты справишься. Главное — не теряй головы. В прямом смысле.»")
    sleep(2)

    print("К вам подбегает стражник.")
    print("Стражник: «Ты сегодня первый. Пошли!»")
    sleep(2)
    print("\n--- Вас ведут на арену. Зрители гудят. Бой начинается! ---")
    print("Вы выходите на арену. Противник уже готов к бою насмерть.")

    prismoter_protivnik = int(input("1 - Осмотреть гоблина\n2 - Не присматриваться\n> "))  

    if prismoter_protivnik == 1 and heroi_igr.perception >= 2:
        print(
            "🔍 Вы внимательно осматриваете противника:\n"
            "У него в руках два кинжала — он выглядит ловким и быстрым.\n"
            "На нём лёгкая кожаная броня с металлическими вставками — надёжная, но не слишком тяжёлая."
        )
    else:
        print("Вы не замечаете ничего особенного.")

    scukl_fight([heroi_igr], [goblin7])
    meny_persong(heroi_igr, mob_hp_parts1=None)

    sleep(2)
    print("\n--- Победа! Противник повержен. Ты снова выжил. ---")
    sleep(2)

    print("Вы выходите с арены, дрожащие руки сжимаются в кулаки. Стражники кивают и отводят в комнату гладиаторов.")
    print("В помещении с гладиаторами вас встречает знакомый хобгоблин — тот, что говорил с вами в столовой.")
    print("Хобгоблин (шёпотом): «Ты справился. Я знал. Пошли... в одно место, покажу кое-что.»")


    if vubor_vmeshatca == 3:
        print("Хобгоблин коротко кивает и ведёт вас через узкий коридор за складскими ящиками.")
        print("Вы почти крадётесь. Вскоре вас поглощает полумрак катакомб...")
        blek_market()
    else:
        vibor_hob = int(input("1 - «Там мне скажут, как выбраться?»\n2 - «... (молча следовать)»\n3 - «Не могу, мне надо встретиться с кое-кем.»\n> "))

    if vibor_hob == 1:
        print("Хобгоблин оглядывается: «Возможно. У некоторых там есть информация. Главное — не нарываться.»")
        print("Он делает знак рукой. «Идём через склады. Там один проход вниз — в катакомбы под ареной.»")
        blek_market()

    elif vibor_hob == 2 :
        print("Хобгоблин коротко кивает и ведёт вас через узкий коридор за складскими ящиками.")
        print("Вы почти крадётесь. Вскоре вас поглощает полумрак катакомб...")
        blek_market()

    elif vibor_hob == 3:
        print("Хобгоблин усмехается: «Твоя воля. Но я пойду. Если передумаешь — ищи вход у южной стены склада.»")
        print("Он скрывается за дверью. А вы остаетесь стоять в тишине.")
        katakombu()

    else:
        print("Вы тормозите слишком долго, и хобгоблин, фыркнув, уходит один.")
        print("Возможность упущена.")
        katakombu()

def day5_podgotovka():
    print("Вы просыпаетесь от громкого стука в дверь.")
    sleep(2)
    print("— Эй, проснись, соня! — знакомый голос хобгоблина.")
    sleep(2)
    print("Вы открываете дверь. Перед вами стоит ваш старый знакомый, слегка хмельной, но бодрый как всегда.")
    sleep(2)
    print("— Через пару часов будет объявление в тренировочном зале. Пойдём заранее, потолкуем по пути.")
    sleep(2)
    print("Он ждёт вашего ответа.")

    choice_5day_1 = int(input("1 - Пойти с хобгоблином сразу\n2 - Остаться, прочитать фолиант\n> "))

    if choice_5day_1 == 1:
        print("Вы киваете. — Ладно, пошли.")
        sleep(2)
        print("Вы идёте по коридорам арены. Хобгоблин что-то болтает о пиве, тренировках, о свободе.")
        sleep(2)
        print("В тренировочном зале вас встречает орк-тренер. Он молча машет рукой.")
        sleep(2)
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
        sleep(2)
        # Магическое развитие или прирост способностей, можно добавить
        sleep(2)
        print("Спустя время дверь резко открывается. Это Бармотун.")
        sleep(2)
        print("— Идём. Собрание. Не опоздай.")

    print("\n--- ТРЕНИРОВОЧНЫЙ ЗАЛ ---")
    print("Внезапно двери открываются. В зал входят двое стражников в чёрных доспехах.")
    sleep(2)
    if heroi_igr.perception >= 3:
        print(
        "🔍 Вы замечаете детали:\n"
        "Оба стражника закованы в чёрную сталь с головы до пят.\n"
        "Один держит в руках люцернский молот, другой — огромный двуручный меч, похожий на клеймор.\n"
        "На их доспехах видны знаки отличия — это воины Инквизиции."
        )
    print("Один из них зачитывает приказ: «Завтро на арене — бой с мутантом. Он будет проходить в три фазы.")
    sleep(2)
    print("Подготовка. Испытание слабых тварей. И — главный бой. Выйдут все. Без исключений Решайте сами кто будет выходить первый .»")
    sleep(2)
    print("стражники уходят ")
    sleep(2)
    print("Толпа начинает гудеть. Кто-то матерится. Бармотун кричит:")
    sleep(2)
    print("— ВСЕ В СТОЛОВУЮ! У НАС БУДЕТ СОВЕЩЯНИЕ!")
    sleep(2)

    print("Вы идёте вместе со всеми.")
    sleep(2)

    print("\n--- СТОЛОВАЯ ---")
    print("Бармотун собирает лидеров группировок за один стол: хобгоблин, садзури, 'Тёмный клык' и другие.") 
    sleep(2)
    print("Вы пока держитесь в стороне. Ждёте.")
    sleep(2)
    print("Разговор становится всё громче. Кто-то размахивает картой.")
    sleep(2)
    print("Решение принято почти единогласно — вооружённый побег.")
    sleep(2)

    print("Бармотун говорит: — План таков. Будет ТРИ группы. Две штурмовые. Одна диверсионная.")
    sleep(2)

    print("\n1-я штурмовая:")
    print("— Пройдёт через тренировочный зал. Там есть решётка, за которой — оружейка, потом темница, и сеть туннелей, ведущих к поверхности.")
    print("— Её охраняют двое. Мы заложим взрывчатку, прорвёмся.")
    sleep(2)
    print("— Также там проходит патруль из стражников. Меняются часто — нужно действовать точно.")
    sleep(2)
    print("— Один из наёмников показывает карту:")
    print("  'После решётки — направо, потом вверх по винтовой лестнице. Там, в сторожевой коморке, заложим второй заряд.'")
    sleep(2)
    print("  'Через пролом в стене будет раздвоение: влево — узкий коридор, он ведёт к центральному выходу. Вправо — к казармам стражи.'")
    sleep(2)
    print("— Придётся действовать очень быстро. Если нас заметят — вся стража сбежится, и выхода уже не будет.")

    print("\n2-я штурмовая:")
    print("— Пройдёт через столовую. Там охраны меньше, но сложный доступ.")
    sleep(2)
    print("— Устроим потасовку. Когда охрана выйдет, перебьём её. Затем через склады — к выходу.")
    sleep(2)

    print("\nДиверсионная группа:")
    print("— Отправится в катакомбы. Их задача — достать взрывчатку, устроить там панику.")
    sleep(2)
    print("— Это отвлечёт половину стражи от главного зала.")

    print("\nБармотун поворачивается к вам:")
    sleep(2)
    print("— ТЫ поведёшь первую штурмовую группу.")
    sleep(2)
    print("— Вторая — за мной и Садзури.")
    sleep(2)
    print("— Третья — хобгоблин и Тёмный Клык.")

    print("Они продолжают спорить о маршрутах, схемах, отвлекающих манёврах. Вы теряетесь в деталях...")
    sleep(2)

    print("\nСпустя время Бармотун подходит к вам отдельно:")
    sleep(2)
    print("— Если хочешь — зайди ко мне. Подготовлю тебя к настоящей драке. Устроим спарринг.")
    choice_training = int(input("1 - Пойти тренироваться с Бармотуном\n2 - Потренироваться магии в одиночестве\n> "))

    if choice_training == 1:
        print("Вы идёте с бармотуном в тренеровочный зал он говорит идти на ринг а он пока оденитца спустя пару минут он заходит на ринг.")
        sleep(2)
        print("он в ламелярной броне она хорошо ухожена также есть литые чясти доспеха как шлем или поножы полностью сделаны из хорошей стали заметно что ето чясти другого доспеха в руках он держыт огромный цвайхандер ")
        print("— Не жди поблажек. Сегодня ты гладиатор, а не новичок.")
        sleep(2)
        scukl_fight([heroi_igr], [barmotun])
        heroi_igr.oput += 250 
        meny_persong(heroi_igr, mob_hp_parts1=None)
        print("Вы возвращаетесь в казарму, вы решаете расшифровать карту сами.")
        sleep(2)

    else:
        print("Вы решаете остаться у себя. Ваша магия требует внимания.")
        sleep(2)
        print("Вы зажигаете свечи, кладёте фолиант перед собой и начинаете практиковать заклинания.")
        sleep(2)
        print("После изучения заклинаний вы приступаете к изучению карты.")

def day6_podgotovka():
    print("Наступает шестой день...")
    sleep(1)
    print("Последний гоблин просыпается раньше всех. Его блок ещё спит.")
    sleep(1)
    print("У него три пути:")
    print("1 — Следовать по карте, найденной ранее.")
    sleep(2)
    print("2 — Выйти на арену и сразиться в бою.")
    sleep(2)
    print("3 — Разбудить Бармотуна и начать штурм.")

    choice = int(input("\nЧто вы выберете?\n> "))

    if choice == 1:
        print("\nВы выбираете путь по карте...")
        sleep(1)
        print("Через узкие тоннели вы добираетесь до старого провала.")
        sleep(2)
        print("Он ведёт вниз — в древнюю гробницу.")
        sleep(1)
        print("Вы бродите по запылённым коридорам, и вдруг слышите шорох сзади.")
        sleep(2)
        print("Из гробов вылезают скелеты! Сражение начинается!")
        scukl_fight([heroi_igr], [skelet1, skelet2, skelet3])
        meny_persong(heroi_igr)
        print("Обыскивая останки, вы находите ключ. Он явно от чего-то важного.")
        sleep(1)
        print("На пути — обвал. По книге вы знаете: его сделали специально, чтобы никто не сбежал.")
        sleep(2)
        print("Вы начинаете разбирать завал.")
        sleep(1)
        print("На поверхности слышны взрывы, шум стражи... Штурм уже начался!")
        sleep(1)
        print("Через час завал разобран. Вы выходите наружу.")
        sleep(2)
        print("Солнце. Свобода. Конец.")
        return  # Завершение игры

    elif choice == 2:
        print("\nВы выбираете выйти на арену.")
        sleep(1)
        print("Вы проходите в тренировочный зал, где дежурят два стражника.")
        sleep(1)
        print("— Когда бой? — спрашиваете вы.")
        sleep(1)
        print("— Через 15 минут, — отвечают они.")
        sleep(1)
        print("К вам подходит смертник — тот самый гоблин, что дал вам артефакт.")
        sleep(1)
        print("Вы смотрите на него и твёрдо говорите:")
        sleep(1)
        print("— Я сам пойду. Не хочу, чтобы проливалась кровь других.")
        sleep(1)
        print("Он молча кивает и быстро уходит.")
        sleep(1)
        print("Стражник ведёт вас по тоннелю прямо на арену.")
        sleep(1)
        print("Трибуны полны — эльфы, люди, ящеры... Все ждут бой.")
        sleep(1)
        print("Бой с мутантом начинается!")
        scukl_fight([heroi_igr], [mutant_boss])
        meny_persong(heroi_igr)
        print("Вы одерживаете победу. Город ревёт от восторга.")
        sleep(1)
        print("Но внутри вас — пустота. Вы уходите в тень подземелий.")
        sleep(2)
        print("Конец.")
        return

    elif choice == 3:
        print("\nВы решаете разбудить Бармотуна.")
        sleep(1)
        print("Он уже не спит, делает зарядку.")
        sleep(1)
        print("— О, ты тоже не спишь? Пошли будить остальных.")
        sleep(1)
        print("Вы собираете первую штурмовую группу — 4 бойца.")
        sleep(1)
        print("Вторая группа — 8 бойцов, третья — диверсанты, 21 гоблин.")
        sleep(1)
        print("Новый десятник — хобгоблин.")
        sleep(1)
        print("Все собираются в столовой. Диверсанты уже ушли.")
        sleep(1)
        print("Вам выдают взрывчатку: 'Бросишь — сразу бум!'")
        sleep(1)
        print("Вы занимаете позиции, знакомитесь с бойцами.")
        sleep(1)
        print("Через 3 минуты выдвигаетесь.")
        sleep(1)
        print("У решётки — двое стражников. Вы пытаетесь пройти мирно.")
        print("Но стража атакует!")
        scukl_fight([heroi_igr] + otryad1, [guard1, guard2])
        meny_persong(heroi_igr)
        print("Вы закладываете взрывчатку у стены.")
        sleep(2)
        print("ВЗРЫВ! Вы бежите по коридорам.")
        sleep(1)
        print("Стража уже мчится к вам. Во главе — инквизитор!")
        sleep(2)
        scukl_fight([heroi_igr] + otryad1, [inquisitor])
        meny_persong(heroi_igr)
        print("Вы прорываетесь к выходу. Свобода.")
        sleep(2)
        print("Конец.")
        return


