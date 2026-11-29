def shorten_text(text):
    while '(' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        if right == -1:  #защита на случай незакрытой скобки
            break
        text = text.replace(text[left:right + 1], '')
    #убираем лишние двойные пробелы, которые могли остаться после удаления скобок
    return ' '.join(text.split())

#проверка на примере из задания
source_text = "Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь) () (())."
print("Укороченный текст:", shorten_text(source_text))

