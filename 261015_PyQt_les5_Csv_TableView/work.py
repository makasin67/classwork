with open('vps.csv', 'r', newline="", encoding='utf8') as file:
    reader = file.read().split(';')
print(reader)
