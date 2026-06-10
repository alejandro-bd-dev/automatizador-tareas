import csv
from datetime import datetime

tareas = []

def agregar_tarea( titulo,descripcion, fecha, hora, prioridad, realizada):
    nueva_tarea={
        "titulo" : titulo,
        "descripcion": descripcion,
        "fecha": fecha,
        "hora": hora,
        "prioridad": prioridad,
        "realizada": realizada
    }
    tareas.append(nueva_tarea)

def tareas_completadas():
    completadas=[]
    for tarea in tareas:
        if tarea["realizada"] == True:
            completadas.append(tarea)
    return completadas

def tareas_hoy():
    hoy=[]
    for tarea in tareas:
        if tarea["realizada"] == False and tarea["fecha"] == datetime.now().strftime("%d/%m/%Y"):
            hoy.append(tarea)
    return hoy

def tareas_vencidas():
    vencidas = []
    for tarea in tareas:
        if tarea["realizada"] == False and datetime.strptime(tarea["fecha"], "%d/%m/%Y").date() < datetime.now().date():
            vencidas.append(tarea)
    return vencidas

def escribir_tareas():
   with open(
       "tareas.csv",
       "w",
       newline=""
   )as archivo:
        writer = csv.DictWriter(
           archivo,
           fieldnames=['titulo', 'descripcion', 'fecha', 'hora', 'prioridad', 'realizada'],        
       )
        writer.writeheader()
        for tarea in tareas:
            writer.writerow(tarea)

def leer_tareas():
    try:          
        with open(
            "tareas.csv",
            "r",       
        )as archivo:
            reader = csv.DictReader(
                archivo
            )            
            for fila in reader:
                if fila["realizada"] == "True":
                    fila["realizada"]=True
                else:
                    fila["realizada"] = False
                tareas.append(fila)
    except FileNotFoundError:
        pass            



    