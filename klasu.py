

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
    def __init__(self, Name, Hp, Mana, inventory, strength, agility, armor, level, perception,
                 skill1, skill2, skill3, demage,
                 head, torso, left_leg, right_leg, right_arm, left_arm):
        super().__init__(Name, Hp, Mana, inventory, strength, agility, armor, level, perception)
        self.skill1 = skill1
        self.skill2 = skill2
        self.skill3 = skill3
        self.demage = demage

        # Максимальные HP для частей тела
        self.body_parts_max = {
            "head": head,
            "torso": torso,
            "left_leg": left_leg,
            "right_leg": right_leg,
            "right_arm": right_arm,
            "left_arm": left_arm
        }

        # Текущие HP - копия максимальных при создании
        self.body_parts = self.body_parts_max.copy()

    def item_print_goblin(self):
        inventory_info = ', '.join(item.item_print() for item in self.inventory)
        return f"{self.Name}| Инвентарь: [{inventory_info}]"
    

class Heroi:
    def __init__(self, Name, Hp, Mana, rasa, Background, inventory, strength, agility, armor, level, perception,
                 Stamina, Endurance, Intelligence, head, torso, left_leg, right_leg, right_arm, left_arm,
                 demage, skill1, skill2, skill3, size,
                 helmet, armor_tors, boots, weapon_1, weapon_2, oput,
                 body_parts=None, body_parts_max=None):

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


        self.body_parts = body_parts or {
            "head": self.head,
            "torso": self.torso,
            "left_leg": self.left_leg,
            "right_leg": self.right_leg,
            "right_arm": self.right_arm,
            "left_arm": self.left_arm
        }


        self.body_parts_max = body_parts_max or self.body_parts.copy()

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

    def reset_stats_to_base(self):
        for key, value in self.base_stats.items():
            setattr(self, key, value)
        self.update_armor()


class Item:
    def __init__(self, name, item_type, rarity):
        self.name = name
        self.item_type = item_type
        self.rarity = rarity

    def to_dict(self):
        return {
            "class": "Item",
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity
        }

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
    
    def to_dict(self):
        return {
            "class": "Weapon",
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "slots_required": self.slots_required,
            "demage": self.demage,
            "skill1": self.skill1,
            "skill2": self.skill2,
            "skill3": self.skill3,
            "atribut1": self.atribut1,
            "atribut2": self.atribut2,
            "atribut3": self.atribut3,
            "atribut4": self.atribut4
        }
    
    def apply_effect(self, hero):
        # Добавляем урон
        hero.demage += self.demage

        # Добавляем скиллы (без повторений)
        skills = set([hero.skill1, hero.skill2, hero.skill3])
        for s in [self.skill1, self.skill2, self.skill3]:
            if s and s != "None":
                skills.add(s)
        skills = list(skills)
        hero.skill1 = skills[0] if len(skills) > 0 else None
        hero.skill2 = skills[1] if len(skills) > 1 else None
        hero.skill3 = skills[2] if len(skills) > 2 else None

        # Добавляем атрибуты
        if isinstance(self.atribut1, int):
            hero.strength += self.atribut1
        if isinstance(self.atribut2, int):
            hero.agility += self.atribut2
        if isinstance(self.atribut3, int):
            hero.perception += self.atribut3
        if isinstance(self.atribut4, int):
            hero.Intelligence += self.atribut4


class Armor(Item):
    def __init__(self, name, item_type, slot, armor_value, rarity):
        super().__init__(name, item_type, rarity)
        self.slot = slot
        self.armor_value = armor_value

    def item_print(self):
        return f"[{self.name}:{self.item_type}|слот: {self.slot}]"
    
    def to_dict(self):
        return {
            "class": "Armor",
            "name": self.name,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "slot": self.slot,
            "armor_value": self.armor_value
        }
    
    def apply_effect(self, hero):
        # Просто увеличиваем защиту
        if hasattr(self, "armor_value"):
            hero.armor += self.armor_value
    
class Magia():
    def __init__(self , name_magia , skil_magia , damage_magia , mana_zatrat):
        self.name_magia = name_magia
        self.skil_magia = skil_magia
        self.damage_magia = damage_magia
        self.mana_zatrat = mana_zatrat

    def print_magia(self):
        return f"{self.name_magia} ({self.skil_magia}, урон: {self.damage_magia}, мана: {self.mana_zatrat})"


