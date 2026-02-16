function limpiarFormulario() {
    document.getElementById('imcForm').reset();
    document.getElementById('peso').value = '';
    document.getElementById('altura').value = '';
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

function validarFormulario(event) {
    const peso = document.getElementById('peso').value.trim();
    const altura = document.getElementById('altura').value.trim();
    let errores = [];
    
    if (!peso) {
        errores.push('⚠️ Debe ingresar su peso.');
    } else if (isNaN(peso)) {
        errores.push('⚠️ El peso debe ser un número válido.');
    } else if (parseFloat(peso) === 0) {
        errores.push('⚠️ El peso no puede ser cero.');
    } else if (parseFloat(peso) < 0) {
        errores.push('⚠️ El peso no puede ser negativo.');
    }
    
    if (!altura) {
        errores.push('⚠️ Debe ingresar su altura.');
    } else if (isNaN(altura)) {
        errores.push('⚠️ La altura debe ser un número válido.');
    } else if (parseFloat(altura) === 0) {
        errores.push('⚠️ La altura no puede ser cero.');
    } else if (parseFloat(altura) < 0) {
        errores.push('⚠️ La altura no puede ser negativa.');
    }
    
    if (errores.length > 0) {
        event.preventDefault();
        mostrarAlerta(errores);
        return false;
    }
    
    return true;
}

function mostrarAlerta(errores) {
    let mensaje = 'Por favor, verifique los siguientes errores:\n\n';
    errores.forEach((error, index) => {
        mensaje += `${index + 1}. ${error}\n`;
    });
    
    alert(mensaje);
}

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('imcForm');
    if (form) {
        form.addEventListener('submit', validarFormulario);
    }
    
    const pesoInput = document.getElementById('peso');
    const alturaInput = document.getElementById('altura');
    
    if (pesoInput) {
        pesoInput.addEventListener('keypress', function(e) {
            if (e.key === '-' || e.key === 'e' || e.key === 'E') {
                e.preventDefault();
            }
        });
    }
    
    if (alturaInput) {
        alturaInput.addEventListener('keypress', function(e) {
            if (e.key === '-' || e.key === 'e' || e.key === 'E') {
                e.preventDefault();
            }
        });
    }
});