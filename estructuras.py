from nodos import NodoSimple, NodoDoble


# ==========================================
# 1. MATRIZ BIDIMENSIONAL (Tamaño Fijo)
# ==========================================
class MatrizCamas:
    def __init__(self, pisos, habitaciones):
        self.pisos = pisos
        self.habitaciones = habitaciones
        # Único uso permitido de list de Python: arreglo 2D fijo con None
        self.grid = [[None for _ in range(habitaciones)] for _ in range(pisos)]

    def validar_coordenadas(self, piso, hab):
        return 0 <= piso < self.pisos and 0 <= hab < self.habitaciones

    def esta_disponible(self, piso, hab):
        if not self.validar_coordenadas(piso, hab):
            raise IndexError("Coordenadas de cama fuera de rango.")
        return self.grid[piso][hab] is None

    def asignar_cama(self, piso, hab, paciente):
        if not self.esta_disponible(piso, hab):
            raise ValueError(f"La cama P{piso+1}-H{hab+1} ya está ocupada.")
        self.grid[piso][hab] = paciente
        paciente.cama_asignada = f"P{piso+1}-H{hab+1}"

    def liberar_cama(self, piso, hab):
        if not self.validar_coordenadas(piso, hab):
            raise IndexError("Coordenadas de cama fuera de rango.")
        paciente = self.grid[piso][hab]
        self.grid[piso][hab] = None
        if paciente:
            paciente.cama_asignada = None
        return paciente

    def mostrar_mapa(self):
        print("\n--- MAPA DE CAMAS DEL HOSPITAL ---")
        for i in range(self.pisos):
            fila_str = f"Piso {i+1}: "
            for j in range(self.habitaciones):
                pac = self.grid[i][j]
                estado = f"[ID:{pac.id_paciente:03d}]" if pac else "[ LIBRE ]"
                fila_str += f"H{j+1}:{estado}  "
            print(fila_str)


# ==========================================
# 2. COLA (FIFO - Urgencias / Triage)
# ==========================================
class ColaUrgencias:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def is_empty(self):
        return self.frente is None

    def enqueue(self, paciente):
        nuevo = NodoSimple(paciente)
        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Underflow: La cola de urgencias está vacía.")
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return dato

    def peek(self):
        if self.is_empty():
            return None
        return self.frente.dato

    def mostrar(self):
        if self.is_empty():
            print("Cola de urgencias vacía.")
            return
        actual = self.frente
        pos = 1
        while actual is not None:
            print(f"  {pos}. {actual.dato}")
            actual = actual.siguiente
            pos += 1


# ==========================================
# 3. PILA (LIFO - Insumos Quirúrgicos)
# ==========================================
class PilaInsumos:
    def __init__(self, capacidad_max=20):
        self.tope = None
        self.tamano = 0
        self.capacidad_max = capacidad_max

    def is_empty(self):
        return self.tope is None

    def push(self, insumo):
        if self.tamano >= self.capacidad_max:
            raise OverflowError("Overflow: El almacén apilable de insumos está lleno.")
        nuevo = NodoSimple(insumo)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.tamano += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Underflow: No hay insumos disponibles en la pila.")
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamano -= 1
        return dato

    def peek(self):
        if self.is_empty():
            return None
        return self.tope.dato

    def mostrar(self):
        if self.is_empty():
            print("Pila de insumos vacía.")
            return
        actual = self.tope
        print("  [TOPE DE LA PILA]")
        while actual is not None:
            print(f"  -> {actual.dato}")
            actual = actual.siguiente


# ==========================================
# 4. LISTA DOBLEMENTE ENLAZADA (Internados)
# ==========================================
class ListaDobleInternados:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def is_empty(self):
        return self.cabeza is None

    def insertar_final(self, paciente):
        nuevo = NodoDoble(paciente)
        if self.is_empty():
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamano += 1

    def buscar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                # Caso 1: Único nodo
                if actual == self.cabeza and actual == self.cola:
                    self.cabeza = None
                    self.cola = None
                # Caso 2: Es la cabeza
                elif actual == self.cabeza:
                    self.cabeza = actual.siguiente
                    self.cabeza.anterior = None
                # Caso 3: Es la cola
                elif actual == self.cola:
                    self.cola = actual.anterior
                    self.cola.siguiente = None
                # Caso 4: Nodo intermedio
                else:
                    actual.anterior.siguiente = actual.siguiente
                    actual.siguiente.anterior = actual.anterior

                actual.siguiente = None
                actual.anterior = None
                self.tamano -= 1
                return actual.dato
            actual = actual.siguiente
        return None

    def mostrar_adelante(self):
        if self.is_empty():
            print("No hay pacientes internados.")
            return
        actual = self.cabeza
        while actual is not None:
            print(f"  <-> {actual.dato}")
            actual = actual.siguiente

    def mostrar_atras(self):
        if self.is_empty():
            print("No hay pacientes internados.")
            return
        actual = self.cola
        while actual is not None:
            print(f"  <-> {actual.dato}")
            actual = actual.anterior


# ==========================================
# 5. LISTA CIRCULAR (Guardias Médicas)
# ==========================================
class ListaCircularGuardias:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.turno_actual = None
        self.tamano = 0

    def is_empty(self):
        return self.primero is None

    def agregar_medico(self, medico):
        nuevo = NodoSimple(medico)
        if self.is_empty():
            self.primero = nuevo
            self.ultimo = nuevo
            nuevo.siguiente = self.primero
            self.turno_actual = nuevo
        else:
            self.ultimo.siguiente = nuevo
            nuevo.siguiente = self.primero
            self.ultimo = nuevo
        self.tamano += 1

    def asignar_y_rotar_turno(self):
        if self.is_empty():
            raise IndexError("No hay médicos registrados en guardia.")
        medico_asignado = self.turno_actual.dato
        self.turno_actual = self.turno_actual.siguiente
        return medico_asignado

    def mostrar_guardias(self):
        if self.is_empty():
            print("Sin médicos en guardia.")
            return
        actual = self.primero
        while True:
            marca = " <-- [TURNO SIGUIENTE]" if actual == self.turno_actual else ""
            print(f"  * {actual.dato}{marca}")
            actual = actual.siguiente
            if actual == self.primero:  # Evita ciclo infinito
                break


# ==========================================
# 6. LISTA SIMPLEMENTE ENLAZADA (Bitácora Altas)
# ==========================================
class ListaSimpleAltas:
    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def is_empty(self):
        return self.cabeza is None

    def insertar_inicio(self, paciente):
        nuevo = NodoSimple(paciente)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, paciente):
        nuevo = NodoSimple(paciente)
        if self.is_empty():
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo
        self.tamano += 1

    def buscar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                return actual.dato
            actual = actual.siguiente
        return None

    def clonar(self):
        """Crea una copia enlazada para ordenar reportes sin alterar la bitácora original."""
        copia = ListaSimpleAltas()
        actual = self.cabeza
        while actual is not None:
            copia.insertar_final(actual.dato)
            actual = actual.siguiente
        return copia

    def mostrar(self):
        if self.is_empty():
            print("Bitácora de altas vacía.")
            return
        actual = self.cabeza
        while actual is not None:
            print(f"  -> {actual.dato}")
            actual = actual.siguiente