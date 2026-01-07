from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'sisginet_secret_key_2026'

DATABASE = 'sisginet.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    # Tabla de administradores
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabla de clientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            cedula TEXT UNIQUE NOT NULL,
            telefono TEXT,
            email TEXT,
            direccion TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabla de servicios de internet
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS servicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            plan TEXT NOT NULL,
            velocidad TEXT NOT NULL,
            precio REAL NOT NULL,
            estado TEXT DEFAULT 'activo',
            ip_asignada TEXT,
            fecha_instalacion DATE,
            fecha_corte DATE,
            observaciones TEXT,
            FOREIGN KEY (cliente_id) REFERENCES clientes (id)
        )
    ''')
    
    # Crear admin por defecto si no existe
    cursor.execute('SELECT * FROM admins WHERE username = ?', ('admin',))
    if cursor.fetchone() is None:
        hashed_password = generate_password_hash('admin123')
        cursor.execute('INSERT INTO admins (username, password) VALUES (?, ?)', 
                      ('admin', hashed_password))
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    if 'admin_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM admins WHERE username = ?', (username,))
        admin = cursor.fetchone()
        conn.close()
        
        if admin and check_password_hash(admin['password'], password):
            session['admin_id'] = admin['id']
            session['admin_username'] = admin['username']
            flash('Inicio de sesión exitoso', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'admin_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Estadísticas
    cursor.execute('SELECT COUNT(*) as total FROM clientes')
    total_clientes = cursor.fetchone()['total']
    
    cursor.execute('SELECT COUNT(*) as total FROM servicios WHERE estado = "activo"')
    servicios_activos = cursor.fetchone()['total']
    
    cursor.execute('SELECT COUNT(*) as total FROM servicios WHERE estado = "suspendido"')
    servicios_suspendidos = cursor.fetchone()['total']
    
    cursor.execute('SELECT SUM(precio) as total FROM servicios WHERE estado = "activo"')
    ingresos_mensuales = cursor.fetchone()['total'] or 0
    
    conn.close()
    
    return render_template('dashboard.html', 
                         total_clientes=total_clientes,
                         servicios_activos=servicios_activos,
                         servicios_suspendidos=servicios_suspendidos,
                         ingresos_mensuales=ingresos_mensuales)

@app.route('/clientes')
def clientes():
    if 'admin_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT c.*, 
               (SELECT COUNT(*) FROM servicios WHERE cliente_id = c.id) as total_servicios
        FROM clientes c
        ORDER BY c.created_at DESC
    ''')
    clientes_rows = cursor.fetchall()
    conn.close()
    
    # Convertir Row objects a diccionarios
    clientes_list = [dict(row) for row in clientes_rows]
    
    return render_template('clientes.html', clientes=clientes_list)

@app.route('/clientes/nuevo', methods=['POST'])
def nuevo_cliente():
    if 'admin_id' not in session:
        return jsonify({'success': False, 'message': 'No autorizado'}), 401
    
    data = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO clientes (nombre, apellido, cedula, telefono, email, direccion)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (data['nombre'], data['apellido'], data['cedula'], 
              data['telefono'], data['email'], data['direccion']))
        conn.commit()
        cliente_id = cursor.lastrowid
        conn.close()
        return jsonify({'success': True, 'id': cliente_id})
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'success': False, 'message': 'La cédula ya existe'})
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'message': str(e)})

@app.route('/clientes/<int:id>', methods=['PUT'])
def actualizar_cliente(id):
    if 'admin_id' not in session:
        return jsonify({'success': False, 'message': 'No autorizado'}), 401
    
    data = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            UPDATE clientes 
            SET nombre=?, apellido=?, cedula=?, telefono=?, email=?, direccion=?
            WHERE id=?
        ''', (data['nombre'], data['apellido'], data['cedula'], 
              data['telefono'], data['email'], data['direccion'], id))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'message': str(e)})

@app.route('/clientes/<int:id>', methods=['DELETE'])
def eliminar_cliente(id):
    if 'admin_id' not in session:
        return jsonify({'success': False, 'message': 'No autorizado'}), 401
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('DELETE FROM servicios WHERE cliente_id=?', (id,))
        cursor.execute('DELETE FROM clientes WHERE id=?', (id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'message': str(e)})

@app.route('/servicios')
def servicios():
    if 'admin_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT s.*, c.nombre, c.apellido, c.cedula
        FROM servicios s
        JOIN clientes c ON s.cliente_id = c.id
        ORDER BY s.id DESC
    ''')
    servicios_rows = cursor.fetchall()
    
    cursor.execute('SELECT * FROM clientes ORDER BY nombre')
    clientes_rows = cursor.fetchall()
    
    conn.close()
    
    # Convertir Row objects a diccionarios
    servicios_list = [dict(row) for row in servicios_rows]
    clientes_list = [dict(row) for row in clientes_rows]
    
    return render_template('servicios.html', servicios=servicios_list, clientes=clientes_list)

@app.route('/servicios/nuevo', methods=['POST'])
def nuevo_servicio():
    if 'admin_id' not in session:
        return jsonify({'success': False, 'message': 'No autorizado'}), 401
    
    data = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO servicios (cliente_id, plan, velocidad, precio, estado, 
                                   ip_asignada, fecha_instalacion, fecha_corte, observaciones)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (data['cliente_id'], data['plan'], data['velocidad'], data['precio'],
              data['estado'], data['ip_asignada'], data['fecha_instalacion'], 
              data['fecha_corte'], data['observaciones']))
        conn.commit()
        servicio_id = cursor.lastrowid
        conn.close()
        return jsonify({'success': True, 'id': servicio_id})
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'message': str(e)})

@app.route('/servicios/<int:id>', methods=['PUT'])
def actualizar_servicio(id):
    if 'admin_id' not in session:
        return jsonify({'success': False, 'message': 'No autorizado'}), 401
    
    data = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            UPDATE servicios 
            SET cliente_id=?, plan=?, velocidad=?, precio=?, estado=?, 
                ip_asignada=?, fecha_instalacion=?, fecha_corte=?, observaciones=?
            WHERE id=?
        ''', (data['cliente_id'], data['plan'], data['velocidad'], data['precio'],
              data['estado'], data['ip_asignada'], data['fecha_instalacion'], 
              data['fecha_corte'], data['observaciones'], id))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'message': str(e)})

@app.route('/servicios/<int:id>', methods=['DELETE'])
def eliminar_servicio(id):
    if 'admin_id' not in session:
        return jsonify({'success': False, 'message': 'No autorizado'}), 401
    
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute('DELETE FROM servicios WHERE id=?', (id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True})
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
