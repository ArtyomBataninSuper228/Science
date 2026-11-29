with open('022.txt', 'rb') as f:
  data = f.read()
print(list(map(int, data[0:100])))
result = []
for b in data:
  # Диапазон псевдографики в CP866 (символы рамок │, ─, ┌, ┐ и т.д.)
  if 0xB0 <= b <= 0xDF:
    result.append(bytes([b]).decode('cp866'))
  else:
    # Остальной текст пробуем как Windows-1251
    result.append(bytes([b]).decode('cp1251', errors='replace'))

with open('fixed_file.txt', 'w', encoding='utf-8') as f:
  f.write(''.join(result))
