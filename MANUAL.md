# 📘 Manual de Usuario y Técnico - SISGINET

## Sistema de Gestión de Internet

**Versión**: 1.0  
**Fecha**: Enero 2026  
**Desarrollado para**: Gestión de clientes y servicios de Internet

---

## 📑 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Arquitectura del Sistema](#arquitectura-del-sistema)
3. [Base de Datos](#base-de-datos)
4. [Guía de Instalación](#guía-de-instalación)
5. [Guía de Usuario](#guía-de-usuario)
6. [Funcionalidades Detalladas](#funcionalidades-detalladas)
7. [Casos de Uso](#casos-de-uso)
8. [Guía Técnica](#guía-técnica)
9. [Resolución de Problemas](#resolución-de-problemas)
10. [Seguridad](#seguridad)

---

## 1. Introducción

### ¿Qué es SISGINET?

SISGINET (Sistema de Gestión de Internet) es una aplicación web diseñada para administrar clientes y sus servicios de internet de manera eficiente. Permite monitorear servicios activos, suspendidos, gestionar información de clientes y controlar ingresos mensuales.

### Características Principales

- 🔐 **Autenticación Segura**: Solo el administrador puede acceder al sistema
- 👥 **Gestión de Clientes**: CRUD completo (Crear, Leer, Actualizar, Eliminar)
- 📡 **Gestión de Servicios**: Control total de planes, velocidades y precios
- 📊 **Dashboard**: Estadísticas en tiempo real
- 💰 **Control Financiero**: Monitoreo de ingresos mensuales
- 📱 **Responsive**: Funciona en computadoras, tablets y móviles

### Tecnologías Utilizadas

| Componente | Tecnología |
|------------|------------|
| Backend | Flask 3.0 (Python) |
| Base de Datos | SQLite 3 |
| Frontend | HTML5, CSS3, JavaScript ES6 |
| Seguridad | Werkzeug Security (Hash de contraseñas) |
| Servidor | Flask Development Server / WSGI |

---

## 2. Arquitectura del Sistema

### Diagrama de Arquitectura General

```mermaid
graph TB
    A[Usuario Admin] -->|HTTPS| B[Navegador Web]
    B -->|HTTP Requests| C[Flask App]
    C -->|Autenticación| D[Session Manager]
    C -->|Queries SQL| E[(SQLite DB)]
    C -->|Render| F[Templates Jinja2]
    F -->|HTML/CSS/JS| B
    
    subgraph "Backend - app.py"
        C
        D
    end
    
    subgraph "Base de Datos"
        E
        G[Tabla: admins]
        H[Tabla: clientes]
        I[Tabla: servicios]
    end
    
    subgraph "Frontend"
        F
        J[HTML Templates]
        K[CSS Styles]
        L[JavaScript]
    end
    
    style A fill:#e1f5ff
    style C fill:#fff3cd
    style E fill:#d4edda
    style F fill:#f8d7da
```

### Arquitectura de 3 Capas

```mermaid
graph LR
    A[Capa de Presentación<br/>HTML/CSS/JS] -->|HTTP| B[Capa de Lógica<br/>Flask Routes/Controllers]
    B -->|SQL| C[Capa de Datos<br/>SQLite Database]
    C -->|Resultados| B
    B -->|Render| A
    
    style A fill:#e3f2fd
    style B fill:#fff3e0
    style C fill:#e8f5e9
```

### Flujo de Datos

```mermaid
sequenceDiagram
    participant U as Usuario
    participant B as Navegador
    participant F as Flask
    participant DB as SQLite
    
    U->>B: Ingresa credenciales
    B->>F: POST /login
    F->>DB: SELECT admin
    DB-->>F: Datos admin
    F->>F: Verificar password hash
    F-->>B: Crear sesión
    B-->>U: Redirigir a Dashboard
    
    U->>B: Ver clientes
    B->>F: GET /clientes
    F->>DB: SELECT clientes
    DB-->>F: Lista clientes
    F-->>B: Render HTML
    B-->>U: Mostrar tabla
```

---

## 3. Base de Datos

### Diagrama Entidad-Relación (ER)

```mermaid
erDiagram
    ADMINS ||--o{ SESSION : tiene
    CLIENTES ||--o{ SERVICIOS : posee
    
    ADMINS {
        int id PK
        string username UK
        string password
        timestamp created_at
    }
    
    CLIENTES {
        int id PK
        string nombre
        string apellido
        string cedula UK
        string telefono
        string email
        string direccion
        timestamp created_at
    }
    
    SERVICIOS {
        int id PK
        int cliente_id FK
        string plan
        string velocidad
        float precio
        string estado
        string ip_asignada
        date fecha_instalacion
        date fecha_corte
        text observaciones
    }
```

### Descripción de Tablas

#### Tabla: `admins`

Almacena los usuarios administradores del sistema.

| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Identificador único |
| username | TEXT | UNIQUE, NOT NULL | Nombre de usuario |
| password | TEXT | NOT NULL | Contraseña hasheada |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Fecha de creación |

**Usuario por defecto**: `admin` / `admin123`

#### Tabla: `clientes`

Almacena la información de los clientes.

| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Identificador único |
| nombre | TEXT | NOT NULL | Nombre del cliente |
| apellido | TEXT | NOT NULL | Apellido del cliente |
| cedula | TEXT | UNIQUE, NOT NULL | Cédula de identidad |
| telefono | TEXT | | Número de teléfono |
| email | TEXT | | Correo electrónico |
| direccion | TEXT | | Dirección física |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Fecha de registro |

#### Tabla: `servicios`

Almacena los servicios de internet de los clientes.

| Campo | Tipo | Restricciones | Descripción |
|-------|------|---------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Identificador único |
| cliente_id | INTEGER | NOT NULL, FK | ID del cliente |
| plan | TEXT | NOT NULL | Tipo de plan contratado |
| velocidad | TEXT | NOT NULL | Velocidad del internet |
| precio | REAL | NOT NULL | Precio mensual en MXN |
| estado | TEXT | DEFAULT 'activo' | Estado del servicio |
| ip_asignada | TEXT | | Dirección IP asignada |
| fecha_instalacion | DATE | | Fecha de instalación |
| fecha_corte | DATE | | Fecha de corte mensual |
| observaciones | TEXT | | Notas adicionales |

**Estados posibles**: `activo`, `suspendido`, `cancelado`

**Planes disponibles**: Básico, Estándar, Premium, Empresarial

**Velocidades disponibles**: 10 Mbps, 20 Mbps, 50 Mbps, 100 Mbps, 200 Mbps

---

## 4. Guía de Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Navegador web moderno (Chrome, Firefox, Edge)

### Instalación Paso a Paso

#### 1. Descargar el Proyecto

```bash
cd C:\Users\Alex Ramirez\Videos\gestor
```

#### 2. Instalar Dependencias

```bash
pip install -r requirements.txt
```

#### 3. Verificar Archivos

Asegúrate de tener la siguiente estructura:

```
gestor/
├── app.py
├── requirements.txt
├── README.md
├── MANUAL.md
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── clientes.html
│   └── servicios.html
└── static/
    ├── css/
    │   └── styles.css
    └── js/
        ├── main.js
        ├── clientes.js
        └── servicios.js
```

#### 4. Iniciar el Servidor

```bash
python app.py
```

#### 5. Acceder al Sistema

Abre tu navegador y visita: **http://localhost:5000**

### Configuración Inicial

En el primer arranque, el sistema creará automáticamente:

- Base de datos `sisginet.db`
- Usuario administrador por defecto
- Tablas necesarias

---

## 5. Guía de Usuario

### 5.1 Inicio de Sesión

```mermaid
flowchart TD
    A[Abrir http://localhost:5000] --> B[Pantalla de Login]
    B --> C{Ingresar Credenciales}
    C -->|Usuario: admin<br/>Contraseña: admin123| D[Click en Iniciar Sesión]
    D --> E{¿Credenciales Correctas?}
    E -->|Sí| F[Redirigir a Dashboard]
    E -->|No| G[Mostrar error]
    G --> C
    
    style F fill:#d4edda
    style G fill:#f8d7da
```

#### Pasos:

1. Abrir el navegador en `http://localhost:5000`
2. Ingresar usuario: **admin**
3. Ingresar contraseña: **admin123**
4. Click en "Iniciar Sesión"

![Login Screen](https://via.placeholder.com/800x400/667eea/ffffff?text=Pantalla+de+Login)

### 5.2 Dashboard (Panel de Control)

El dashboard muestra estadísticas en tiempo real:

```mermaid
graph LR
    A[Dashboard] --> B[👥 Total Clientes]
    A --> C[✅ Servicios Activos]
    A --> D[⚠️ Servicios Suspendidos]
    A --> E[💰 Ingresos Mensuales MXN]
    
    style A fill:#2563eb,color:#fff
    style B fill:#f8fafc
    style C fill:#d1fae5
    style D fill:#fef3c7
    style E fill:#dbeafe
```

#### Tarjetas de Estadísticas:

| Tarjeta | Descripción | Color |
|---------|-------------|-------|
| 👥 Total Clientes | Número total de clientes registrados | Azul |
| ✅ Servicios Activos | Servicios actualmente funcionando | Verde |
| ⚠️ Servicios Suspendidos | Servicios temporalmente desactivados | Amarillo |
| 💰 Ingresos Mensuales | Suma de precios de servicios activos | Azul claro |

#### Acciones Rápidas:

- **Gestionar Clientes**: Ir a la sección de clientes
- **Gestionar Servicios**: Ir a la sección de servicios

### 5.3 Gestión de Clientes

#### Ver Lista de Clientes

La tabla muestra:
- ID del cliente
- Nombre completo
- Cédula
- Teléfono
- Email
- Cantidad de servicios
- Acciones (Editar/Eliminar)

#### Agregar Nuevo Cliente

```mermaid
flowchart TD
    A[Click en + Nuevo Cliente] --> B[Abrir Modal]
    B --> C[Llenar Formulario]
    C --> D{Validar Datos}
    D -->|Campos obligatorios vacíos| E[Mostrar error]
    E --> C
    D -->|Cédula duplicada| F[Mostrar error]
    F --> C
    D -->|Datos correctos| G[Enviar al servidor]
    G --> H[Guardar en BD]
    H --> I[Cerrar modal]
    I --> J[Recargar tabla]
    
    style G fill:#d4edda
    style E fill:#f8d7da
    style F fill:#f8d7da
```

**Campos del formulario:**

| Campo | Tipo | Obligatorio | Descripción |
|-------|------|-------------|-------------|
| Nombre | Texto | ✅ | Nombre del cliente |
| Apellido | Texto | ✅ | Apellido del cliente |
| Cédula | Texto | ✅ | Número de identificación único |
| Teléfono | Texto | ❌ | Número de contacto |
| Email | Email | ❌ | Correo electrónico |
| Dirección | Texto largo | ❌ | Dirección de instalación |

**Ejemplo de datos:**
```
Nombre: Juan
Apellido: Pérez
Cédula: 1234567890
Teléfono: 5551234567
Email: juan.perez@email.com
Dirección: Calle Principal 123, Col. Centro
```

#### Editar Cliente

1. Click en el icono ✏️ (Editar) en la fila del cliente
2. Se abre el modal con los datos actuales
3. Modificar los campos deseados
4. Click en "Guardar"

#### Eliminar Cliente

```mermaid
flowchart TD
    A[Click en 🗑️ Eliminar] --> B[Confirmación]
    B --> C{¿Confirmar?}
    C -->|No| D[Cancelar]
    C -->|Sí| E[Eliminar cliente]
    E --> F[Eliminar servicios asociados]
    F --> G[Recargar tabla]
    
    style E fill:#f8d7da
    style G fill:#d4edda
```

⚠️ **ADVERTENCIA**: Al eliminar un cliente, también se eliminarán todos sus servicios asociados.

### 5.4 Gestión de Servicios

#### Ver Lista de Servicios

La tabla muestra:
- ID del servicio
- Cliente asociado
- Plan contratado
- Velocidad
- Precio (MXN)
- IP asignada
- Estado (badge con color)
- Acciones (Editar/Eliminar)

#### Estados de Servicios

```mermaid
stateDiagram-v2
    [*] --> Activo : Nueva instalación
    Activo --> Suspendido : Falta de pago
    Suspendido --> Activo : Pago realizado
    Activo --> Cancelado : Cliente solicita baja
    Suspendido --> Cancelado : Sin pago prolongado
    Cancelado --> [*]
    
    note right of Activo
        Servicio funcionando
        Color: Verde
    end note
    
    note right of Suspendido
        Servicio desactivado temporalmente
        Color: Amarillo
    end note
    
    note right of Cancelado
        Servicio terminado
        Color: Rojo
    end note
```

#### Agregar Nuevo Servicio

**Campos del formulario:**

| Campo | Tipo | Obligatorio | Opciones |
|-------|------|-------------|----------|
| Cliente | Select | ✅ | Lista de clientes |
| Plan | Select | ✅ | Básico, Estándar, Premium, Empresarial |
| Velocidad | Select | ✅ | 10/20/50/100/200 Mbps |
| Precio | Número | ✅ | Precio mensual en MXN |
| Estado | Select | ✅ | activo, suspendido, cancelado |
| IP Asignada | Texto | ❌ | Ej: 192.168.1.100 |
| Fecha Instalación | Fecha | ❌ | Fecha de instalación |
| Fecha Corte | Fecha | ❌ | Día de corte mensual |
| Observaciones | Texto largo | ❌ | Notas adicionales |

**Ejemplo de datos:**
```
Cliente: Juan Pérez - 1234567890
Plan: Premium
Velocidad: 100 Mbps
Precio: 599.00
Estado: activo
IP Asignada: 192.168.1.100
Fecha Instalación: 2026-01-07
Fecha Corte: 2026-02-07
Observaciones: Instalación en piso 2
```

#### Editar Servicio

1. Click en ✏️ (Editar)
2. Modificar campos necesarios
3. Click en "Guardar"

#### Eliminar Servicio

1. Click en 🗑️ (Eliminar)
2. Confirmar eliminación
3. El servicio se elimina permanentemente

---

## 6. Funcionalidades Detalladas

### 6.1 Sistema de Autenticación

```mermaid
sequenceDiagram
    participant U as Usuario
    participant F as Frontend
    participant B as Backend
    participant DB as Database
    
    U->>F: Ingresa credenciales
    F->>B: POST /login (username, password)
    B->>DB: SELECT * FROM admins WHERE username=?
    DB-->>B: admin_data
    B->>B: check_password_hash(password, stored_hash)
    alt Contraseña correcta
        B->>B: session['admin_id'] = admin.id
        B-->>F: redirect('/dashboard')
        F-->>U: Mostrar Dashboard
    else Contraseña incorrecta
        B-->>F: flash('error')
        F-->>U: Mostrar error
    end
```

**Seguridad implementada:**
- ✅ Contraseñas hasheadas con Werkzeug (SHA256)
- ✅ Sesiones seguras con Flask sessions
- ✅ Validación en cada ruta protegida
- ✅ Redirección automática si no hay sesión

### 6.2 CRUD de Clientes

#### Crear Cliente (POST /clientes/nuevo)

```python
# Flujo de datos
Input: {
    "nombre": "Juan",
    "apellido": "Pérez",
    "cedula": "1234567890",
    "telefono": "5551234567",
    "email": "juan@email.com",
    "direccion": "Calle 123"
}

↓ Validación frontend (campos obligatorios)
↓ Envío JSON al backend
↓ Inserción en base de datos
↓ Respuesta JSON

Output: {
    "success": true,
    "id": 1
}
```

#### Leer Clientes (GET /clientes)

```python
# Consulta SQL
SELECT c.*, 
       (SELECT COUNT(*) FROM servicios WHERE cliente_id = c.id) as total_servicios
FROM clientes c
ORDER BY c.created_at DESC

↓ Conversión Row → Dict
↓ Render template
↓ Mostrar tabla HTML
```

#### Actualizar Cliente (PUT /clientes/<id>)

```python
UPDATE clientes 
SET nombre=?, apellido=?, cedula=?, telefono=?, email=?, direccion=?
WHERE id=?
```

#### Eliminar Cliente (DELETE /clientes/<id>)

```python
# Eliminación en cascada
DELETE FROM servicios WHERE cliente_id=?
DELETE FROM clientes WHERE id=?
```

### 6.3 CRUD de Servicios

Similar al CRUD de clientes, pero con relación a la tabla `clientes`.

#### Cálculo de Ingresos

```python
# SQL para calcular ingresos mensuales
SELECT SUM(precio) as total 
FROM servicios 
WHERE estado = 'activo'
```

Solo se suman los servicios en estado **activo**.

---

## 7. Casos de Uso

### Caso de Uso 1: Alta de Nuevo Cliente

**Actor**: Administrador

**Precondición**: Admin ha iniciado sesión

**Flujo Principal**:
1. Admin navega a "Clientes"
2. Click en "+ Nuevo Cliente"
3. Llena el formulario con datos del cliente
4. Click en "Guardar"
5. Sistema valida datos
6. Sistema guarda en base de datos
7. Sistema muestra mensaje de éxito
8. Tabla se actualiza con el nuevo cliente

**Flujo Alternativo 1**: Cédula duplicada
- 5a. Sistema detecta cédula existente
- 5b. Muestra error "La cédula ya existe"
- 5c. Retorna al paso 3

**Flujo Alternativo 2**: Campos obligatorios vacíos
- 5a. Sistema detecta campos vacíos
- 5b. Muestra error de validación HTML5
- 5c. Retorna al paso 3

### Caso de Uso 2: Asignación de Servicio

```mermaid
flowchart TD
    A[Inicio] --> B[Admin selecciona Servicios]
    B --> C[Click + Nuevo Servicio]
    C --> D[Seleccionar cliente del dropdown]
    D --> E[Elegir plan y velocidad]
    E --> F[Ingresar precio]
    F --> G[Establecer estado: activo]
    G --> H[Asignar IP opcional]
    H --> I[Establecer fechas]
    I --> J[Guardar servicio]
    J --> K{¿Datos válidos?}
    K -->|Sí| L[Crear servicio en BD]
    K -->|No| M[Mostrar error]
    M --> E
    L --> N[Actualizar estadísticas]
    N --> O[Fin]
    
    style L fill:#d4edda
    style M fill:#f8d7da
```

### Caso de Uso 3: Suspensión de Servicio por Falta de Pago

**Actor**: Administrador

**Flujo**:
1. Admin identifica cliente moroso
2. Navega a "Servicios"
3. Localiza el servicio del cliente
4. Click en ✏️ (Editar)
5. Cambia estado de "activo" a "suspendido"
6. Agrega observación: "Suspendido por falta de pago"
7. Click en "Guardar"
8. Sistema actualiza estado
9. Ingresos mensuales se recalculan (ya no cuenta este servicio)
10. Badge del servicio cambia a color amarillo

### Caso de Uso 4: Consulta de Ingresos Mensuales

**Actor**: Administrador

**Flujo Simplificado**:
1. Admin accede al Dashboard
2. Sistema calcula: `SUM(precio) WHERE estado = 'activo'`
3. Muestra total en tarjeta "Ingresos Mensuales"
4. Formato: $XXXX.XX MXN

---

## 8. Guía Técnica

### 8.1 Estructura del Código

#### Backend (app.py)

```python
# Estructura principal
Flask App
├── Configuración
│   ├── SECRET_KEY
│   └── DATABASE path
├── Funciones auxiliares
│   ├── get_db() - Conexión a BD
│   └── init_db() - Inicializar BD
├── Rutas de autenticación
│   ├── @app.route('/') - Index
│   ├── @app.route('/login') - Login
│   └── @app.route('/logout') - Logout
├── Rutas del dashboard
│   └── @app.route('/dashboard') - Panel principal
├── Rutas de clientes
│   ├── GET /clientes - Listar
│   ├── POST /clientes/nuevo - Crear
│   ├── PUT /clientes/<id> - Actualizar
│   └── DELETE /clientes/<id> - Eliminar
├── Rutas de servicios
│   ├── GET /servicios - Listar
│   ├── POST /servicios/nuevo - Crear
│   ├── PUT /servicios/<id> - Actualizar
│   └── DELETE /servicios/<id> - Eliminar
└── Main
    └── if __name__ == '__main__'
```

#### Frontend

**Templates (Jinja2)**:
- `base.html`: Template base con navbar y estructura
- `login.html`: Formulario de autenticación
- `dashboard.html`: Panel de estadísticas
- `clientes.html`: Tabla y modal de clientes
- `servicios.html`: Tabla y modal de servicios

**CSS (styles.css)**:
```css
/* Estructura */
:root {} /* Variables CSS */
body {} /* Estilos base */
.navbar {} /* Barra de navegación */
.container {} /* Contenedor principal */
.modal {} /* Modales emergentes */
.data-table {} /* Tablas de datos */
.stat-card {} /* Tarjetas de estadísticas */
```

**JavaScript**:
- `main.js`: Funciones globales y alertas
- `clientes.js`: Lógica CRUD de clientes
- `servicios.js`: Lógica CRUD de servicios

### 8.2 API REST Endpoints

| Método | Endpoint | Descripción | Auth | Body |
|--------|----------|-------------|------|------|
| GET | `/` | Página principal | ❌ | - |
| GET/POST | `/login` | Autenticación | ❌ | username, password |
| GET | `/logout` | Cerrar sesión | ✅ | - |
| GET | `/dashboard` | Panel principal | ✅ | - |
| GET | `/clientes` | Lista de clientes | ✅ | - |
| POST | `/clientes/nuevo` | Crear cliente | ✅ | JSON cliente |
| PUT | `/clientes/<id>` | Actualizar cliente | ✅ | JSON cliente |
| DELETE | `/clientes/<id>` | Eliminar cliente | ✅ | - |
| GET | `/servicios` | Lista de servicios | ✅ | - |
| POST | `/servicios/nuevo` | Crear servicio | ✅ | JSON servicio |
| PUT | `/servicios/<id>` | Actualizar servicio | ✅ | JSON servicio |
| DELETE | `/servicios/<id>` | Eliminar servicio | ✅ | - |

### 8.3 Formato de Respuestas JSON

#### Éxito
```json
{
    "success": true,
    "id": 123
}
```

#### Error
```json
{
    "success": false,
    "message": "Descripción del error"
}
```

### 8.4 Flujo de Petición HTTP

```mermaid
sequenceDiagram
    participant B as Browser
    participant JS as JavaScript
    participant F as Flask Route
    participant DB as SQLite
    
    B->>JS: Usuario hace click
    JS->>JS: Recopilar datos del form
    JS->>F: fetch('/api/endpoint', {method, body})
    F->>F: Validar sesión
    alt Sesión válida
        F->>DB: Ejecutar query SQL
        DB-->>F: Resultado
        F->>F: Procesar datos
        F-->>JS: JSON response
        JS->>JS: Procesar respuesta
        JS->>B: Actualizar DOM
    else Sin sesión
        F-->>JS: 401 Unauthorized
        JS->>B: Redirigir a /login
    end
```

### 8.5 Conexión a Base de Datos

```python
# Patrón usado
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Permite acceso por nombre
    return conn

# Uso típico
conn = get_db()
cursor = conn.cursor()
cursor.execute('SELECT * FROM clientes')
rows = cursor.fetchall()
clientes = [dict(row) for row in rows]  # Convertir a dict
conn.close()
```

**Ventajas**:
- Conexiones efímeras (se cierran tras cada operación)
- No requiere pool de conexiones
- Transacciones automáticas con `commit()`

---

## 9. Resolución de Problemas

### Problema 1: Error al iniciar - "Address already in use"

**Síntoma**: 
```
OSError: [Errno 48] Address already in use
```

**Causa**: El puerto 5000 está siendo usado por otro proceso.

**Solución**:
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

O cambiar el puerto en `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Problema 2: "TypeError: Object of type Row is not JSON serializable"

**Causa**: Los objetos `Row` de SQLite no son directamente serializables.

**Solución**: Ya implementado en el código:
```python
rows = cursor.fetchall()
data = [dict(row) for row in rows]  # Convertir a diccionarios
```

### Problema 3: No se puede conectar desde otro dispositivo

**Causa**: Flask solo escucha en localhost por defecto.

**Solución**: Ya configurado:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

Acceder desde otro dispositivo: `http://IP-DEL-SERVIDOR:5000`

### Problema 4: Base de datos bloqueada

**Síntoma**:
```
sqlite3.OperationalError: database is locked
```

**Causa**: Conexión no cerrada o acceso concurrente.

**Solución**:
- Siempre cerrar conexiones: `conn.close()`
- No usar en producción sin migrar a PostgreSQL/MySQL
- Reiniciar el servidor si persiste

### Problema 5: Sesión no persiste

**Causa**: `SECRET_KEY` no configurada o cambiada.

**Solución**:
```python
app.secret_key = 'clave_secreta_única_y_compleja_123456'
```

Usar una clave segura en producción:
```python
import secrets
app.secret_key = secrets.token_hex(32)
```

---

## 10. Seguridad

### 10.1 Medidas Implementadas

```mermaid
graph TB
    A[Seguridad SISGINET] --> B[Autenticación]
    A --> C[Autorización]
    A --> D[Protección de Datos]
    A --> E[Validación]
    
    B --> B1[Hash de contraseñas SHA256]
    B --> B2[Sesiones Flask]
    
    C --> C1[Verificación en cada ruta]
    C --> C2[Redirección sin sesión]
    
    D --> D1[SQLite local]
    D --> D2[Contraseñas hasheadas]
    
    E --> E1[Validación HTML5]
    E --> E2[Validación backend]
    
    style A fill:#e3f2fd
    style B fill:#fff3e0
    style C fill:#fff3e0
    style D fill:#e8f5e9
    style E fill:#fce4ec
```

### 10.2 Hashing de Contraseñas

```python
# Al crear/cambiar contraseña
from werkzeug.security import generate_password_hash
hashed = generate_password_hash('password123')
# Resultado: pbkdf2:sha256:260000$...

# Al verificar login
from werkzeug.security import check_password_hash
is_valid = check_password_hash(stored_hash, password_ingresado)
```

### 10.3 Protección de Rutas

```python
@app.route('/dashboard')
def dashboard():
    if 'admin_id' not in session:
        return redirect(url_for('login'))
    # ... resto del código
```

Todas las rutas protegidas verifican la sesión primero.

### 10.4 Validación de Entrada

**Frontend (HTML5)**:
```html
<input type="text" required>  <!-- Campo obligatorio -->
<input type="email">  <!-- Valida formato email -->
<input type="number" step="0.01">  <!-- Solo números -->
```

**Backend (Python)**:
```python
# Validación de cédula única
try:
    cursor.execute('INSERT INTO clientes (cedula, ...) VALUES (?, ...)')
except sqlite3.IntegrityError:
    return jsonify({'success': False, 'message': 'Cédula duplicada'})
```

### 10.5 Recomendaciones para Producción

⚠️ **Este sistema es para desarrollo/uso interno. Para producción:**

1. **Cambiar SECRET_KEY**:
```python
app.secret_key = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
```

2. **Usar base de datos robusta**:
   - PostgreSQL
   - MySQL
   - MariaDB

3. **Implementar HTTPS**:
   - Usar certificado SSL/TLS
   - Nginx/Apache como proxy inverso

4. **Agregar límite de intentos de login**:
   - Flask-Limiter
   - Captcha tras varios intentos

5. **Logs de auditoría**:
   - Registrar acciones de admin
   - Logs de cambios en BD

6. **Backup automático**:
   - Respaldo diario de base de datos
   - Almacenamiento remoto

7. **Validación CSRF**:
   - Flask-WTF
   - Tokens CSRF en formularios

8. **Sanitización de SQL**:
   - Ya implementada (parámetros `?`)
   - No concatenar strings en queries

---

## 11. Mantenimiento

### 11.1 Backup de Base de Datos

```bash
# Windows
copy sisginet.db sisginet_backup_%date:~-4,4%%date:~-10,2%%date:~-7,2%.db

# Linux/Mac
cp sisginet.db sisginet_backup_$(date +%Y%m%d).db
```

### 11.2 Restaurar Backup

```bash
# Detener servidor
# Reemplazar archivo
copy sisginet_backup_20260107.db sisginet.db
# Reiniciar servidor
```

### 11.3 Cambiar Contraseña de Admin

```python
# Ejecutar en Python shell
import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect('sisginet.db')
cursor = conn.cursor()

nueva_password = generate_password_hash('nueva_contraseña_segura')
cursor.execute('UPDATE admins SET password = ? WHERE username = ?', 
               (nueva_password, 'admin'))
conn.commit()
conn.close()
```

### 11.4 Limpiar Base de Datos

```sql
-- Eliminar servicios cancelados antiguos
DELETE FROM servicios 
WHERE estado = 'cancelado' 
AND fecha_corte < date('now', '-1 year');

-- Vacunar la base de datos
VACUUM;
```

---

## 12. Ampliaciones Futuras

### Funcionalidades Sugeridas

1. **Módulo de Pagos**
   - Registro de pagos por cliente
   - Historial de transacciones
   - Generación de recibos PDF

2. **Sistema de Notificaciones**
   - Email automático antes del corte
   - SMS para suspensiones
   - WhatsApp Business API

3. **Reportes y Gráficas**
   - Gráficas de ingresos mensuales
   - Reportes de servicios por estado
   - Exportación a Excel/PDF

4. **Gestión de Tickets**
   - Soporte técnico
   - Seguimiento de incidencias
   - Chat con clientes

5. **Portal de Cliente**
   - Login para clientes
   - Ver estado de su servicio
   - Realizar pagos en línea

6. **Multi-usuario**
   - Diferentes roles (Admin, Técnico, Ventas)
   - Permisos granulares
   - Registro de actividad

7. **API REST completa**
   - Endpoints para integración
   - Documentación con Swagger
   - Autenticación con tokens JWT

---

## 13. Glosario

| Término | Definición |
|---------|------------|
| CRUD | Create, Read, Update, Delete - Operaciones básicas de BD |
| Flask | Framework web de Python |
| SQLite | Base de datos relacional embebida |
| Hash | Función criptográfica unidireccional |
| Session | Datos temporales del usuario en el servidor |
| Route | Ruta URL que maneja una petición HTTP |
| Template | Plantilla HTML con lógica Jinja2 |
| Modal | Ventana emergente sobre la página principal |
| API | Application Programming Interface |
| REST | Representational State Transfer |
| JSON | JavaScript Object Notation |
| FK | Foreign Key (Clave foránea) |
| PK | Primary Key (Clave primaria) |

---

## 14. Contacto y Soporte

Para dudas, sugerencias o reportar problemas:

- **Email**: soporte@sisginet.com
- **Documentación**: Este manual
- **Código fuente**: Carpeta del proyecto

---

## 15. Changelog

### Versión 1.0 (Enero 2026)
- ✅ Lanzamiento inicial
- ✅ Sistema de autenticación
- ✅ CRUD de clientes
- ✅ CRUD de servicios
- ✅ Dashboard con estadísticas
- ✅ Interfaz responsive
- ✅ Base de datos SQLite
- ✅ Conversión de moneda a MXN

---

**© 2026 SISGINET - Sistema de Gestión de Internet**

*Desarrollado con ❤️ para optimizar la gestión de servicios ISP*
