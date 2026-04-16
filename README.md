# Proyecto: Organización de Herramientas del Barrio

## Descripción del Proyecto

El proyecto **"Organización de Herramientas del Barrio"** es una aplicación diseñada para gestionar herramientas, categorías, préstamos y usuarios en una comunidad. Su objetivo principal es facilitar el registro, consulta, actualización y eliminación de datos relacionados con las herramientas y su uso, promoviendo la organización y el acceso equitativo a los recursos compartidos.

La aplicación está estructurada en módulos que permiten realizar operaciones específicas, como gestionar categorías, herramientas, usuarios y préstamos. Además, se incluyen validaciones y transformaciones para garantizar la integridad de los datos.

---

## Cambios de Refactorización

Se realizaron varias refactorizaciones en el código para mejorar su legibilidad, reducir la duplicación y facilitar el mantenimiento. A continuación, se describen los cambios realizados en cada archivo:

### 1. `gestionar_categoria.py`
- **Funciones refactorizadas:**
  - `buscar_categoria`, `validar_categoria`, `actualizar_categoria`, y `eliminar_categoria` ahora reutilizan funciones auxiliares como `buscar_por_id` y `mostrar_categoria`.
- **Funciones auxiliares creadas:**
  - `buscar_por_id`: Busca una categoría por su ID.
  - `mostrar_categoria`: Muestra los detalles de una categoría.
- **Beneficios:**
  - Reducción de código duplicado.
  - Mejora en la legibilidad y reutilización de funciones.

---

### 2. `gestionar_herramienta.py`
- **Funciones refactorizadas:**
  - `guardar_herramienta`, `listar_herramienta`, `buscar_herramienta`, `actualizar_herramienta`, y `eliminar_herramienta` ahora reutilizan funciones auxiliares.
- **Funciones auxiliares creadas:**
  - `buscar_por_id`: Busca una herramienta por su ID.
  - `mostrar_herramienta`: Muestra los detalles de una herramienta.
- **Beneficios:**
  - Reducción de duplicación en la lógica de búsqueda y visualización.
  - Código más limpio y fácil de mantener.

---

### 3. `gestionar_json.py`
- **Funciones refactorizadas:**
  - `cargar`: Ahora maneja errores de manera más robusta y proporciona mensajes claros.
  - `guardar`: Incluye manejo de excepciones para evitar fallos al escribir en el archivo.
  - `generar_id`: Garantiza que siempre se genere un ID válido, incluso si los datos están corruptos.
- **Beneficios:**
  - Mayor robustez en el manejo de archivos JSON.
  - Mensajes de error más claros para facilitar la depuración.

---

### 4. `gestionar_prestamo.py`
- **Funciones refactorizadas:**
  - `guardar_prestamo`, `listar_prestamo`, `buscar_prestamo`, `gestionar_prestamo`, y `eliminar_prestamo` ahora reutilizan funciones auxiliares.
- **Funciones auxiliares creadas:**
  - `buscar_por_id`: Busca un préstamo por su ID.
  - `mostrar_prestamo`: Muestra los detalles de un préstamo.
- **Beneficios:**
  - Reducción de código repetido.
  - Mejora en la organización y claridad del código.

---

### 5. `gestionar_usuario.py`
- **Funciones refactorizadas:**
  - `guardar_usuario`, `listar_usuario`, `buscar_usuario`, `validar_usuario`, `actualizar_usuario`, y `eliminar_usuario` ahora reutilizan funciones auxiliares.
- **Funciones auxiliares creadas:**
  - `buscar_por_id`: Busca un usuario por su ID.
  - `mostrar_usuario`: Muestra los detalles de un usuario.
- **Beneficios:**
  - Código más modular y reutilizable.
  - Reducción de duplicación en la lógica de búsqueda y visualización.

---

### 6. `menu_categoria.py`
- **Cambios realizados:**
  - Se mantuvo la estructura del menú, pero se asegura que las funciones refactorizadas en `gestionar_categoria.py` sean llamadas correctamente.
- **Beneficios:**
  - Integración con las funciones refactorizadas para garantizar un flujo de trabajo más limpio.

---

## Estructura del Proyecto

El proyecto está organizado en los siguientes módulos:

1. **`gestionar_categoria.py`:**
   - Gestión de categorías (crear, listar, buscar, actualizar, eliminar).

2. **`gestionar_herramienta.py`:**
   - Gestión de herramientas (crear, listar, buscar, actualizar, eliminar).

3. **`gestionar_usuario.py`:**
   - Gestión de usuarios (crear, listar, buscar, actualizar, eliminar).

4. **`gestionar_prestamo.py`:**
   - Gestión de préstamos (crear, listar, buscar, gestionar, eliminar).

5. **`gestionar_json.py`:**
   - Funciones para cargar y guardar datos en archivos JSON.

6. **`validaciones.py`:**
   - Funciones para validar entradas del usuario.

7. **`transformaciones.py`:**
   - Funciones para transformar datos (por ejemplo, tipos de usuario o estados).

8. **`logs.py`:**
   - Registro de acciones realizadas en el sistema.

9. **Menús:**
   - `menu_categoria.py`, `menu_herramientas.py`, `menu_usuario.py`, `menu_prestamo_admin.py`, `menu_prestamo_residente.py`, `menu_consultas.py`: Menús para interactuar con las diferentes funcionalidades del sistema.

---

## Cómo Ejecutar el Proyecto

1. Asegúrate de tener Python 3 instalado en tu sistema.
2. Clona el repositorio o descarga los archivos del proyecto.
3. Ejecuta el archivo principal `main.py`:
   ```bash
   python3 main.py
