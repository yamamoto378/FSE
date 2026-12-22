import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
from collections import Counter


# --- ЗАДАЧА 1: Загрузка данных и общая статистика ---

def load_users_data():
    try:
        users_tree = ET.parse('users.xml')
        users = []
        for user_elem in users_tree.getroot().findall('user'):
            user = {
                'user_id': int(user_elem.find('user_id').text),
                'name': user_elem.find('name').text,
                'age': int(user_elem.find('age').text),
                'weight': int(user_elem.find('weight').text),
                'fitness_level': user_elem.find('fitness_level').text,
                'workouts': []
            }
            users.append(user)
        return users
    except FileNotFoundError:
        print("Файл users.xml не найден")
        return []


def load_workouts_data():
    try:
        workouts_tree = ET.parse('workouts.xml')
        workouts = []
        for w_elem in workouts_tree.getroot().findall('workout'):
            workout = {
                'workout_id': int(w_elem.find('workout_id').text),
                'user_id': int(w_elem.find('user_id').text),
                'date': w_elem.find('date').text,
                'type': w_elem.find('type').text,
                'duration': int(w_elem.find('duration').text),
                'distance': float(w_elem.find('distance').text),
                'calories': int(w_elem.find('calories').text),
                'avg_heart_rate': int(w_elem.find('avg_heart_rate').text),
                'intensity': w_elem.find('intensity').text
            }
            workouts.append(workout)
        return workouts
    except FileNotFoundError:
        print("Файл workouts.xml не найден")
        return []


def get_stats(users, workouts):
    # Привязываем тренировки к пользователям для дальнейшего использования
    for user in users:
        user['workouts'] = [w for w in workouts if w['user_id'] == user['user_id']]

    total_workouts = len(workouts)
    total_users = len(users)
    total_calories = sum(w['calories'] for w in workouts)
    total_hours = sum(w['duration'] for w in workouts) / 60.0
    total_distance = sum(w['distance'] for w in workouts)

    print("ОБЩАЯ СТАТИСТИКА")
    print("=" * 27)
    print(f"Всего тренировок: {total_workouts}")
    print(f"Всего пользователей: {total_users}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км\n")


# --- ЗАДАЧА 2: Анализ активности и типов тренировок ---

def analyze_user_activity(users):
    user_stats = []
    for user in users:
        w_list = user['workouts']
        count = len(w_list)
        cals = sum(w['calories'] for w in w_list)
        hours = sum(w['duration'] for w in w_list) / 60.0
        user_stats.append({
            'name': user['name'],
            'level': user['fitness_level'],
            'count': count,
            'calories': cals,
            'hours': hours
        })

    # Сортируем по количеству тренировок (по убыванию)
    top_users = sorted(user_stats, key=lambda x: x['count'], reverse=True)[:3]

    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    for i, u in enumerate(top_users, 1):
        print(f"{i}. {u['name']} ({u['level']}):")
        print(f"   Тренировок: {u['count']}")
        print(f"   Калорий: {u['calories']}")
        print(f"   Время: {u['hours']:.1f} часов\n")


def analyze_workout_types(workouts):
    total_workouts = len(workouts)
    types_data = {}

    for w in workouts:
        w_type = w['type']
        if w_type not in types_data:
            types_data[w_type] = []
        types_data[w_type].append(w)

    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for w_type, w_list in types_data.items():
        count = len(w_list)
        percent = (count / total_workouts) * 100
        avg_duration = round(sum(w['duration'] for w in w_list) / count)
        avg_calories = round(sum(w['calories'] for w in w_list) / count)

        print(f"{w_type.capitalize()}: {count} тренировок ({percent:.1f}%)")
        print(f"   Средняя длительность: {avg_duration} мин")
        print(f"   Средние калории: {avg_calories} ккал")
    print()


def find_user_workouts(users, user_name):
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)
    if user:
        return user['workouts']
    return []


def analyze_user(user, workouts):
    if not user:
        print("Пользователь не найден.\n")
        return

    user_workouts = [w for w in workouts if w['user_id'] == user['user_id']]
    count = len(user_workouts)
    total_cals = sum(w['calories'] for w in user_workouts)
    total_hours = sum(w['duration'] for w in user_workouts) / 60.0
    total_dist = sum(w['distance'] for w in user_workouts)
    avg_cals = round(total_cals / count) if count > 0 else 0

    # Определяем самый частый тип тренировки
    if count > 0:
        fav_type = Counter(w['type'] for w in user_workouts).most_common(1)[0][0]
    else:
        fav_type = "нет данных"

    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("=" * 45)
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {count}")
    print(f"Сожжено калорий: {total_cals}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_dist:.1f} км")
    print(f"Средние калории за тренировку: {avg_cals}")
    print(f"Любимый тип тренировки: {fav_type}\n")


