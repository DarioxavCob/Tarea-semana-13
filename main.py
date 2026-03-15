from servicios.garaje_servicio import GarajeServicio
from ui.app_tkinter import AppGaraje

if __name__ == "__main__":
    # Inicializar el servicio (Lógica)
    servicio = GarajeServicio()
    
    # Inicializar la UI pasando el servicio
    app = AppGaraje(servicio)
    
    # Ejecutar el bucle principal
    app.mainloop()