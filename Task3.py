# Завдання 3. Варіант 8
# Вивести будь-яке слово речення, що розпочинається на літеру «к»

sentence = input("Введіть речення: ")

words = sentence.split()
found = False

for word in words:
    clean_word = word.strip(".,!?;:()[]{}\"'")
    
    if clean_word.lower().startswith("к"):
        print("Слово, що розпочинається на літеру «к»:", clean_word)
        found = True
        break

if not found:
    print("У реченні немає слова, що розпочинається на літеру «к».")
