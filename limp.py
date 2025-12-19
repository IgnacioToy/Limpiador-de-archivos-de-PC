import os
import subprocess
import shutil
from datetime import datetime

# Configuracion del reporte
REPORT_PATH = os.path.expanduser('~/Limpieza_reporte.txt')

# Funcion para obtener uso de disco
def obtener_espacio(ruta='/'):
    stat = os.statvfs(ruta)
    return stat.f_bavail * stat.f_frsize # Son los bytes disponibles

# Funcion para limpiar caches de APT
def limpiar_cache_apt():
    print('[+] Limpiando cache de APT...')
    subprocess.run(['sudo', 'apt-get', 'clean'], check=False)
    subprocess.run(['sudo', 'apt-get', 'autoremove', '-y'], check=False)

# Funcion para eliminar archivos temporales
def limpiar_temporales():
    print('[+] Eliminando archivos temporales...')
    rutas_temp = ['/tmp', '/var/tmp']
    for ruta in rutas_temp:
        try:
            for root, dirs, files in os.walk(ruta):
                for f in files:
                    archivo = os.path.join(root, f)
                    try:
                        os.remove(archivo)
                    except:
                        pass
        except:
            pass

# Funcion para limpiar el cache del usuario
def limpiar_cache_ususario():
    print('[+] Limpiando cache de usuario...')
    cache_user = os.path.expanduser('~/.cache')
    try:
        shutil.rmtree(cache_user)
    except:
        pass
    os.makedirs(cache_user, exist_ok=True)

# Generar un reporte
def generar_reporte(espacio_antes, espacio_despues):
    espacio_liberado = (espacio_despues - espacio_antes) / (1024 * 1024) #MB
    fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    reporte = f'''
=========================================
      REPORTE DE LIMPIEZA DEL SISTEMA
=========================================
Fecha: {fecha}

Espacio antes: {espacio_antes / (1024*1024):.2f} MB
Espacio después: {espacio_despues / (1024*1024):.2f} MB
Espacio liberado: {espacio_liberado:.2f} MB

Acciones realizadas:
- Caché de APT limpiada
- Archivos temporales eliminados (/tmp y /var/tmp)
- Caché de usuario eliminada (~/.cache)

=========================================
'''
    
    with open(REPORT_PATH, 'a') as f:
        f.write(reporte)
    
    print(reporte)
    print(f'[+] Reporte guardado en: {REPORT_PATH}')

# Programa principal

if __name__ == '__main__':
    print('---LIMPIADOR DE SISTEMA PROFESIONAL---')

    espacio_antes = obtener_espacio()

    limpiar_cache_apt()
    limpiar_temporales()
    limpiar_cache_ususario()

    espacio_despues = obtener_espacio()

    generar_reporte(espacio_antes, espacio_despues)

    print('✔ Limpieza completada con exito')