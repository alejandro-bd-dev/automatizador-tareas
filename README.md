# Automatizador de Tareas

App de escritorio para organizar tareas con calendario, prioridades y seguimiento visual. Hecha desde cero con Python y CustomTkinter.

Este es mi segundo proyecto como estudiante de Ingeniería de Sistemas. Acá aplico todo lo del primer proyecto (variables, funciones, GUI) y le sumo persistencia de datos con CSV, manejo de fechas, funciones anidadas, y una arquitectura Model-View separada.

## Tecnologías

- Python 3.12
- CustomTkinter (interfaz gráfica)
- CSV (persistencia de datos)
- Datetime y Calendar (manejo de fechas)

## Funcionalidades

- **Crear tareas** con título, descripción, fecha, hora y prioridad (Alta, Media, Baja)
- **Calendario visual** que muestra las tareas del mes en el día que corresponden
- **Tres paneles de seguimiento:**
  - 🟢 Tareas Completadas
  - 🟡 Tareas de Hoy
  - 🔴 Tareas Vencidas
- **Ventana de detalle** al hacer clic en cualquier tarea
- **Marcar como completada** desde la ventana de detalle
- **Ver lista completa** al hacer clic en cada panel
- **Persistencia de datos** — las tareas se guardan en CSV y se cargan al abrir la app
- **Fecha y hora automáticas** al crear una tarea nueva

## Arquitectura

El proyecto está separado en tres archivos siguiendo el patrón Model-View:

| Archivo | Responsabilidad |
|---------|----------------|
| `model.py` | Lógica de datos: crear, filtrar, guardar y cargar tareas |
| `view.py` | Interfaz gráfica: ventana principal, formularios, calendario |
| `main.py` | Punto de entrada que arranca la aplicación |

## Cómo instalar

1. Tener Python 3.12 instalado
2. Instalar CustomTkinter:
```
pip install customtkinter
```
3. Clonar el repositorio:
```
git clone https://github.com/alejandro-bd-dev/automatizador-tareas.git
```
4. Ejecutar:
```
python main.py
```

## Conceptos aplicados

- Separation of concerns (Model-View)
- Funciones anidadas y scope de variables
- Ciclos for anidados (calendario)
- Persistencia con CSV (DictWriter / DictReader)
- Comparación y formato de fechas (strftime / strptime)
- Eventos de usuario con .bind() y lambda
- Filtrado de datos con listas y condicionales

## Lo que viene en la V2.0

- Navegación entre meses en el calendario
- Notificaciones
- Repetir tareas ciertos días
- Transparencias y mejor diseño visual (posible migración a PyQt6)
- Integración con APIs de mapas (V3.0)

## Autor

**Alejandro Barbosa** — Estudiante de Ingeniería de Sistemas, Universidad Central, Bogotá

- GitHub: [alejandro-bd-dev](https://github.com/alejandro-bd-dev)
- LinkedIn: [alejandro-bd-dev](https://linkedin.com/in/alejandro-bd-dev)