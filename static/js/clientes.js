let isEditing = false;
let currentId = null;

function openModal() {
    isEditing = false;
    currentId = null;
    document.getElementById('modalTitle').textContent = 'Nuevo Cliente';
    document.getElementById('clienteForm').reset();
    document.getElementById('clienteId').value = '';
    document.getElementById('clienteModal').style.display = 'block';
}

function closeModal() {
    document.getElementById('clienteModal').style.display = 'none';
}

function editCliente(cliente) {
    isEditing = true;
    currentId = cliente.id;
    
    document.getElementById('modalTitle').textContent = 'Editar Cliente';
    document.getElementById('clienteId').value = cliente.id;
    document.getElementById('nombre').value = cliente.nombre;
    document.getElementById('apellido').value = cliente.apellido;
    document.getElementById('cedula').value = cliente.cedula;
    document.getElementById('telefono').value = cliente.telefono || '';
    document.getElementById('email').value = cliente.email || '';
    document.getElementById('direccion').value = cliente.direccion || '';
    
    document.getElementById('clienteModal').style.display = 'block';
}

function deleteCliente(id) {
    if (!confirm('¿Está seguro de eliminar este cliente? Esto también eliminará sus servicios.')) {
        return;
    }
    
    fetch(`/clientes/${id}`, {
        method: 'DELETE'
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert('Cliente eliminado exitosamente', 'success');
            setTimeout(() => location.reload(), 1000);
        } else {
            showAlert('Error al eliminar cliente: ' + data.message, 'error');
        }
    })
    .catch(error => {
        showAlert('Error de conexión', 'error');
        console.error('Error:', error);
    });
}

document.getElementById('clienteForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const formData = {
        nombre: document.getElementById('nombre').value,
        apellido: document.getElementById('apellido').value,
        cedula: document.getElementById('cedula').value,
        telefono: document.getElementById('telefono').value,
        email: document.getElementById('email').value,
        direccion: document.getElementById('direccion').value
    };
    
    const url = isEditing ? `/clientes/${currentId}` : '/clientes/nuevo';
    const method = isEditing ? 'PUT' : 'POST';
    
    fetch(url, {
        method: method,
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(formData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert(`Cliente ${isEditing ? 'actualizado' : 'creado'} exitosamente`, 'success');
            closeModal();
            setTimeout(() => location.reload(), 1000);
        } else {
            showAlert('Error: ' + data.message, 'error');
        }
    })
    .catch(error => {
        showAlert('Error de conexión', 'error');
        console.error('Error:', error);
    });
});

// Cerrar modal al hacer clic fuera
window.onclick = function(event) {
    const modal = document.getElementById('clienteModal');
    if (event.target === modal) {
        closeModal();
    }
}
