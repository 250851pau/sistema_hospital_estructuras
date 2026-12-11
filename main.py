from modelos import Paciente, Medico, Insumo
from estructuras import (
    MatrizCamas,
    ColaUrgencias,
    PilaInsumos,
    ListaDobleInternados,
    ListaCircularGuardias,
    ListaSimpleAltas,
)
from ordenamiento import bubble_sort_lista, merge_sort_lista


class SistemaHospital:
    def __init__(self):
        self.camas = MatrizCamas(pisos=3, habitaciones=4)  # 12 camas
        self.cola_urgencias = ColaUrgencias()
        self.pila_insumos = PilaInsumos(capacidad_max=15)
        self.lista_internados = ListaDobleInternados()
        self.guardias_medicas = ListaCircularGuardias()
        self.bitacora_altas = ListaSimpleAltas()
        self.precargar_datos()

    def precargar_datos(self):
        # 1. Médicos en guardia circular (3 registros)
        self.guardias_medicas.agregar_medico(Medico(101, "Elena Rostova", "Urgencias"))
        self.guardias_medicas.agregar_medico(Medico(102, "Carlos Mendoza", "Cirugía"))
        self.guardias_medicas.agregar_medico(Medico(103, "Sofía Alarcón", "Medicina Interna"))

        # 2. Insumos quirúrgicos en Pila LIFO (3 registros)
        self.pila_insumos.push(Insumo("L-01", "Kit Sutura Estéril", 10))
        self.pila_insumos.push(Insumo("L-02", "Solución Salina 1000ml", 15))
        self.pila_insumos.push(Insumo("L-03", "Kit Catéter Venoso", 8))

        # 3. Pacientes ya internados y ubicados en Matriz (2 registros)
        p1 = Paciente(10, "María López", 68, 2, "Neumonía")
        p1.medico_asignado = self.guardias_medicas.asignar_y_rotar_turno().nombre
        self.camas.asignar_cama(0, 0, p1)
        self.lista_internados.insertar_final(p1)

        p2 = Paciente(25, "Jorge Ramírez", 45, 1, "Trauma Craneal")
        p2.medico_asignado = self.guardias_medicas.asignar_y_rotar_turno().nombre
        self.camas.asignar_cama(0, 1, p2)
        self.lista_internados.insertar_final(p2)

        # 4. Pacientes en Cola de Urgencias (3 registros)
        self.cola_urgencias.enqueue(Paciente(31, "Ana Torres", 29, 3, "Fractura Radio"))
        self.cola_urgencias.enqueue(Paciente(14, "Luis Hernández", 74, 1, "Infarto Agudo"))
        self.cola_urgencias.enqueue(Paciente(42, "Valeria Cruz", 19, 4, "Apendicitis Leve"))

        # 5. Pacientes ya dados de alta en Bitácora Simple (3 registros)
        alta1 = Paciente(5, "Pedro Sánchez", 52, 2, "Colecistitis")
        alta2 = Paciente(18, "Lucía Morales", 34, 4, "Gastroenteritis")
        alta3 = Paciente(2, "Roberto Díaz", 81, 1, "Crisis Hipertensiva")
        self.bitacora_altas.insertar_final(alta1)
        self.bitacora_altas.insertar_final(alta2)
        self.bitacora_altas.insertar_final(alta3)

    def flujo_ingresar_urgencia(self):
        print("\n--- NUEVO INGRESO A URGENCIAS (COLA FIFO) ---")
        id_p = int(input("ID del paciente (número): "))
        nombre = input("Nombre completo: ")
        edad = int(input("Edad: "))
        gravedad = int(input("Nivel de gravedad (1=Crítico a 5=Leve): "))
        if not (1 <= gravedad <= 5):
            raise ValueError("La gravedad debe estar entre 1 y 5.")
        dx = input("Diagnóstico inicial: ")
        nuevo = Paciente(id_p, nombre, edad, gravedad, dx)
        self.cola_urgencias.enqueue(nuevo)
        print(f"Paciente {nombre} formado en la cola de urgencias.")

    def flujo_atender_e_internar(self):
        """Flujo conectado: Cola -> Pila (Insumo) -> Circular (Médico) -> Matriz (Cama) -> Lista Doble"""
        print("\n--- ATENDER SIGUIENTE EN URGENCIAS E INTERNAR ---")
        siguiente = self.cola_urgencias.peek()
        if not siguiente:
            print("No hay pacientes en espera en urgencias.")
            return

        print(f"Siguiente paciente a atender: {siguiente}")
        self.camas.mostrar_mapa()

        piso = int(input("\nSeleccione Piso (1 a 3): ")) - 1
        hab = int(input("Seleccione Habitación (1 a 4): ")) - 1

        # Validar disponibilidad antes de extraer de cola/pila
        if not self.camas.esta_disponible(piso, hab):
            raise ValueError("La cama seleccionada está ocupada.")

        # 1. Extraer insumo de la Pila (LIFO)
        insumo_usado = self.pila_insumos.pop()
        # 2. Sacar paciente de la Cola (FIFO)
        paciente = self.cola_urgencias.dequeue()
        # 3. Asignar médico rotativo de la Lista Circular
        medico = self.guardias_medicas.asignar_y_rotar_turno()
        paciente.medico_asignado = medico.nombre
        # 4. Ocupar celda en la Matriz 2D
        self.camas.asignar_cama(piso, hab, paciente)
        # 5. Registrar en Lista Doblemente Enlazada de Internados
        self.lista_internados.insertar_final(paciente)

        print("\n[OPERACIÓN EXITOSA - FLUJO COMPLETADO]")
        print(f"  * Paciente atendido : {paciente.nombre}")
        print(f"  * Insumo consumido  : {insumo_usado}")
        print(f"  * Médico asignado   : {medico}")
        print(f"  * Ubicación física  : {paciente.cama_asignada}")

    def flujo_dar_alta(self):
        """Flujo conectado: Lista Doble -> Liberar Matriz -> Lista Simple (Bitácora)"""
        print("\n--- DAR DE ALTA A PACIENTE INTERNADO ---")
        self.lista_internados.mostrar_adelante()
        if self.lista_internados.is_empty():
            return

        id_p = int(input("\nIngrese ID del paciente a dar de alta: "))
        paciente = self.lista_internados.eliminar_por_id(id_p)
        if not paciente:
            raise LookupError(f"No se encontró paciente internado con ID {id_p}.")

        # Liberar celda en la Matriz 2D
        if paciente.cama_asignada:
            partes = paciente.cama_asignada.replace("P", "").replace("H", "").split("-")
            piso_idx = int(partes[0]) - 1
            hab_idx = int(partes[1]) - 1
            self.camas.liberar_cama(piso_idx, hab_idx)

        # Enviar a Bitácora Histórica (Lista Simplemente Enlazada)
        self.bitacora_altas.insertar_inicio(paciente)
        print(f"Alta médica procesada para {paciente.nombre}. Cama liberada y registrada en bitácora.")

    def menu_reportes_ordenados(self):
        print("\n--- REPORTES ORDENADOS DE BITÁCORA DE ALTAS ---")
        if self.bitacora_altas.is_empty():
            print("No hay registros en la bitácora para ordenar.")
            return

        print("Seleccione algoritmo de ordenamiento:")
        print("  1. Bubble Sort (Burbuja)")
        print("  2. Merge Sort (Mezcla)")
        alg = input("Opción: ")

        print("Seleccione criterio de ordenamiento:")
        print("  1. ID del Paciente (Ascendente)")
        print("  2. Nivel de Gravedad (Críticos primero)")
        print("  3. Edad (Mayor a menor)")
        crit_op = input("Opción: ")

        criterios = {"1": "id", "2": "gravedad", "3": "edad"}
        criterio = criterios.get(crit_op, "id")

        if alg == "1":
            ordenada = bubble_sort_lista(self.bitacora_altas, criterio)
            nombre_alg = "BUBBLE SORT"
        elif alg == "2":
            ordenada = merge_sort_lista(self.bitacora_altas, criterio)
            nombre_alg = "MERGE SORT"
        else:
            raise ValueError("Opción de algoritmo inválida.")

        print(f"\n>>> REPORTE GENERADO CON {nombre_alg} (Criterio: {criterio.upper()}) <<<")
        ordenada.mostrar()


