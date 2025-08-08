import json
from random import *
from time import *
import copy

from klasu import *
from sozdanie_heroi import *

def print_hp_bars_parts(team_1, team_2, bar_length=20):
    parts_order = ["head", "torso", "right_arm", "left_arm", "right_leg", "left_leg"]
    part_names = {
        "head": "голова",
        "torso": "торс",
        "right_arm": "п.рука",
        "left_arm": "л.рука",
        "right_leg": "п.нога",
        "left_leg": "л.нога"
    }

    # Цвета ANSI
    GREEN = "\033[92m"   # ярко-зеленый
    YELLOW = "\033[93m"  # ярко-желтый
    RED = "\033[91m"     # ярко-красный
    RESET = "\033[0m"    # сброс цвета

    max_name_len_1 = max((len(g.Name) for g in team_1), default=0)
    max_name_len_2 = max((len(g.Name) for g in team_2), default=0)
    col1_width = max_name_len_1 + bar_length + 12
    col2_width = max_name_len_2 + bar_length + 12

    print(f"{'СОЮЗНИКИ':<{col1_width}}  |  {'ПРОТИВНИКИ':<{col2_width}}")
    print("-" * col1_width + "----" + "-" * col2_width)

    max_len = max(len(team_1), len(team_2))

    for i in range(max_len):
        g1 = team_1[i] if i < len(team_1) else None
        g2 = team_2[i] if i < len(team_2) else None

        for j, part in enumerate(parts_order):
            # Левая колонка
            if g1:
                curr = g1.body_parts.get(part, 0)
                maxp = g1.body_parts_max.get(part, 1)
                ratio = max(curr / maxp, 0) if maxp > 0 else 0
                filled = int(ratio * bar_length)

                # Выбор цвета по уровню HP
                if ratio > 0.5:
                    color = GREEN
                elif ratio > 0.15:
                    color = YELLOW
                else:
                    color = RED

                bar = color + "█" * filled + RESET + "-" * (bar_length - filled)
                name_or_part = f"{g1.Name}" if j == 0 else f"{part_names[part]}"
                col1 = f"{name_or_part:<{max_name_len_1}} [{bar}] {curr}/{maxp}"
            else:
                col1 = " " * col1_width

            # Правая колонка
            if g2:
                curr = g2.body_parts.get(part, 0)
                maxp = g2.body_parts_max.get(part, 1)
                ratio = max(curr / maxp, 0) if maxp > 0 else 0
                filled = int(ratio * bar_length)

                if ratio > 0.5:
                    color = GREEN
                elif ratio > 0.15:
                    color = YELLOW
                else:
                    color = RED

                bar = color + "█" * filled + RESET + "-" * (bar_length - filled)
                name_or_part = f"{g2.Name}" if j == 0 else f"{part_names[part]}"
                col2 = f"{name_or_part:<{max_name_len_2}} [{bar}] {curr}/{maxp}"
            else:
                col2 = ""

            print(f"{col1:<{col1_width}}  |  {col2:<{col2_width}}")

        print("-" * col1_width + "----" + "-" * col2_width)



GREEN = '\033[92m'
ORANGE = '\033[38;5;208m'
RESET = '\033[0m'

mob_hp_partss1 = heroi_igr.body_parts



