hour = int(input("Hora de inicio (horas): "))
mins = int(input("Minuto de inicio (minutos): "))
dura = int(input("Duración del evento (minutos): "))

total_minutos = hour * 60 + mins + dura

hora_final = (total_minutos // 60) % 24
min_final = total_minutos % 60

print(f"{hora_final}:{min_final}")