def ejecutar():
    sistema = SistemaHospital()
    while True:
        print("\n==================================================")
        print("   SISTEMA DE GESTIÓN HOSPITALARIA (UTXI)         ")
        print("==================================================")
        print("1. Registrar paciente en Cola de Urgencias (Enqueue)")
        print("2. Atender urgencia e internar (Cola -> Pila -> Circular -> Matriz -> Lista Doble)")
        print("3. Dar de alta médica (Lista Doble -> Liberar Matriz -> Lista Simple)")
        print("4. Reabastecer Pila de Insumos Quirúrgicos (Push)")
        print("5. Visualizar estado de todas las estructuras")
        print("6. Auditoría bidireccional de internados (Adelante / Atrás)")
        print("7. Generar reportes ordenados (Bubble Sort / Merge Sort)")
        print("8. Buscar paciente en Bitácora de Altas")
        print("0. Salir")

        try:
            opcion = input("\nSeleccione una opción: ").strip()

            if opcion == "1":
                sistema.flujo_ingresar_urgencia()
            elif opcion == "2":
                sistema.flujo_atender_e_internar()
            elif opcion == "3":
                sistema.flujo_dar_alta()
            elif opcion == "4":
                lote = input("Código de lote: ")
                nombre = input("Nombre del insumo: ")
                cant = int(input("Cantidad: "))
                sistema.pila_insumos.push(Insumo(lote, nombre, cant))
                print("Insumo apilado correctamente.")
            elif opcion == "5":
                sistema.camas.mostrar_mapa()
                print("\n--- COLA DE URGENCIAS (FIFO) ---")
                sistema.cola_urgencias.mostrar()
                print("\n--- PILA DE INSUMOS (LIFO) ---")
                sistema.pila_insumos.mostrar()
                print("\n--- GUARDIAS MÉDICAS (CIRCULAR) ---")
                sistema.guardias_medicas.mostrar_guardias()
                print("\n--- BITÁCORA DE ALTAS (LISTA SIMPLE) ---")
                sistema.bitacora_altas.mostrar()
            elif opcion == "6":
                print("\n--- RECORRIDO HACIA ADELANTE (Cabeza -> Cola) ---")
                sistema.lista_internados.mostrar_adelante()
                print("\n--- RECORRIDO HACIA ATRÁS (Cola -> Cabeza) ---")
                sistema.lista_internados.mostrar_atras()
            elif opcion == "7":
                sistema.menu_reportes_ordenados()
            elif opcion == "8":
                id_busq = int(input("Ingrese ID del paciente a buscar en bitácora: "))
                encontrado = sistema.bitacora_altas.buscar_por_id(id_busq)
                if encontrado:
                    print(f"Registro encontrado: {encontrado}")
                else:
                    print("No existe un alta registrada con ese ID.")
            elif opcion == "0":
                print("Cerrando sistema hospitalario...")
                break
            else:
                print("Opción no válida. Intente de nuevo.")

        except (ValueError, IndexError, OverflowError, LookupError) as e:
            print(f"\n[ALERTA OPERATIVA]: {e}")
        except Exception as e:
            print(f"\n[ERROR INESPERADO]: {e}")


if __name__ == "__main__":
    ejecutar()