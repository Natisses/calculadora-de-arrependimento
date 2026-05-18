dormiu = int(input("Que horas você dormiu? : "))
acordou = int(input("Que horas você acordou? : "))

if acordou < dormiu:
    horas = (24 - dormiu) + acordou
else:
    horas = acordou - dormiu

if horas >= 8:
    print(f"Você dormiu {horas} horas. Parabéns, é um ser humano funcional.")
elif horas >= 6:
    print(f"Você dormiu {horas} horas. Poderia ser melhor, né.")
elif horas >= 4:
    print(f"Você dormiu {horas} horas. Nem café salva.")
elif horas >= 2:
    print(f"Você dormiu {horas} horas. Vai capotar o corsa!")
else:
    print(f"{horas} hora(s)? Praticamente the walking dead")
