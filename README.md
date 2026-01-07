# SISGINET - Sistema de Gestión de Internet

Sistema web para monitorear clientes y sus servicios de internet con autenticación de administrador.

## Características

- 🔐 Sistema de autenticación para administrador
- 👥 Gestión completa de clientes
- 📡 Gestión de servicios de internet
- 📊 Dashboard con estadísticas en tiempo real
- 💰 Control de ingresos mensuales
- 📱 Interfaz responsive y moderna

## Tecnologías

- **Backend**: Flask (Python)
- **Base de datos**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Autenticación**: Werkzeug Security

## Instalación

1. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecutar la aplicación:
```bash
python app.py
```

3. Abrir el navegador en: `http://localhost:5000`

## Credenciales por defecto

- **Usuario**: admin
- **Contraseña**: admin123

## Estructura del proyecto

```
gestor/
├── app.py                 # Aplicación Flask principal
├── sisginet.db           # Base de datos SQLite (se crea automáticamente)
├── requirements.txt      # Dependencias Python
├── templates/            # Plantillas HTML
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── clientes.html
│   └── servicios.html
└── static/              # Archivos estáticos
    ├── css/
    │   └── styles.css
    └── js/
        ├── main.js
        ├── clientes.js
        └── servicios.js
```

## Funcionalidades

### Dashboard
- Total de clientes
- Servicios activos
- Servicios suspendidos
- Ingresos mensuales

### Gestión de Clientes
- Agregar nuevos clientes
- Editar información de clientes
- Eliminar clientes
- Ver servicios asociados

### Gestión de Servicios
- Crear servicios de internet
- Asignar planes y velocidades
- Control de estado (activo/suspendido/cancelado)
- Asignación de IPs
- Fechas de instalación y corte
- Observaciones

## Seguridad

- Todas las rutas están protegidas por autenticación
- Contraseñas hasheadas con Werkzeug
- Solo el administrador puede acceder al sistema
- Sesiones seguras con Flask sessions

## Autor

Desarrollado para la gestión eficiente de servicios de internet.