class Umenia():
    def __init__(self ,Name_umenia ,  damage_umenia , zatratu_umenia , spec_sposob , zavisimost , shag_tratu , trata_deistvia , mini_d_yron):
        self.Name_umenia = Name_umenia
        self.damage_umenia = damage_umenia
        self.zatratu_umenia = zatratu_umenia
        self.spec_sposob = spec_sposob
        self.zavisimost = zavisimost
        self.shag_tratu = shag_tratu
        self.trata_deistvia = trata_deistvia
        self.mini_d_yron = mini_d_yron
    def print_umenie(self):
        return f"{self.Name_umenia}: |{self.zavisimost}d{self.damage_umenia }| затраты: {self.zatratu_umenia}| тип урона: {self.spec_sposob}| шаг: {self.shag_tratu}| действие: {self.trata_deistvia}| "

# паладин  5
kara_paladina = Umenia("божественная кара" , 8 ,"Mana" , "лучевой" , 2 , 10 , "deistvie" , 1) # bonus
gromashaa_kara =  Umenia("громовая кара" , 6 ,"Mana" , "електрический" , 4 , 10  , "deistvie" , 2) 
ogn_kara =  Umenia("Огненный приговор" , 12 ,"Mana" , "огненный" , 4 , 25  , "deistvie" , 2 )
# воин 4
lovkii_vupad = Umenia("ловкий выпад" , 4 ,"Stamina" , "колющий" , 2 , 5 , "bonus" , 1) # bonus
cokrushenie =  Umenia("Сокрушающий удар" , 12 ,"Stamina" , "режущий" , 2 , 10  , "deistvie" , 1) 
gromadina =  Umenia("Вали громадину" , 24 ,"Stamina" , "огненный" , 2 , 50  , "deistvie" , 1 )
# странник 1
lovkii_vupad = Umenia("ловкий выпад" , 4 ,"Stamina" , "колющий" , 2 , 5 , "bonus" , 1) # bonus
rwan_porez =  Umenia("рваный порез" , 4 ,"Stamina" , "режущий" , 6 , 25  , "deistvie" , 2) 
ogn_vsplesk =  Umenia("огненный всплеск" , 4 ,"Stamina" , "огненный" , 1 , 5  , "deistvie" , 1 )
# следопыт  2
aidovit = Umenia("ядовитый кинжал" , 4 ,"Stamina" , "кислотный" , 3 , 10 , "bonus" , 1) # bonus
aidovit_kingal =  Umenia("яд дроу" , 8 ,"Mana" , "кислотный" , 4 , 15  , "deistvie" , 1) 
aidovit_karabas_barabas =  Umenia("яд карабаса-барабаса" , 40 ,"Stamina" , "кислотный" , 2 , 50  , "deistvie" , 1 ) 
# монах 3
grad_ydara = Umenia("Град ударов" , 10 ,"Stamina" , "дробящий" , 1 , 10 , "bonus" , 1) # bonus
potok_cu =  Umenia("удар ладонью" , 8 ,"Mana" , "дробящий" , 4 , 15  , "deistvie" , 2) 
ydar_serdce =  Umenia("Удар в сердце" , 20 ,"Stamina" , "дробящий" , 2 , 25  , "deistvie" , 1 )







ymenie_personag = []

magia_heroi = []



ogu_strla = Magia("Огненная стрела" ,"огненный" , 35 , 19)
led_shup = Magia("Ледяной шип" ,"ледяной" , 30 , 10 )
kislotnaa = Magia("Кислотная стрела" ,"кислотный" , 40 , 23 )

molnia = Magia("Молния" ,"електрический" , 75 , 40 )

psion_vzruv = Magia("Псионический взрыв" ,"псионический" , 65 , 35 )
sbiv_musli = Magia("Сбивание мысли" ,"псионический" , 25 , 40 ) # помеха для попадания

bogest_shit = Magia("Божественный щит" ,"блок" , 20 , 25 )
svet_luch = Magia("Световой луч" ,"лучевой" , 85 , 40 )

cmert = Magia("Слово Силы: Смерть" ,"псионический" , 1000 , 200 )



