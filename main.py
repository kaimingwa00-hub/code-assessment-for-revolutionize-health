def sort(width, height, length, mass):
  volume = width * height * length
  
  bulky = (
    volume >= 1_000_000 or
    width >= 150 or
    height >= 150 or
    length >= 150
  )
  
  heavy = mass >= 20

  if bulky and heavy:
    return "REJECTED"
  elif bulky or heavy:
    return "SPECIAL"
  else:
    return "STANDARD"

print(sort(10,10,130,10))
print(sort(130,130,130,10))
print(sort(130,130,180,10))
print(sort(50,50,180,10))
print(sort(130,130,130,500))