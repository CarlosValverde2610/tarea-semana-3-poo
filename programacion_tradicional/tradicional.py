
# PROGRAMA: GESTIÓN DE MASCOTAS
# Enfoque: Programación Tradicional

# Función para registrar los datos de la mascota
def registrar_mascota():
    print("=== REGISTRO DE MASCOTA ===")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    # Retornar los datos registrados
    return nombre, especie, edad


# Función para mostrar la información registrada
def mostrar_informacion(nombre, especie, edad):
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Función principal del programa
def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


# Ejecutar el programa
if __name__ == "__main__":
    main()