word_faire = Weapon("Меч из крыла феникса", "оружие", 2, 42,"режущий-дробящий-огненный", "режущий-огненный", "колющий-огненный", 3, 5, 2, 2, "легендарный")

kopio = Weapon("Ржавое копьё", "оружие", 2, 17,"дробящий", "колющий", "колющий", 0, 0, 0, 0, "обычный")
lom_sword = Weapon("Обломок длинного меча", "оружие", 1, 12,"дробящий", "режущий", None, 0, 0, 0, 0, "обычный")
sword_mini = Weapon("Старый солдатский кинжал", "оружие", 1, 20,"колющий", "режущий", None, 0, 1, 0, 0, "необычный")
stal_sword = Weapon("Стальной меч", "оружие", 1, 25,"режущий", "колющий", None, 0, 1, 0, 0, "необычный")


pilum = Weapon("Пилум", "оружие", 2, 28,"колющий", "колющий", "пронзающий", 0, 2, 0, 0, "необычный")
boi_cep = Weapon("Боевой цеп", "оружие", 2, 36,"колюще-дробящий", "разрывающий", "режущий", 1, 2, 0, 0, "редкий")
skimitar = Weapon("Скимитар", "оружие", 1, 22,"режущий", "разрывающий", None, 0, 1, 0, 0, "необычный")
lucu_molot = Weapon("Люцернский молот", "оружие", 2, 39,"дробящий", "пронзающий", "колюще-дробящий", 3, 0, 0, 0, "редкий")
klin_kopio = Weapon("Клинковое копьё", "оружие", 2, 28,"режущий", "колющий", "колюще-дробящий", 0, 0, 1, 1, "необычное")
cvaishander = Weapon("Цвайхандер", "оружие", 2, 26,"режущий", "колющий", "режущий-дробящий", 2, 0, 0, 0, "необычное")

shild2 = Weapon("шыпастый шит", "оружие", 1, 5,None, None, "блок", 1, 0, 0, 0, "необычное")
shild3 = Weapon("квадратный легионерский шит", "оружие", 1, 4 ,None, None, "блок", 1, 0, 0, 0, "необычное")
shild4 = Weapon("рыцарский шит", "оружие", 1, 7 ,None, None, "блок", 1, 1, 0, 0, "редкий")


koganaa = Armor("кожаная броня" , "броня" , "armor_tors" , 6 , "обычный")
koganaa_shelm = Armor("кожаный шлем" , "броня" , "helmet" , 3 , "обычный")
koganaa_bot = Armor("кожаные ботнки" , "броня" , "boots" , 3 , "обычный")

koganaa_pol_latnaa = Armor("кожаная броня с латными вставками" , "броня" , "armor_tors" , 11 , "обычный")

kolchuga_latnaa = Armor("кольчужнaя броня броня" , "броня" , "armor_tors" , 10 , "обычный")
kolchuga_latnaa_shelm = Armor("кольчужный полу латный шлем" , "броня" , "helmet" , 6 , "обычный")

lamelar_dospeh = Armor("стальная ламелярная броня" , "броня" , "armor_tors" , 19 , "редкий")

rucar_dospex = Armor("рыцарская кираса" , "броня" , "armor_tors" , 16 , "необычное")
rucar_dospex_shelm  = Armor("рыцарский шлем" , "броня" , "helmet" , 9 , "необычное")
rucar_dospex_bot = Armor("рыцарские поножы" , "броня" , "boots" , 7 , "необычное")

latnui_dospex = Armor("латный доспех гвардии" , "броня" , "armor_tors" , 14 , "необычное")
latnui_dospex_shelm = Armor("латный шлем гвардии" , "броня" , "helmet" , 9 , "необычное")
latnui_dospex_bot = Armor("латные ботинки гвардии" , "броня" , "boots" , 5 , "необычное")


sword_gara = Weapon("домастцкий мечь из адамантита", "оружие", 1, 35,"разрывающий", "пронзающий", None, 0, 3, 0, 0, "редкий")
koganaa_gara = Armor("накидка гара " , "броня" , "armor_tors" , 13 , "редкий")

weapon1 = Weapon("Старый клинок", "оружие", 1, 14, "режущий", "режущий", None, 0, 0, 0, 0, "обычный")
torso1 = Armor("Кожаные обмотки", "броня", "armor_tors", 4, "обычный")

