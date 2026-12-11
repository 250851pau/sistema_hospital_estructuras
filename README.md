# Sistema de Gestión Operativa - Hospital Regional
**Institución:** Universidad Tecnológica de Xicotepec de Juárez 
**Carrera:** Desarrollo de software y multiplataforma  
**Alumnos:** Paulina Myllely Angelyn Rodriguez Hernandez y Gael uriel Lopez Grcia  
**Fecha:** Diciembre 2026  


## 1. Descripción del Proyecto
Aplicación interactiva en consola desarrollada en Python que simula el flujo operativo real de un Hospital Regional, implementando desde cero las estructuras de datos lineales, no lineales (matriz estática) y algoritmos de ordenamiento sin el uso de colecciones dinámicas nativas ni métodos integrados como `.sort()` o `sorted()`.

## 2. Justificación de las Estructuras de Datos
* **Matriz Bidimensional (MatrizCamas):** Representa la distribución física fija de 3 pisos por 4 habitaciones (12 camas) del hospital.
* **Cola FIFO (ColaUrgencias):** Gestiona la fila de atención de pacientes que ingresan al área de triage en orden de llegada.
* **Pila LIFO (PilaInsumos):** Controla el inventario apilable de lotes de insumos quirúrgicos bajo el principio último en entrar, primero en salir.
* **Lista Circular (ListaCircularGuardias):** Administra la rotación cíclica del personal médico de guardia mediante un puntero móvil de turno actual.
* **Lista Doblemente Enlazada (ListaDobleInternados):** Permite la auditoría bidireccional (hacia adelante y hacia atrás) y la baja segura de pacientes hospitalizados.
* **Lista Simplemente Enlazada (ListaSimpleAltas):** Funciona como bitácora histórica de pacientes dados de alta.
* **Ordenamiento (Bubble Sort y Merge Sort):** Generan reportes ordenados de la bitácora por ID, nivel de gravedad o edad manipulando directamente los nodos.

## 3. Flujo Conectado (Integridad Referencial)
1. El paciente ingresa a la Cola de Urgencias (`enqueue`).
2. Al ser atendido (`dequeue`), se consume un lote de la Pila de Insumos (`pop`), se le asigna un médico rotando el puntero de la Lista Circular, ocupa una celda libre en la Matriz de Camas y se inserta en la Lista Doble de Internados.
3. Al recibir el alta, se elimina de la Lista Doble, se libera su celda en la Matriz y pasa a la Lista Simple de Altas para generar reportes ordenados.

## 4. Declaración de Uso de Inteligencia Artificial
En cumplimiento con la integridad académica, se declara que se utilizó asistencia de Inteligencia Artificial (Gemini) como herramienta de apoyo para:
* Estructurar la arquitectura modular en 5 archivos (`nodos.py`, `modelos.py`, `estructuras.py`, `ordenamiento.py` y `main.py`).
* Depurar la lógica de manipulación de punteros en la eliminación de nodos intermedios de la lista doble y la división por dos punteros en Merge Sort.
* Redactar la documentación técnica del repositorio.

Toda la lógica del sistema fue revisada, probada y comprendida en su totalidad para su sustentación oral.

## 5. Referencias
* Joyanes Aguilar, L. (2020). *Estructuras de datos en Java y Python*. McGraw-Hill.
* Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.
