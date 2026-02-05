from flask import Blueprint, render_template, request, jsonify
from app import db
from app.models import Venta, DetalleVenta
from datetime import datetime

# Creamos el Blueprint (el mapa de rutas)
bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    # Esta es la página principal (Punto de Venta)
    return render_template('venta.html')


@bp.route('/api/guardar_venta', methods=['POST'])
def guardar_venta():
    # Aquí recibimos los datos de Javascript (JSON)
    data = request.get_json()

    if not data or 'items' not in data:
        return jsonify({'error': 'No hay datos'}), 400

    try:
        # 1. Crear la Venta (Encabezado)
        nueva_venta = Venta(total=data['total'])
        db.session.add(nueva_venta)
        db.session.flush()  # Esto genera el ID de la venta sin guardar todavía

        # 2. Guardar cada producto (Detalles)
        for item in data['items']:
            detalle = DetalleVenta(
                venta_id=nueva_venta.id,
                producto=item['nombre'],
                cantidad=item['cantidad'],
                precio_unitario=item['precio'],
                subtotal=item['subtotal']
            )
            db.session.add(detalle)

        # 3. Confirmar todo en la BD
        db.session.commit()
        return jsonify({'mensaje': 'Venta guardada', 'id': nueva_venta.id}), 200

    except Exception as e:
        db.session.rollback()  # Si falla, deshacer todo
        return jsonify({'error': str(e)}), 500