def fight_ydar_1goblina(goblin_1_ataker, goblin_2_defendor  ):
    global input_stoiki , blok_shilt
    print("╔═════════════════════════ АТАКА ИГРОКА ════════════════════════╗") 
    print(f"║ Атакует: 🗡️ {goblin_1_ataker.Name}")
    print(f"║ Противник: 🛡️ {goblin_2_defendor.Name}")
    print("║---------------------------------------------------------------║")
    sleep(1)    
    #------------урон расчет1------------------------------------------------
    if input_stoiki == 5:
        print("║расчет урона заклинание:")
        random_modifiket_damage = vumor_spel.damage_magia + (heroi_igr.Intelligence * 2)
        random_modifiket_damage_ful = vumor_spel.damage_magia + (heroi_igr.Intelligence * 2)
        damage_ataker = vumor_spel.damage_magia + (heroi_igr.Intelligence * 2)
    else:
        random_modifiket_damage = (goblin_1_ataker.strength + goblin_1_ataker.agility) / 5 + (goblin_1_ataker.demage / 2) # минемальный показатель урона
        random_modifiket_damage_ful = goblin_1_ataker.demage + ((goblin_1_ataker.strength + goblin_1_ataker.agility) / 2) # максемальный показатель урона
        damage_ataker = randint(int(random_modifiket_damage), int(random_modifiket_damage_ful)) +  randint(goblin_1_ataker.agility , (goblin_1_ataker.strength + goblin_1_ataker.agility))  # итоговый урон
    
    if kol_ataka_voina :
        print("║ урон снижен")
        damage_ataker = damage_ataker * 0.55

    #------------урон расчет2-------------------------------------------------


    if randint(1 , 21) >= 20 : # криты
        damage_ataker += random_modifiket_damage
        print(f"║Kрит: {damage_ataker}")

    if input_stoiki == 5:
        pass
    else:
        if goblin_1_ataker.body_parts["right_arm"] <= 0 or goblin_1_ataker.body_parts["left_arm"] <= 0: # отсутствме рук урон снижен
            damage_ster = damage_ataker
            damage_ataker /= 2
            print(f"║{goblin_1_ataker.Name} ранен урон снижен:{damage_ataker} , исходный урон:{damage_ster}"  )

    #------------вывидение шансов попадания-------------------------------------------------

    defendor_agility2 = randint(7 , 10) + goblin_2_defendor.agility + goblin_2_defendor.level
    successful_rolls = 0
    spisok_shansov_popad = [15 , 21 , 18 , 18 , 17 , 17]
    spisok_prcent_popad = []

    if input_stoiki == 5:
        for max_roll in spisok_shansov_popad:
            successful_rolls = 0
            total_rolls = max_roll  

            for roll in range(1, max_roll + 1):
                if roll + goblin_1_ataker.perception + goblin_1_ataker.level >= defendor_agility2:
                    successful_rolls += 1

            shans_popadania = successful_rolls / total_rolls * 100
            spisok_prcent_popad.append(shans_popadania)
    else:
        for max_roll in spisok_shansov_popad:
            successful_rolls = 0
            total_rolls = max_roll  

            for roll in range(1, max_roll + 1):
                if roll + goblin_1_ataker.agility + goblin_1_ataker.level >= defendor_agility2:
                    successful_rolls += 1

            shans_popadania = successful_rolls / total_rolls * 100
            spisok_prcent_popad.append(shans_popadania)
   
    if input_stoiki == 5:
        skill = vumor_spel.skil_magia
    else:
        skill = choice([goblin_1_ataker.skill1, goblin_1_ataker.skill2, goblin_1_ataker.skill3]) # выбор типа атаки

    print(f"║💥Урон:{damage_ataker}║{random_modifiket_damage + goblin_1_ataker.agility}|{random_modifiket_damage_ful + (goblin_1_ataker.strength + goblin_1_ataker.agility)}")

    part_choice = input(
            f"║ 1 - голова {round(spisok_prcent_popad[0], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 0.9, 1)}\n"
            f"║ 2 - торс {round(spisok_prcent_popad[1], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.6, 1)}\n"
            f"║ 3 - левая рука {round(spisok_prcent_popad[2], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.1, 1)}\n"
            f"║ 4 - правая рука {round(spisok_prcent_popad[3], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.1, 1)}\n"
            f"║ 5 - левая нога {round(spisok_prcent_popad[4], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.2, 1)}\n"
            f"║ 6 - правая нога {round(spisok_prcent_popad[5], 1)}% | броня конечности: {round(goblin_2_defendor.armor * 1.2, 1)}\n"
            f"║ > "
        ) 
    
    #------------расчет шансов попадания-------------------------------------------------       
    if part_choice == "1":
        part = "head"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"║выбрано:|{ataker_agility1}|")
            else:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"║выбрано:|{ataker_agility1}|")
        else:
            if  input_stoiki == 5:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.perception + goblin_1_ataker.level    
            else:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 0.9

    elif part_choice == "2":
        part = "torso"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"║выбрано:|{ataker_agility1}|")
            else:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"║выбрано:|{ataker_agility1}|")
        else:   
            if  input_stoiki == 5:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.perception + goblin_1_ataker.level    
            else:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.6

    elif part_choice == "3":
        part = "left_arm"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"║выбрано:|{ataker_agility1}|")
            else:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"║выбрано:|{ataker_agility1}|")
        else:   
            if  input_stoiki == 5:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.perception + goblin_1_ataker.level    
            else:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.1

    elif part_choice == "4":
        part = "right_arm"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"║выбрано:|{ataker_agility1}|")
            else:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"║выбрано:|{ataker_agility1}|")
        else:   
            if  input_stoiki == 5:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.perception + goblin_1_ataker.level    
            else:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.1

    elif part_choice == "5":
        part = "left_leg"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"║выбрано:|{ataker_agility1}|")
            else:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"║выбрано:|{ataker_agility1}|")
        else:   
            if  input_stoiki == 5:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.perception + goblin_1_ataker.level    
            else:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.2

    elif part_choice == "6":
        part = "right_leg"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"║выбрано:|{ataker_agility1}|")
            else:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"║выбрано:|{ataker_agility1}|")
        else:   
            if  input_stoiki == 5:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.perception + goblin_1_ataker.level    
            else:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.2
    else:
        part = "torso"
        if input_stoiki == 3:
            ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            ataker_agility2 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
            if ataker_agility1 >= ataker_agility2:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                print(f"║выбрано:|{ataker_agility1}|")
            else:
                print("║---------------------------------------------------------------║")
                print(f"║атака с преимушеством: {ataker_agility1}:{ataker_agility2}")
                ataker_agility1 = ataker_agility2
                print(f"║выбрано:|{ataker_agility1}|")
        else:   
            if  input_stoiki == 5:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.perception + goblin_1_ataker.level    
            else:
                ataker_agility1 = randint(1, 15) + goblin_1_ataker.agility + goblin_1_ataker.level
        armor_block_1 = goblin_2_defendor.armor * 1.6
        

    if heroi_igr.Background == 4 or heroi_igr.Background == 2:
        voin_plus = randint(1 , 4)
        ataker_agility1 += voin_plus
        print(f"║Преимущество класса: Воин / Следопыт")
        print(f"║ └─ 🎯 Бонус к попаданию: {voin_plus:<3}")
    
    if input_stoiki == 6:
        while True:
            print("║", umenie.Name_umenia )
            
            current_res = getattr(goblin_1_ataker, umenie.zatratu_umenia, None)
            if current_res is None:
                print(f"║ Ошибка: у атакующего нет ресурса '{umenie.zatratu_umenia}'")
                break
            
            print(f"║ {umenie.zatratu_umenia}: {current_res}")
            
            try:
                zatrata = int(input(
                    f"║ Введите затраты {umenie.zatratu_umenia} (от {umenie.shag_tratu} до 50, шаг {umenie.shag_tratu}). "
                    f"Базовый урон {umenie.zavisimost}d{umenie.damage_umenia} + {umenie.mini_d_yron}d{umenie.damage_umenia} "
                    f"за каждые {umenie.shag_tratu} {umenie.zatratu_umenia}: (0 - выход) "
                ))
            except ValueError:
                print("║ Ошибка: введите число!")
                continue
            if zatrata == 0:
                break
            elif zatrata > 50:
                print("║ число больше 50")
                continue
            elif zatrata < umenie.shag_tratu:
                print(f"║ число меньше {umenie.shag_tratu} ")
                continue
            elif zatrata % umenie.shag_tratu != 0:
                print(f"║ Число должно быть кратно {umenie.shag_tratu}")
                continue

            if current_res < zatrata:
                print("║ Недостаточно ресурса для применения умения.")
                continue

            setattr(goblin_1_ataker, umenie.zatratu_umenia, current_res - zatrata)

            bonus_umenia = 0
            bonus_cubes = zatrata // umenie.shag_tratu
            bonus_cubes = bonus_cubes * umenie.mini_d_yron

            for _ in range(umenie.zavisimost + bonus_cubes):
                bonus_umenia += randint(1, umenie.damage_umenia)
            

            damage_ataker += bonus_umenia
            skill = umenie.spec_sposob
            print(f"║ ⚔️  {umenie.Name_umenia}: {bonus_umenia}")
            break  

    #------------расчет типов урона-------------------------------------------------
    print("║---------------------------------------------------------------║")
    print(f"║ 🎯 Удар по: {part}")
    print(f"║ ⚔️  Тип урона: {skill}") 
    print(f"║ ⚔️  Урон: {damage_ataker}")  
    sleep(1)

    if skill == "колющий":
        armor_block = armor_block_1 * 0.8
    elif skill == "режущий":
        armor_block = armor_block_1 * 0.9
    elif skill == "дробящий":
        armor_block = armor_block_1 * 0.65

    elif skill == "огненный":
        armor_block = armor_block_1 * 0.3
    elif skill == "ледяной":
        armor_block = armor_block_1 * 0.6
    elif skill == "кислотный":
        armor_block = armor_block_1 * 0.5
    elif skill == "електрический":
        armor_block = armor_block_1 * 0.2
    elif skill == "псионический":
        armor_block = armor_block_1 * 0
    elif skill == "лучевой":
        armor_block = armor_block_1 * 0.2


    elif skill == "пронзающий":
        armor_block = armor_block_1 * 0.6
        damage_ataker += randint(1, 4)
    elif skill == "разрывающий":
        armor_block = armor_block_1 * 0.8
        damage_ataker += randint(1, 4)

    elif skill == "колюще-дробящий":
        armor_block = armor_block_1 * 0.55
    elif skill == "режущий-дробящий":
        armor_block = armor_block_1 * 0.6

    elif skill == "режущий-огненный":
        armor_block = armor_block_1 * 0.45
    elif skill == "колющий-огненный":
        armor_block = armor_block_1 * 0.35
    elif skill == "режущий-дробящий-огненный":
        armor_block = armor_block_1 * 0.4

    elif skill == "кусающий":
        armor_block = armor_block_1 * 0.7
        damage_ataker += randint(1, 8)
    elif skill == "когти":
        armor_block = armor_block_1 * 0.9


    elif skill == "блок":
        armor_block = armor_block_1 
        blok_shilt = 1
    else:
        print("Тип урона не распознан.")
        armor_block = armor_block_1

    print(f"║ 🛡️  Эффективная броня: {round(armor_block, 2)}")
    print("║---------------------------------------------------------------║")

    #------------нанесение урона-------------------------------------------------
    
    if ataker_agility1 >= defendor_agility2:

        print(f"║💥 попадание {goblin_1_ataker.Name}:{ataker_agility1} , {goblin_2_defendor.Name}:{defendor_agility2}")
        real_damage = max(damage_ataker - armor_block, 0)
        goblin_2_defendor.Hp = max(goblin_2_defendor.Hp - round(real_damage, 0), 0)
        goblin_2_defendor.body_parts[part] = max(goblin_2_defendor.body_parts[part] - round(real_damage, 0), 0)
        print(f"║❤️  урон по здоровью: {real_damage}")
        print(f"║❤️  текущее здоровье {goblin_2_defendor.Name}: {goblin_2_defendor.Hp} , {part}: {goblin_2_defendor.body_parts[part]}/{goblin_2_defendor.body_parts_max[part]}")
    else:
        print("║---------------------------------------------------------------║")
        print(f"║❌ промах {goblin_1_ataker.Name}:{ataker_agility1} , {goblin_2_defendor.Name}:{defendor_agility2}")
    print("╚═══════════════════════════════════════════════════════════════╝\n")
    sleep(2)

