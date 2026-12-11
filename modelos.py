class Paciente:
    def __init__(self, id_paciente, nombre, edad, gravedad, diagnostico):
        self.id_paciente = id_paciente  # Entero único
        self.nombre = nombre
        self.edad = edad
        self.gravedad = gravedad        # 1 (Crítico) a 5 (Leve)
        self.diagnostico = diagnostico
        self.cama_asignada = None       # Tupla (piso, habitacion) o texto
        self.medico_asignado = None

    def __str__(self):
        cama = self.cama_asignada if self.cama_asignada else "Sin cama"
        med = self.medico_asignado if self.medico_asignado else "Sin asignar"
        return (f"[ID: {self.id_paciente:03d}] {self.nombre} ({self.edad} años) | "
                f"Gravedad: {self.gravedad} | Dx: {self.diagnostico} | "
                f"Cama: {cama} | Médico: {med}")


class Medico:
    def __init__(self, id_medico, nombre, especialidad):
        self.id_medico = id_medico
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"Dr(a). {self.nombre} ({self.especialidad} - ID:{self.id_medico})"


class Insumo:
    def __init__(self, lote, nombre, cantidad):
        self.lote = lote
        self.nombre = nombre
        self.cantidad = cantidad

    def __str__(self):
        return f"Lote {self.lote}: {self.nombre} (Cant: {self.cantidad})"