helmet1 = Armor("Повязка на голову", "броня", "helmet", 1, "обычный")
boots1 = Armor("Обмотки на ноги", "броня", "boots", 2, "обычный")

weapon2 = Weapon("Ржавая секира", "оружие", 2, 17, "рубящий", "дробящий", "рубящий", 0, 0, 0, 0, "обычный")

torso2 = Armor("Ржавая кольчуга", "броня", "armor_tors", 8, "обычный")
helmet2 = Armor("Старый железный шлем", "броня", "helmet", 4, "обычный")
boots2 = Armor("Жестяные ботинки", "броня", "boots", 3, "обычный")

weapon3 = Weapon("Гладиус легионера", "оружие", 1, 24, "режущий", "колющий", None, 1, 0, 0, 0, "необычный")

shield3 = Weapon("Квадратный щит легиона старый", "оружие", 1, 3, None, None, "блок", 0, 0, 0, 0, "обычный")

torso3 = Armor("Доспех легионера поломанный", "броня", "armor_tors", 10, "необычный")
helmet3 = Armor("Шлем легионера расколотый", "броня", "helmet", 3, "обычный")
boots3 = Armor("поножы с вмятинами", "броня", "boots", 3, "обычный")

weapon4 = Weapon("двуручный мечь с зазубринами", "оружие", 2, 25, "режуший-дробящий", "колющий", "дробящий", 1, 0, 0, 0, "необычный")

torso4 = Armor("Ламеллярный поворотный доспех", "броня", "armor_tors", 13, "необычный")
helmet4 = Armor("Закрытый ламеллярный шлем", "броня", "helmet", 5, "необычный")
boots4 = Armor("Стальные ламеллярные сапоги", "броня", "boots", 4, "необычный")

weapon5 = Weapon("Старый клинок с ржавчиной", "оружие", 1, 11, "режущий", "режущий", None, 0, 0, 0, 0, "обычный")

torso5 = Armor("Кожаные обмотки", "броня", "armor_tors", 4, "обычный")
helmet5 = Armor("Повязка на голову", "броня", "helmet", 1, "обычный")
boots5 = Armor("Обмотки на ноги", "броня", "boots", 2, "обычный")




goblin2 = Goblin(
    Name = "горанди",
    Hp=215,
    Mana=0,
    inventory=[],
    strength=7, 
    agility=4,   
    armor=3,  
    level=1,
    perception = 5 , 
    skill1="колющий",  
    skill2="режущий",  
    skill3="дробящий", 
    demage=15 ,
    head=     45, 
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
    strength=5, 
    agility=5,   
    armor=7,  
    level=3,
    perception = 7 , 
    skill1="дробящий",  
    skill2="режущий",  
    skill3="дробящий", 
    demage=15 ,
    head=     65, 
    torso=    90, 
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
    strength=7, 
    agility=6,   
    armor=15,  
    level=3,
    perception = 7 , 
    skill1="дробящий",  
    skill2="колющий",  
    skill3="дробящий", 
    demage=22 ,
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
    strength=6, 
    agility=5,   
    armor=4,  
    level=2,
    perception = 7 , 
    skill1="дробящий",  
    skill2="колющий",  
    skill3="дробящий", 
    demage=15 ,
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
    agility=5,   
    armor=10,  
    level=3,
    perception = 5 , 
    skill1="дробящий",  
    skill2="дробящий",  
    skill3="дробящий", 
    demage=22 ,
    head=     85, 
    torso=    110, 
    left_leg= 45, 
    right_leg=60, 
    right_arm=70, 
    left_arm= 70
)

goblin7 = Goblin(
    Name = "саиндиль",
    Hp = 295,
    Mana=0,
    inventory=[],
    strength=13, 
    agility=7,   
    armor=11,  
    level=4,
    perception = 1 , 
    skill1="колющий",  
    skill2="колющий",  
    skill3="пронзающий", 
    demage=19 ,
    head=     85, 
    torso=    110, 
    left_leg= 45, 
    right_leg=65, 
    right_arm=75, 
    left_arm= 75
)

