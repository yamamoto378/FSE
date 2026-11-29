import re

text = "He jests at scars. That never felt a wound!   Hello, friend!  Are you OK?"

#разбиваем текст по одному или нескольким пробельным символам после знаков . ? !
sentences = re.split(r'(?<=[.?!])\s+', text.strip())

for sentence in sentences:
    print(sentence)

print(f"Предложений в тексте: {len(sentences)}")

