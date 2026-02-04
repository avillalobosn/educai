import pandas as pd
csv_file = "22_01_25_01_limpio.csv"

def get_only_text(csv_file):
    texto_clase = ''
    data = pd.read_csv(csv_file)
    for row in data.text:
        texto_clase = texto_clase + f"{row} "
    return texto_clase

def conseguir_cuatro_anteriores(csv_file, row_number):
    oraciones_anteriores = ""
    data = pd.read_csv(csv_file)
    for i in range(4,0,-1):
        if (row_number - i) < 0:
            continue
        oraciones_anteriores = oraciones_anteriores + f" {(data.text[row_number -i])}"
    return oraciones_anteriores


def conseguir_cuatro_siguientes(csv_file, row_number):
    oraciones_siguientes = ""
    data = pd.read_csv(csv_file)
    count_row = data.shape[0]
    for i in range(1,5):
        if (row_number + i) > count_row-1:
            print(row_number + i)
            continue
        oraciones_siguientes = oraciones_siguientes + f" {(data.text[row_number + i])}"
    return oraciones_siguientes

def conseguir_tiempo_entre_oraciones(csv_file, row_number):
    data = pd.read_csv(csv_file)
    end_time = data.end[row_number]
    count_row = data.shape[0]
    if row_number + 1 >= count_row:
        return "esta es la ultima oracion"
    start_time = data.start[row_number + 1]
    time_between = (start_time - end_time)
    return time_between
#print(f"cuatro filas anteriores para fila 0{conseguir_cuatro_anteriores(csv_file, 0)}")
#print(f"cuatro filas anteriores para fila 4{conseguir_cuatro_anteriores(csv_file,4)}")
#print(f"cuatro filas anteriores para fila 100{conseguir_cuatro_anteriores(csv_file,100)}")
#print(f"cuatro filas para fila 540{conseguir_cuatro_anteriores(csv_file,540)}")
#print(f"cuatro filas siguientes para fila 0{conseguir_cuatro_siguientes(csv_file,0)}")
#print(f"cuatro filas siguientes para fila 540{conseguir_cuatro_siguientes(csv_file,538)}")
print(conseguir_tiempo_entre_oraciones(csv_file,0))
print(conseguir_tiempo_entre_oraciones(csv_file,100))
print(conseguir_tiempo_entre_oraciones(csv_file,539))
