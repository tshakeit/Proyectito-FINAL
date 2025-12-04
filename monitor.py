import tkinter as tk
from tkinter import ttk
import psutil
import wmi

# Inicializa conexión con OpenHardwareMonitor
try:
    w = wmi.WMI(namespace=r"root\OpenHardwareMonitor")
except:
    w = None

# Función para obtener datos desde OpenHardwareMonitor
def obtener_datos_openhardware():
    datos = {
        'cpu_temp': 'N/A',
        'cpu_uso': 'N/A',
        'ram_uso': 'N/A',
        'disco_uso': 'N/A'
    }

    try:
        sensores = w.Sensor()
        for sensor in sensores:
            # Temperatura CPU
            if sensor.SensorType == u'Temperature' and 'CPU Package' in sensor.Name:
                datos['cpu_temp'] = f"{sensor.Value:.1f}"

            # Uso CPU
            if sensor.SensorType == u'Load' and 'CPU Total' in sensor.Name:
                datos['cpu_uso'] = f"{sensor.Value:.1f}"

            # Uso de RAM
            if sensor.SensorType == u'Load' and 'Memory' in sensor.Name:
                datos['ram_uso'] = f"{sensor.Value:.1f}"

    except:
        pass

    # Uso de disco con psutil
    try:
        disco = psutil.disk_usage('C:\\')
        datos['disco_uso'] = f"{disco.percent:.1f}"
    except:
        datos['disco_uso'] = 'N/A'

    return datos

# Clase principal
class MonitorHardwareApp:
    def __init__(self, root):
        self.root = root
        root.title("Monitor de Hardware")

        # Variables
        self.mostrar_ram = tk.BooleanVar(value=True)
        self.mostrar_disco = tk.BooleanVar(value=True)

        # Labels
        self.label_cpu_temp = ttk.Label(root, text="Temperatura CPU: N/A °C")
        self.label_cpu_temp.pack()

        self.label_cpu_uso = ttk.Label(root, text="Uso CPU: N/A %")
        self.label_cpu_uso.pack()

        self.label_ram = ttk.Label(root, text="Uso de RAM: N/A %")
        self.label_ram.pack()

        self.label_disco = ttk.Label(root, text="Uso de Disco: N/A %")
        self.label_disco.pack()

        # Checkbuttons
        self.check_ram = ttk.Checkbutton(root, text="Mostrar RAM", variable=self.mostrar_ram, command=self.actualizar_visibilidad)
        self.check_ram.pack()

        self.check_disco = ttk.Checkbutton(root, text="Mostrar Disco", variable=self.mostrar_disco, command=self.actualizar_visibilidad)
        self.check_disco.pack()

        # Inicia actualización
        self.actualizar_datos()

    def actualizar_visibilidad(self):
        if self.mostrar_ram.get():
            self.label_ram.pack()
        else:
            self.label_ram.pack_forget()

        if self.mostrar_disco.get():
            self.label_disco.pack()
        else:
            self.label_disco.pack_forget()

    def actualizar_datos(self):
        datos = obtener_datos_openhardware()

        self.label_cpu_temp.config(text=f"Temperatura CPU: {datos['cpu_temp']} °C")
        self.label_cpu_uso.config(text=f"Uso CPU: {datos['cpu_uso']} %")

        if self.mostrar_ram.get():
            self.label_ram.config(text=f"Uso de RAM: {datos['ram_uso']} %")
        if self.mostrar_disco.get():
            self.label_disco.config(text=f"Uso de Disco: {datos['disco_uso']} %")

        # Actualiza cada segundo
        self.root.after(1000, self.actualizar_datos)

# Ejecutar app
if __name__ == "__main__":
    root = tk.Tk()
    app = MonitorHardwareApp(root)
    root.mainloop()
