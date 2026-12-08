
# PROGRAMA PRINCIPAL
# Gestión de mascotas utilizando Programación Orientada a Objetos

# Importar la clase Mascota
from mascota import Mascota


# Crear el primer objeto de la clase Mascota
mascota1 = Mascota("Max", "Perro", 3)

# Crear el segundo objeto de la clase Mascota
mascota2 = Mascota("Michi", "Gato", 2)


# Mostrar información y sonidos de la primera mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()


# Mostrar información y sonidos de la segunda mascota
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
