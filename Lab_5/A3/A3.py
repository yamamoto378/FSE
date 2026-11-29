def make_acronym(text):
    words = text.split()
    acronym = ""
    for word in words:
        if len(word) >= 3:
            acronym += word[0].upper()
    return acronym

#проверка на примерах из задания
print(make_acronym("New York City"))  #вывод: NYC
print(make_acronym("Yanka Kupala State University of Grodno"))  #вывод: YKSUG