def fight_ydar_2goblina(goblin_1_defendor, goblin_2_ataker  , blok_shilt):
    global input_stoiki
    print("╔════════════════════════════ Атака ════════════════════════════╗")
    print(f"║ Атакует: 🗡️ {goblin_2_ataker.Name}")
    print(f"║ Противник: 🛡️ {goblin_1_defendor.Name}")
    print("║---------------------------------------------------------------║")

    #------------урон расчет1-------------------------------------------------
    random_modifiket_damage = (goblin_2_ataker.strength + goblin_2_ataker.agility ) / 5 + (goblin_2_ataker.demage / 2) # минемальный показатель урона
    random_modifiket_damage_ful = goblin_2_ataker.demage + ((goblin_2_ataker.strength + goblin_2_ataker.agility) / 2) # максемальный показатель урона
    damage_ataker = goblin_2_ataker.demage + randint(int(random_modifiket_damage), int(random_modifiket_damage_ful)) + (randint(goblin_2_ataker.agility , (goblin_2_ataker.strength + goblin_2_ataker.agility ))) # итоговый урон
    #------------урон расчет2-------------------------------------------------

    if randint(1, 21) >= 20: # крит
        damage_ataker += random_modifiket_damage
        print(f"║Kрит: {damage_ataker}")
    
    if goblin_2_ataker.body_parts["right_arm"] <= 0 or goblin_2_ataker.body_parts["left_arm"] <= 0:
        damage_start = damage_ataker
        damage_ataker /= 2
        print(f"║{goblin_2_ataker.Name} ранен, урон снижен: {damage_ataker}, исходный урон: {damage_start}")

    skill = choice([goblin_2_ataker.skill1, goblin_2_ataker.skill2, goblin_2_ataker.skill3])
    part = choice(list(goblin_1_defendor.body_parts.keys()))
    print(f"║ 🎯 Цель: {part}")
    print(f"║ ⚔️ Тип атаки: {skill}")
    print(f"║ 📊 Урон по броне: {round(damage_ataker, 2)}||{goblin_2_ataker.demage + random_modifiket_damage + goblin_2_ataker.agility}║{goblin_2_ataker.demage + random_modifiket_damage_ful + (goblin_2_ataker.strength + goblin_2_ataker.agility )}")
    #------------тип урона-------------------------------------------------

    if skill == "колющий":
        armor_block = goblin_1_defendor.armor * 0.8
    elif skill == "режущий":
        armor_block = goblin_1_defendor.armor * 0.9
    elif skill == "дробящий":
        armor_block = goblin_1_defendor.armor * 0.65

    elif skill == "огненный":
        armor_block = goblin_1_defendor.armor * 0.1

    elif skill == "пронзающий":
        armor_block = goblin_1_defendor.armor * 0.6
        damage_ataker += randint(1, 4)
    elif skill == "разрывающий":
        armor_block = goblin_1_defendor.armor * 0.8
        damage_ataker += randint(1, 4)

    elif skill == "колюще-дробящий":
        armor_block = goblin_1_defendor.armor * 0.55
    elif skill == "режущий-дробящий":
        armor_block = goblin_1_defendor.armor * 0.6

    elif skill == "режущий-огненный":
        armor_block = goblin_1_defendor.armor * 0.4
    elif skill == "колющий-огненный":
        armor_block = goblin_1_defendor.armor * 0.3
    elif skill == "режущий-дробящий-огненный":
        armor_block = goblin_1_defendor.armor * 0.2

    elif skill == "кусающий":
        armor_block = goblin_1_defendor.armor * 0.7
        damage_ataker += randint(1, 8)
    elif skill == "когти":
        armor_block = goblin_1_defendor.armor * 0.9


    elif skill == "блок":
        # Оставим как есть
        armor_block = goblin_1_defendor.armor * 0.7
    else:
        print("Тип урона не распознан.")
        armor_block = goblin_1_defendor.armor

    print(f"║ 🛡️ Эффективная броня: {round(armor_block, 2)}")
    print("║---------------------------------------------------------------║")

    #------------просчет ловкости-------------------------------------------------
    if input_stoiki == 2 or blok_shilt == 1:
        blok_shilt = 0
        armor_block = armor_block + goblin_1_defendor.agility 
        defendor_agility2 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        defendor_agility1 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        if defendor_agility2 >= defendor_agility1:
            print(f"║помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"║выбрано:|{defendor_agility2}|")
            print("║---------------------------------------------------------------║")
        else:
            print(f"║помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"║выбрано:|{defendor_agility1}|")
            print("║---------------------------------------------------------------║")
            defendor_agility2 = defendor_agility1

    if input_stoiki == 4 or (vumor_spel and vumor_spel.name_magia == "Сбивание мысли"):
        defendor_agility2 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        defendor_agility1 = randint(5, 20) + goblin_1_defendor.agility  + goblin_1_defendor.level
        if defendor_agility2 >= defendor_agility1:
            print(f"║помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"║выбрано:|{defendor_agility2}|")
            print("║---------------------------------------------------------------║")
        else:
            print(f"║помеха:{defendor_agility2}:{defendor_agility1}")
            print(f"║выбрано:|{defendor_agility1}|")
            print("║---------------------------------------------------------------║")
            defendor_agility2 = defendor_agility1
    else:
        defendor_agility2 = randint(5, 20) + goblin_1_defendor.agility + goblin_1_defendor.level

    ataker_agility1 = randint(1, 20) + goblin_2_ataker.agility + goblin_2_ataker.level

    #------------вывод расчет урона -------------------------------------------------
    if ataker_agility1 >= defendor_agility2:
        real_damage = max(damage_ataker - armor_block, 0)
        goblin_1_defendor.Hp = max(goblin_1_defendor.Hp - round(real_damage), 0)
        goblin_1_defendor.body_parts[part] = max(goblin_1_defendor.body_parts[part] - round(real_damage), 0)
        print(f"║💥 Урон по здоровью: {real_damage}")
        print(f"║❤️  Текущее здоровье {goblin_1_defendor.Name}: {goblin_1_defendor.Hp}, {part}: {goblin_1_defendor.body_parts[part]}/{goblin_1_defendor.body_parts_max[part]}")
    else:
        print(f"║❌ Промах |{goblin_2_ataker.Name}||{ataker_agility1}| : |{goblin_1_defendor.Name}||{defendor_agility2}|")

    print("╚═══════════════════════════════════════════════════════════════╝")
    sleep(1)

def is_alive(goblin):
    return goblin.Hp > 0 and goblin.body_parts["head"] > 0 and goblin.body_parts["torso"] > 0

def scukl_fight(team_1, team_2):
    global control_player, input_stoiki , vumor_spel , kol_ataka_voina , umenie
    control_player = input("взять управление на себя:'да' ")

    mob_hp_parts_all = {g: g.body_parts.copy() for g in team_1 + team_2}
    input_stoiki = 1
    stamina = heroi_igr.Stamina
    mana_start = heroi_igr.Mana
    blok_shilt = 0
    vumor_spel = None

    deistvie = False
    bonus_deistvie = False
    kol_ataka_voina = False
    while True:
        print("======================= Новый раунд =============================")
        sleep(2)

        # Удаление мертвых
        team_1 = [g for g in team_1 if is_alive(g)]
        team_2 = [g for g in team_2 if is_alive(g)]

        #for i, ally in enumerate(team_1):
        #    if ally.Name == heroi_igr.Name:
        #        team_1[i] = heroi_igr
        #        break
        if not team_1:
            print("Все бойцы из команды 1 пали! Победа команды 2!")
            heroi_igr.Stamina = stamina
            heroi_igr.Mana = mana_start
            break
        if not team_2:
            print("Все бойцы из команды 2 пали! Победа команды 1!")
            heroi_igr.Stamina = stamina
            heroi_igr.Mana = mana_start
            break

        # Вывод состава
        print("Состав команды 1:")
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
            deistvie = True
            bonus_deistvie = True
            sleep(3)
########################################################################################## команда игрока ход
            for attacker in team_1: # удар игрока
                if hasattr(attacker, 'Background') and hasattr(heroi_igr, 'Background'):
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
                        while True :
                            action_symbol       = f"{GREEN}●{RESET}" if deistvie else f"{GREEN}○{RESET}"
                            bonus_action_symbol = f"{ORANGE}●{RESET}" if bonus_deistvie else f"{ORANGE}○{RESET}"
                            ACTION_CIRCLE = f"{GREEN}●{RESET}"
                            BONUS_CIRCLE = f"{ORANGE}●{RESET}"
                            BOTH_CIRCLES = f"{GREEN}●{RESET}+{ORANGE}●{RESET}"
                            BOTHI_CIRCLES = f"{GREEN}●{RESET}-{ORANGE}●{RESET}"
                            print("╔════════════════════════════════════════════════════════════╗")
                            print("║                    ВЫБОР ДЕЙСТВИЯ ГЕРОЯ                    ║")
                            print("╠════════════════════════════════╦═══════════════════════════╣")
                            print(f"║ Действие: {action_symbol}  Бонусное: {bonus_action_symbol}       ║Выносливость: {heroi_igr.Stamina} Мана: {heroi_igr.Mana} ║")
                            print("╠════════════════════════════════╩═══════════════════════════╣")
                            print("║ Выберите действие:                                         ║")
                            print(f"║  1 - 🗡 Атакующая стойка        (-10 выносливости)   {BOTHI_CIRCLES}   ║")
                            print(f"║  2 - 🛡 Защитная стойка         (+30 выносливости)   {ACTION_CIRCLE}     ║")
                            print(f"║  3 - ⚔ С преимуществом         (-40 выносливости)   {BOTH_CIRCLES}    ║")
                            print(f"║  4 - ⚔ С помехой врагу         (-40 выносливости)   {BOTH_CIRCLES}    ║")
                            print(f"║  5 - ✨ Применить заклинание                        {ACTION_CIRCLE}      ║")
                            print(f"║  6 - 🎯 Применить умение                            {ACTION_CIRCLE}      ║")
                            print("║  7 - Закончить ход                                         ║")
                            print("╚════════════════════════════════════════════════════════════╝")
                            try:
                                input_stoiki = int(input("👉 Введите номер действия: "))
                            except ValueError:
                                print("❗ Ошибка: введите число от 1 до 6.")
                                input_stoiki = 1

                            if input_stoiki == 1 and heroi_igr.Stamina >= 10 : #kol_ataka_voina
                                if attacker.level >= 7:
                                    kol_ataka_voina_vubor = input("хотите использывать атаку бонусным действием: (да/нет) ")
                                    if kol_ataka_voina_vubor == "да" and bonus_deistvie:
                                        heroi_igr.Stamina -=10
                                        kol_ataka_voina = True
                                        if attacker.level >= 10:
                                            fight_ydar_1goblina(attacker, defender )
                                            fight_ydar_1goblina(attacker, defender )
                                        else:
                                            fight_ydar_1goblina(attacker, defender)
                                        kol_ataka_voina = False
                                        bonus_deistvie = False
                                    elif kol_ataka_voina_vubor   and deistvie:
                                        heroi_igr.Stamina -=10
                                        if attacker.level >= 5:
                                            fight_ydar_1goblina(attacker, defender )
                                            fight_ydar_1goblina(attacker, defender )
                                        else:
                                            fight_ydar_1goblina(attacker, defender)
                                        deistvie = False
                                    else:
                                        print("не хватает очков действия")
                                        sleep(2)
                                else:
                                    heroi_igr.Stamina -=10
                                    if attacker.level >= 5:
                                        fight_ydar_1goblina(attacker, defender )
                                        fight_ydar_1goblina(attacker, defender )
                                    else:
                                        fight_ydar_1goblina(attacker, defender)
                                    deistvie = False



                            elif input_stoiki == 2 and deistvie :
                                heroi_igr.Stamina += 30
                                deistvie = False

                            elif input_stoiki == 3 and heroi_igr.Stamina >= 40 and deistvie and bonus_deistvie :
                                heroi_igr.Stamina -=40
                                if attacker.level >= 10:
                                    fight_ydar_1goblina(attacker, defender)
                                    fight_ydar_1goblina(attacker, defender)
                                else:
                                    fight_ydar_1goblina(attacker, defender)
                                deistvie = False
                                bonus_deistvie = False
                                
                            elif input_stoiki == 4 and heroi_igr.Stamina >= 40 and deistvie:
                                heroi_igr.Stamina -=40
                                if attacker.level >= 5:
                                    fight_ydar_1goblina(attacker, defender)
                                    fight_ydar_1goblina(attacker, defender)
                                else:
                                    fight_ydar_1goblina(attacker, defender)
                                deistvie = False
                                bonus_deistvie = False

                            elif input_stoiki == 5 and deistvie :
                                for indx, spell in enumerate(magia_heroi, 1):
                                    print(f"{indx}. {spell.print_magia()}")
                                try:
                                    vibor_nomer = int(input("Выберите заклинание:\n> "))
                                    if 1 <= vibor_nomer <= len(magia_heroi):
                                        vumor_spel = magia_heroi[vibor_nomer - 1]
                                        vibrannoe_zaklinanie = vumor_spel

                                        if heroi_igr.Mana >= vibrannoe_zaklinanie.mana_zatrat:
                                            print(f"{attacker.Name} применяет заклинание: {vibrannoe_zaklinanie.name_magia}")
                                            fight_ydar_1goblina(attacker, defender)
                                            
                                            heroi_igr.Mana -= vibrannoe_zaklinanie.mana_zatrat
                                            deistvie = False
                                        else:
                                            print("Не хватает маны для этого заклинания.")
                                    else:
                                        print("Некорректный номер заклинания.")
                                except ValueError:
                                    print("Введите число.")


                            elif input_stoiki == 6:
                                print("Выберите умение:")
                                for indx, umenie in enumerate(ymenie_personag, 1):
                                    print(f"{indx}. {umenie.print_umenie()}")

                                try:
                                    vubor_umenia = int(input("Введите номер умения: "))
                                    if 1 <= vubor_umenia <= len(ymenie_personag):
                                        umenie = ymenie_personag[vubor_umenia - 1]  # исправление

                                        if umenie.trata_deistvia == "deistvie" and deistvie:
                                            fight_ydar_1goblina(attacker, defender)
                                            deistvie = False

                                        elif umenie.trata_deistvia == "bonus" and bonus_deistvie:
                                            kol_ataka_voina = True
                                            fight_ydar_1goblina(attacker, defender)
                                            bonus_deistvie = False
                                            kol_ataka_voina = False

                                        else:
                                            print(" Это действие уже использовано в этом ходу!")
                                    else:
                                        print("║ Неверный номер умения.")
                                except ValueError:
                                    print("║ Введите число.")


                            elif input_stoiki == 7:
                                print("ХОД ЗАКОНЧЕН")
                                sleep(1)
                                break
                            else:
                                pass

                    heroi_igr.Stamina += (10 + heroi_igr.Endurance * 2)

                else:  # удар союзника
                    print(f"Ходит союзник: {attacker.Name}")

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
                                if attacker.level >= 5:
                                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                                else:
                                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                        except Exception as e:
                            print(f"Неверный ввод, ход пропущен ({type(e)}).")

                    else:
                        # Авто-атака союзника
                        defender = choice(team_2)
                        if attacker.level >= 5:
                            fight_ydar_2goblina(defender, attacker,  blok_shilt)
                            fight_ydar_2goblina(defender, attacker,  blok_shilt)
                        else:
                            fight_ydar_2goblina(defender, attacker,  blok_shilt)
            print("--------------======================= ход групы закончен =============================--------------")
            sleep(2)

            for attacker in team_2: # атака противника ответка
                print("атакует противник")
                defender = choice(team_1)
                if attacker.level >= 5:
                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                else:
                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
            print("--------------======================= ход групы закончен =============================--------------")
            sleep(2)

        else: # ходит противник #############################################################################################################################
            print("------------------------------------------------------------------------------------------")
            print(f"Команда противника ходит первой (инициатива: {perception_team2} vs {perception_team1})")
            print("------------------------------------------------------------------------------------------")
            deistvie = True
            bonus_deistvie = True
            sleep(2)
            # удар 2 команды противника
            for attacker in team_2:
                print("атакует противник")
                defender = choice(team_1)
                if attacker.level >= 5:
                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                else:
                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
            print("======================= ход групы закончен =============================")
            sleep(1)
           
            for attacker in team_1: # ответка от нас
                if hasattr(attacker, 'Background') and hasattr(heroi_igr, 'Background'):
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
                            while True :
                                action_symbol       = f"{GREEN}●{RESET}" if deistvie else f"{GREEN}○{RESET}"
                                bonus_action_symbol = f"{ORANGE}●{RESET}" if bonus_deistvie else f"{ORANGE}○{RESET}"
                                ACTION_CIRCLE = f"{GREEN}●{RESET}"
                                BONUS_CIRCLE = f"{ORANGE}●{RESET}"
                                BOTH_CIRCLES = f"{GREEN}●{RESET}+{ORANGE}●{RESET}"
                                BOTHI_CIRCLES = f"{GREEN}●{RESET}-{ORANGE}●{RESET}"
                                print("╔════════════════════════════════════════════════════════════╗")
                                print("║                    ВЫБОР ДЕЙСТВИЯ ГЕРОЯ                    ║")
                                print("╠════════════════════════════════╦═══════════════════════════╣")
                                print(f"║ Действие: {action_symbol}  Бонусное: {bonus_action_symbol}       ║Выносливость: {heroi_igr.Stamina} Мана: {heroi_igr.Mana} ║")
                                print("╠════════════════════════════════╩═══════════════════════════╣")
                                print("║ Выберите действие:                                         ║")
                                print(f"║  1 - 🗡 Атакующая стойка        (-10 выносливости)   {BOTHI_CIRCLES}   ║")
                                print(f"║  2 - 🛡 Защитная стойка         (+30 выносливости)   {ACTION_CIRCLE}     ║")
                                print(f"║  3 - ⚔ С преимуществом         (-40 выносливости)   {BOTH_CIRCLES}    ║")
                                print(f"║  4 - ⚔ С помехой врагу         (-40 выносливости)   {BOTH_CIRCLES}    ║")
                                print(f"║  5 - ✨ Применить заклинание                        {ACTION_CIRCLE}      ║")
                                print(f"║  6 - 🎯 Применить умение                            {ACTION_CIRCLE}      ║")
                                print("║  7 - Закончить ход                                         ║")
                                print("╚════════════════════════════════════════════════════════════╝")

                                try:
                                    input_stoiki = int(input("Введите номер действия: "))
                                except ValueError:
                                    print("❗ Ошибка: введите число от 1 до 6.")
                                    input_stoiki = 1

                                if input_stoiki == 1 and heroi_igr.Stamina >= 10 : #kol_ataka_voina
                                    if attacker.level >= 7:
                                        kol_ataka_voina_vubor = input("хотите использывать атаку бонусным действием: (да/нет) ")
                                        if kol_ataka_voina_vubor == "да" and bonus_deistvie:
                                            heroi_igr.Stamina -=10
                                            kol_ataka_voina = True
                                            if attacker.level >= 10:
                                                fight_ydar_1goblina(attacker, defender )
                                                fight_ydar_1goblina(attacker, defender )
                                            else:
                                                fight_ydar_1goblina(attacker, defender)
                                            kol_ataka_voina = False
                                            bonus_deistvie = False
                                        elif kol_ataka_voina_vubor   and deistvie:
                                            heroi_igr.Stamina -=10
                                            if attacker.level >= 5:
                                                fight_ydar_1goblina(attacker, defender )
                                                fight_ydar_1goblina(attacker, defender )
                                            else:
                                                fight_ydar_1goblina(attacker, defender)
                                            deistvie = False
                                        else:
                                            print("не хватает очков действия")
                                            sleep(2)
                                    else:
                                        heroi_igr.Stamina -=10
                                        if attacker.level >= 5:
                                            fight_ydar_1goblina(attacker, defender )
                                            fight_ydar_1goblina(attacker, defender )
                                        else:
                                            fight_ydar_1goblina(attacker, defender)
                                        deistvie = False


                                elif input_stoiki == 2 and deistvie :
                                    heroi_igr.Stamina += 30
                                    deistvie = False

                                elif input_stoiki == 3 and heroi_igr.Stamina >= 40 and deistvie and bonus_deistvie :
                                    heroi_igr.Stamina -=40
                                    if attacker.level >= 10:
                                        fight_ydar_1goblina(attacker, defender)
                                        fight_ydar_1goblina(attacker, defender)
                                    else:
                                        fight_ydar_1goblina(attacker, defender)
                                    deistvie = False
                                    bonus_deistvie = False
                                    
                                elif input_stoiki == 4 and heroi_igr.Stamina >= 40 and deistvie:
                                    heroi_igr.Stamina -=40
                                    if attacker.level >= 5:
                                        fight_ydar_1goblina(attacker, defender)
                                        fight_ydar_1goblina(attacker, defender)
                                    else:
                                        fight_ydar_1goblina(attacker, defender)
                                    deistvie = False
                                    bonus_deistvie = False

                                elif input_stoiki == 5:
                                    for indx, spell in enumerate(magia_heroi, 1):
                                        print(f"{indx}. {spell.print_magia()}")
                                    try:
                                        vibor_nomer = int(input("Выберите заклинание:\n> "))
                                        if 1 <= vibor_nomer <= len(magia_heroi):
                                            vumor_spel = magia_heroi[vibor_nomer - 1]
                                            vibrannoe_zaklinanie = vumor_spel

                                            if heroi_igr.Mana >= vibrannoe_zaklinanie.mana_zatrat:
                                                print(f"{attacker.Name} применяет заклинание: {vibrannoe_zaklinanie.name_magia}")
                                                fight_ydar_1goblina(attacker, defender)
                                                
                                                heroi_igr.Mana -= vibrannoe_zaklinanie.mana_zatrat
                                                deistvie = False
                                            else:
                                                print("Не хватает маны для этого заклинания.")
                                        else:
                                            print("Некорректный номер заклинания.")
                                    except ValueError:
                                        print("Введите число.")


                                elif input_stoiki == 6:
                                    print("Выберите умение:")
                                    for indx, umenie in enumerate(ymenie_personag, 1):
                                        print(f"{indx}. {umenie.print_umenie()}")

                                    try:
                                        vubor_umenia = int(input("Введите номер умения: "))
                                        if 1 <= vubor_umenia <= len(ymenie_personag):
                                            umenie = ymenie_personag[vubor_umenia - 1]  # исправление

                                            if umenie.trata_deistvia == "deistvie" and deistvie:
                                                fight_ydar_1goblina(attacker, defender)
                                                deistvie = False

                                            elif umenie.trata_deistvia == "bonus" and bonus_deistvie:
                                                kol_ataka_voina = True
                                                fight_ydar_1goblina(attacker, defender)
                                                bonus_deistvie = False
                                                kol_ataka_voina = False

                                            else:
                                                print(" Это действие уже использовано в этом ходу!")
                                        else:
                                            print("║ Неверный номер умения.")
                                    except ValueError:
                                        print("║ Введите число.")
                                        
                                elif input_stoiki == 7:
                                    print("ХОД ЗАКОНЧЕН")
                                    break
                                else:
                                    pass

                        heroi_igr.Stamina += (10 + heroi_igr.Endurance * 2)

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
                                if attacker.level >= 5:
                                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                                else:
                                    fight_ydar_2goblina(defender, attacker,  blok_shilt)
                        except Exception as e:
                            print(f"Неверный ввод, ход пропущен ({type(e)}).")

                    else:
                        # Авто-атака союзника
                        defender = choice(team_2)
                        if attacker.level >= 5:
                            fight_ydar_2goblina(defender, attacker,  blok_shilt)
                            fight_ydar_2goblina(defender, attacker,  blok_shilt)
                        else:
                            fight_ydar_2goblina(defender, attacker,  blok_shilt)
            print("--------------======================= ход групы закончен =============================--------------")
            sleep(2)
###################################################################################### команда противника

        # Отображение здоровья
        print("\nСостояние бойцов:")
        print_hp_bars_parts(team_1, team_2, bar_length=20)
        sleep(5)