barmotun = Goblin(
    Name = "бармотун",
    Hp = 225,
    Mana=0,
    inventory=[],
    strength=11, 
    agility=9,   
    armor=25,  
    level=6,
    perception = 8, 
    skill1="режущий-дробящий",  
    skill2="разрывающий",  
    skill3="пронзающий", 
    demage=25 ,
    head=     95, 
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
    demage=25 ,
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
    armor=25,  
    level=7,
    perception = 7 , 
    skill1="режущий",  
    skill2="колющий",  
    skill3="колющий-огненный", 
    demage=30 ,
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
    strength=11, 
    agility=8,   
    armor=15,  
    level=5,
    perception = 9 , 
    skill1="кусающий",  
    skill2="кусающий",  
    skill3="когти", 
    demage=45 ,
    head=     120, 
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
    strength=9, 
    agility=9,   
    armor=11,  
    level=4,
    perception = 5 , 
    skill1="колющий",  
    skill2="колющий",  
    skill3="пронзающий", 
    demage=25 ,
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
    strength=9, 
    agility=7,   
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


                      

guard1 = Goblin(
    Name = "гвардеец старейшына",
    Hp = 350,
    Mana=0,
    inventory=[],
    strength=16, 
    agility=7,   
    armor= 35 ,  
    level= 10,
    perception = 10 , 
    skill1="колюще-дробящий",  
    skill2="разрывающий",  
    skill3="пронзающий", 
    demage=30 ,
    head=     120, 
    torso=    170, 
    left_leg= 110, 
    right_leg=110, 
    right_arm=110, 
    left_arm= 110
)
    
guard2 = Goblin(
    Name = "гвардеец",
    Hp = 220,
    Mana=0,
    inventory=[],
    strength=8, 
    agility=8,   
    armor=20,  
    level=7,
    perception = 5 , 
    skill1="режущий",  
    skill2="колюще-дробящий",  
    skill3="пронзающий", 
    demage=25 ,
    head=     110, 
    torso=    135, 
    left_leg= 100, 
    right_leg=100, 
    right_arm=100, 
    left_arm= 100
)
    
inquisitor = Goblin(
    Name = "инквезитор",
    Hp = 350,
    Mana=0,
    inventory=[],
    strength=11, 
    agility=8,   
    armor=18,  
    level=10,
    perception = 5 , 
    skill1="режущий",  
    skill2="колющий",  
    skill3="пронзающий", 
    demage=30 ,
    head=     120, 
    torso=    150, 
    left_leg= 110, 
    right_leg=110, 
    right_arm=110, 
    left_arm= 110
)

streg1 = Goblin(
    Name = "легионер 1",
    Hp = 150,
    Mana=0,
    inventory=[],
    strength= 6, 
    agility=5,   
    armor=20,  
    level=5,
    perception = 4 , 
    skill1="режущий",  
    skill2="колющий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     80, 
    torso=    110, 
    left_leg= 90, 
    right_leg=90, 
    right_arm=90, 
    left_arm= 90
)

streg2 = Goblin(
    Name = "легионер 2",
    Hp = 150,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=5,   
    armor=20,  
    level=5,
    perception = 4 , 
    skill1="режущий",  
    skill2="колющий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     80, 
    torso=    110, 
    left_leg= 90, 
    right_leg=90, 
    right_arm=90, 
    left_arm= 90
)

mutant_boss =Goblin(
    Name = "орк мутант",
    Hp = 450,
    Mana=0,
    inventory=[],
    strength=21, 
    agility=10,   
    armor=45,  
    level= 12,
    perception = 9 , 
    skill1="разрывающий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     210, 
    torso=    300, 
    left_leg= 230, 
    right_leg=230, 
    right_arm= 190, 
    left_arm=  190
)

skelet1 = Goblin(
    Name = "скелет 1",
    Hp = 110,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=4,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     70, 
    torso=    100, 
    left_leg= 80, 
    right_leg=80, 
    right_arm=85, 
    left_arm= 85
)

skelet2 = Goblin(
    Name = "скелет 2",
    Hp = 110,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=5,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=27 ,
    head=     70, 
    torso=    100, 
    left_leg= 80, 
    right_leg=80, 
    right_arm=85, 
    left_arm= 85
)

skelet3 = Goblin(
    Name = "скелет 3",
    Hp = 110,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=4,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     70, 
    torso=    100, 
    left_leg= 80, 
    right_leg=80, 
    right_arm=85, 
    left_arm= 85
)

skelet4 = Goblin(
    Name = "скелет 4",
    Hp = 110,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=5,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     70, 
    torso=    100, 
    left_leg= 80, 
    right_leg=80, 
    right_arm=85, 
    left_arm= 85
)

skelet5 = Goblin(
    Name = "скелет 5",
    Hp = 110,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=4,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     70, 
    torso=    100, 
    left_leg= 80, 
    right_leg=80, 
    right_arm=85, 
    left_arm= 85
)

skelet6 = Goblin(
    Name = "скелет 6",
    Hp = 110,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=5,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     70, 
    torso=    100, 
    left_leg= 80, 
    right_leg=80, 
    right_arm=85, 
    left_arm= 85
)




goblin_couz1 = Goblin(
    Name = "арчи",
    Hp = 200,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=6,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     90, 
    torso=    120, 
    left_leg= 90, 
    right_leg=90, 
    right_arm=85, 
    left_arm= 85
)

goblin_couz2 = Goblin(
    Name = "бальт",
    Hp = 200,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=6,   
    armor=15,  
    level= 5,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=22 ,
    head=     90, 
    torso=    120, 
    left_leg= 90, 
    right_leg=90, 
    right_arm=85, 
    left_arm= 85
)

goblin_couz3 = Goblin(
    Name = "хорганд",
    Hp = 250,
    Mana=0,
    inventory=[],
    strength=6, 
    agility=9,   
    armor=15,  
    level= 4,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=25 ,
    head=     10, 
    torso=    130, 
    left_leg= 90, 
    right_leg=90, 
    right_arm=95, 
    left_arm= 95
)

goblin_couz4 = Goblin(
    Name = "садоми",
    Hp = 190,
    Mana=0,
    inventory=[],
    strength=4, 
    agility=9,   
    armor=15,  
    level= 6,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     90, 
    torso=    120, 
    left_leg= 90, 
    right_leg=90, 
    right_arm=85, 
    left_arm= 85
)

goblin_couz5 = Goblin(
    Name = "булкинс",
    Hp = 200,
    Mana=0,
    inventory=[],
    strength=7, 
    agility=8,   
    armor=15,  
    level= 7,
    perception = 1 , 
    skill1="режущий",  
    skill2="дробящий",  
    skill3="колюще-дробящий", 
    demage=20 ,
    head=     90, 
    torso=    120, 
    left_leg= 90, 
    right_leg=90, 
    right_arm=85, 
    left_arm= 85
)






goblin_couz10 = Goblin(
    Name="грим",
    Hp=185,
    Mana=0,
    inventory=[],
    strength=7,
    agility=4,
    armor=14,
    level=3,
    perception=2,
    skill1="дробящий",
    skill2="режущий",
    skill3="разрывающий",
    demage=19,
    head=85,
    torso=115,
    left_leg=85,
    right_leg=85,
    right_arm=80,
    left_arm=80
)

goblin_couz11 = Goblin(
    Name="шнырь",
    Hp=160,
    Mana=0,
    inventory=[],
    strength=5,
    agility=7,
    armor=11,
    level=2,
    perception=3,
    skill1="колющий",
    skill2="пронзающий",
    skill3="разрывающий",
    demage=17,
    head=70,
    torso=100,
    left_leg=80,
    right_leg=80,
    right_arm=75,
    left_arm=75
)

goblin_couz12 = Goblin(
    Name="мок",
    Hp=210,
    Mana=0,
    inventory=[],
    strength=8,
    agility=3,
    armor=17,
    level=5,
    perception=1,
    skill1="режущий",
    skill2="дробящий",
    skill3="режущий-дробящий",
    demage=24,
    head=95,
    torso=125,
    left_leg=95,
    right_leg=95,
    right_arm=90,
    left_arm=90
)

goblin_couz13 = Goblin(
    Name="жаб",
    Hp=170,
    Mana=0,
    inventory=[],
    strength=4,
    agility=6,
    armor=10,
    level=4,
    perception=4,
    skill1="огненный",
    skill2="колющий",
    skill3="пронзающий",
    demage=20,
    head=75,
    torso=100,
    left_leg=78,
    right_leg=78,
    right_arm=72,
    left_arm=72
)

goblin_couz14 = Goblin(
    Name="тыркун",
    Hp=155,
    Mana=0,
    inventory=[],
    strength=6,
    agility=8,
    armor=9,
    level=3,
    perception=3,
    skill1="пронзающий",
    skill2="колющий",
    skill3="колюще-дробящий",
    demage=18,
    head=68,
    torso=92,
    left_leg=74,
    right_leg=74,
    right_arm=70,
    left_arm=70
)

goblin_couz15 = Goblin(
    Name="брум",
    Hp=195,
    Mana=0,
    inventory=[],
    strength=6,
    agility=5,
    armor=13,
    level=4,
    perception=2,
    skill1="дробящий",
    skill2="режущий-дробящий",
    skill3="огненный",
    demage=21,
    head=88,
    torso=118,
    left_leg=86,
    right_leg=86,
    right_arm=82,
    left_arm=82
)

barmotun2 = Goblin(
    Name = "бармотун",
    Hp = 225,
    Mana=0,
    inventory=[],
    strength=11, 
    agility=10,   
    armor=25,  
    level=6,
    perception = 8, 
    skill1="режущий-дробящий",  
    skill2="разрывающий",  
    skill3="пронзающий", 
    demage=25 ,
    head=     95, 
    torso=    120, 
    left_leg= 75, 
    right_leg=75, 
    right_arm=80, 
    left_arm= 80
)



streg10 = Goblin(
    Name="легионер 1",
    Hp=160,
    Mana=0,
    inventory=[],
    strength=7,
    agility=4,
    armor=22,
    level=5,
    perception=3,
    skill1="колющий",
    skill2="дробящий",
    skill3="режущий",
    demage=21,
    head=85,
    torso=115,
    left_leg=90,
    right_leg=90,
    right_arm=88,
    left_arm=88
)

streg11 = Goblin(
    Name="легионер 2",
    Hp=150,
    Mana=0,
    inventory=[],
    strength=6,
    agility=5,
    armor=20,
    level=5,
    perception=4,
    skill1="режущий",
    skill2="колющий",
    skill3="колюще-дробящий",
    demage=20,
    head=80,
    torso=110,
    left_leg=90,
    right_leg=90,
    right_arm=90,
    left_arm=90
)

streg12 = Goblin(
    Name="капрал гарон",
    Hp=170,
    Mana=0,
    inventory=[],
    strength=8,
    agility=4,
    armor=24,
    level=6,
    perception=3,
    skill1="режущий-дробящий",
    skill2="колющий",
    skill3="пронзающий",
    demage=23,
    head=90,
    torso=120,
    left_leg=95,
    right_leg=95,
    right_arm=92,
    left_arm=92
)

streg13 = Goblin(
    Name="стражник вальд",
    Hp=145,
    Mana=0,
    inventory=[],
    strength=5,
    agility=6,
    armor=18,
    level=4,
    perception=5,
    skill1="огненный",
    skill2="колющий",
    skill3="разрывающий",
    demage=19,
    head=78,
    torso=108,
    left_leg=88,
    right_leg=88,
    right_arm=85,
    left_arm=85
)

streg14 = Goblin(
    Name="воин орденский",
    Hp=180,
    Mana=0,
    inventory=[],
    strength=9,
    agility=3,
    armor=20,
    level=6,
    perception=2,
    skill1="дробящий",
    skill2="режущий-дробящий",
    skill3="колюще-дробящий",
    demage=26,
    head=95,
    torso=125,
    left_leg=100,
    right_leg=100,
    right_arm=95,
    left_arm=95
)

streg15 = Goblin(
    Name="лейтенант дерн",
    Hp=165,
    Mana=0,
    inventory=[],
    strength=7,
    agility=5,
    armor=21,
    level=5,
    perception=4,
    skill1="пронзающий",
    skill2="режущий",
    skill3="огненный",
    demage=22,
    head=85,
    torso=115,
    left_leg=92,
    right_leg=92,
    right_arm=90,
    left_arm=90
)

guard3 = Goblin(
    Name = "гвардеец старейшына",
    Hp = 350,
    Mana=0,
    inventory=[],
    strength=16, 
    agility=12,   
    armor= 35 ,  
    level= 10,
    perception = 10 , 
    skill1="колюще-дробящий",  
    skill2="разрывающий",  
    skill3="пронзающий", 
    demage=30 ,
    head=     120, 
    torso=    170, 
    left_leg= 110, 
    right_leg=110, 
    right_arm=110, 
    left_arm= 110
)