# --- ЗАДАЧА 3: Визуализация данных ---

def visualize_data(users, workouts):
    # 1. Круговая диаграмма типов тренировок
    type_counts = Counter(w['type'] for w in workouts)
    plt.figure(figsize=(8, 6))
    plt.pie(type_counts.values(), labels=type_counts.keys(), autopct='%1.1f%%', startangle=90)
    plt.title('Распределение типов тренировок', fontweight='bold')
    plt.show()

    # 2. Столбчатая диаграмма активности пользователей
    sorted_users_act = sorted(users, key=lambda u: len(u['workouts']), reverse=True)
    names_act = [u['name'] for u in sorted_users_act]
    counts_act = [len(u['workouts']) for u in sorted_users_act]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(names_act, counts_act, color='#a6d8e7')
    plt.title('Активность пользователей (количество тренировок)', fontweight='bold')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')
    plt.xticks(rotation=45, ha='right')
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.15, int(yval), ha='center', va='bottom', fontsize=9)
    plt.tight_layout()
    plt.show()

    # 3. Столбчатая диаграмма эффективности тренировок (калории/минуту)
    type_eff = {}
    for w in workouts:
        t = w['type']
        if t not in type_eff:
            type_eff[t] = {'cals': 0, 'dur': 0}
        type_eff[t]['cals'] += w['calories']
        type_eff[t]['dur'] += w['duration']

    eff_list = [(t, data['cals'] / data['dur']) for t, data in type_eff.items()]
    eff_list.sort(key=lambda x: x[1], reverse=True)

    eff_types = [x[0] for x in eff_list]
    eff_values = [x[1] for x in eff_list]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(eff_types, eff_values, color='#993399')
    plt.title('Эффективность тренировок (калории/минуту)', fontweight='bold')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории в минуту')
    plt.xticks(rotation=45, ha='right')
    plt.ylim(0, max(eff_values) + 1)
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.1, f"{yval:.2f}", ha='center', va='bottom', fontsize=9)
    plt.tight_layout()
    plt.show()

    # 4. Сравнительная диаграмма пользователей по общим затраченным калориям
    user_cals = []
    for u in users:
        total_c = sum(w['calories'] for w in u['workouts'])
        user_cals.append((u['name'], total_c, u['fitness_level']))
    user_cals.sort(key=lambda x: x[1], reverse=True)

    names_c = [x[0] for x in user_cals]
    vals_c = [x[1] for x in user_cals]
    levels_c = [x[2] for x in user_cals]

    color_map = {
        'продвинутый': '#ff3333',  # красный
        'средний': '#ffaa33',      # оранжевый
        'начальный': '#33aa33'     # зеленый
    }
    colors = [color_map.get(lvl, 'gray') for lvl in levels_c]

    plt.figure(figsize=(11, 5))
    bars = plt.bar(names_c, vals_c, color=colors)
    plt.title('Сравнение пользователей по общим затраченным калориям', fontweight='bold')
    plt.xlabel('Пользователи')
    plt.ylabel('Общие калории')
    plt.xticks(rotation=45, ha='right')
    plt.ylim(0, max(vals_c) + 500)

    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 50, f"{yval:,}", ha='center', va='bottom', fontsize=8)

    # Добавляем легенду для уровней подготовки
    legend_handles = [
        plt.Rectangle((0, 0), 1, 1, color='#ff3333', label='Продвинутый'),
        plt.Rectangle((0, 0), 1, 1, color='#ffaa33', label='Средний'),
        plt.Rectangle((0, 0), 1, 1, color='#33aa33', label='Начальный')
    ]
    plt.legend(handles=legend_handles)
    plt.tight_layout()
    plt.show()


# --- ЗАПУСК ПРОГРАММЫ ---

if __name__ == '__main__':
    users_data = load_users_data()
    workouts_data = load_workouts_data()

    if users_data and workouts_data:
        # Задача 1
        get_stats(users_data, workouts_data)

        # Задача 2
        analyze_user_activity(users_data)
        analyze_workout_types(workouts_data)

        target_user = next((u for u in users_data if u['name'].lower() == 'борис'), None)
        analyze_user(target_user, workouts_data)

        # Задача 3
        visualize_data(users_data, workouts_data)

