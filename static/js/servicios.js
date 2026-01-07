let isEditing = false;
let currentId = null;

function openModal() {
    isEditing = false;
    currentId = null;
    document.getElementById('modalTitle').textContent = 'Nuevo Servicio';
    document.getElementById('servicioForm').reset();
    document.getElementById('servicioId').value = '';
    document.getElementById('servicioModal').style.display = 'block';
}

function closeModal() {
    document.getElementById('servicioModal').style.display = 'none';
}

function editServicio(servicio) {
    isEditing = true;
    currentId = servicio.id;
    
    document.getElementById('modalTitle').textContent = 'Editar Servicio';
    document.getElementById('servicioId').value = servicio.id;
    document.getElementById('cliente_id').value = servicio.cliente_id;
    document.getElementById('plan').value = servicio.plan;
    document.getElementById('velocidad').value = servicio.velocidad;
    document.getElementById('precio').value = servicio.precio;
    document.getElementById('estado').value = servicio.estado;
    document.getElementById('ip_asignada').value = servicio.ip_asignada || '';
    document.getElementById('fecha_instalacion').value = servicio.fecha_instalacion || '';
    document.getElementById('fecha_corte').value = servicio.fecha_corte || '';
    document.getElementById('observaciones').value = servicio.observaciones || '';
    
    document.getElementById('servicioModal').style.display = 'block';
}

function deleteServicio(id) {
    if (!confirm('¿Está seguro de eliminar este servicio?')) {
        return;
    }
    
    fetch(`/servicios/${id}`, {
        method: 'DELETE'
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showAlert('Servicio eliminado exitosamente', 'success');
            setTimeout(() => location.reload(), 1000);
        } else {
            showAlert('Error al eliminar servicio: ' + data.message, 'error');
        }
    })
    .catch(error => {
        showAlert('Error de conexión', 'error');
        console.error('Error:', error);
    });
}

document.getElementById('servicioForm').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const formData = {
        cliente_id: document.getElementById('cliente_id').value,
        plan: document.getElementById('plan').value,
        velocidad: document.getElementById('velocidad').value,
        precio: parseFloat(document.getElementById('precio').value),
        estado: document.getElementById('estado').value,
        ip_asignada: document.getElementById('ip_asignada').value,
        fecha_instalacion: document.getElementById('fecha_instalacion').value,
        fecha_corte: document.getElementById('fecha_corte').value,
        observaciones: document.getElementById('observaciones').value
    };
    
    const url = isEditing ? `/servicios/${currentId}` : '/servicios/nuevo';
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
            showAlert(`Servicio ${isEditing ? 'actualizado' : 'creado'} exitosamente`, 'success');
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
    const modal = document.getElementById('servicioModal');
    if (event.target === modal) {
        closeModal();
    }
}
