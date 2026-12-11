from estructuras import ListaSimpleAltas


def comparar(pac_a, pac_b, criterio):
    """Retorna True si pac_a debe ir ANTES que pac_b según el criterio."""
    if criterio == "id":
        return pac_a.id_paciente <= pac_b.id_paciente
    elif criterio == "gravedad":
        return pac_a.gravedad <= pac_b.gravedad
    elif criterio == "edad":
        return pac_a.edad >= pac_b.edad  # Mayor edad primero
    return pac_a.id_paciente <= pac_b.id_paciente


# ==========================================
# ALGORITMO 1: BUBBLE SORT EN LISTA ENLAZADA
# ==========================================
def bubble_sort_lista(lista_original, criterio="id"):
    lista = lista_original.clonar()
    if lista.tamano < 2:
        return lista

    hubo_cambio = True
    while hubo_cambio:
        hubo_cambio = False
        actual = lista.cabeza
        while actual is not None and actual.siguiente is not None:
            if not comparar(actual.dato, actual.siguiente.dato, criterio):
                # Intercambio de referencias de objetos Paciente
                temp = actual.dato
                actual.dato = actual.siguiente.dato
                actual.siguiente.dato = temp
                hubo_cambio = True
            actual = actual.siguiente
    return lista


# ==========================================
# ALGORITMO 2: MERGE SORT EN LISTA ENLAZADA
# ==========================================
def _obtener_mitad(cabeza):
    if cabeza is None:
        return cabeza
    lento = cabeza
    rapido = cabeza
    while rapido.siguiente is not None and rapido.siguiente.siguiente is not None:
        lento = lento.siguiente
        rapido = rapido.siguiente.siguiente
    return lento


def _fusionar(izq, der, criterio):
    if izq is None:
        return der
    if der is None:
        return izq

    if comparar(izq.dato, der.dato, criterio):
        resultado = izq
        resultado.siguiente = _fusionar(izq.siguiente, der, criterio)
    else:
        resultado = der
        resultado.siguiente = _fusionar(izq, der.siguiente, criterio)
    return resultado


def _merge_sort_recursivo(cabeza, criterio):
    if cabeza is None or cabeza.siguiente is None:
        return cabeza

    mitad = _obtener_mitad(cabeza)
    siguiente_mitad = mitad.siguiente
    mitad.siguiente = None  # Rompe el enlace en dos sublistas

    izquierda = _merge_sort_recursivo(cabeza, criterio)
    derecha = _merge_sort_recursivo(siguiente_mitad, criterio)

    return _fusionar(izquierda, derecha, criterio)


def merge_sort_lista(lista_original, criterio="gravedad"):
    lista = lista_original.clonar()
    lista.cabeza = _merge_sort_recursivo(lista.cabeza, criterio)
    return lista