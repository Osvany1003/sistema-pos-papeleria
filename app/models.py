# app/models.py
from app import db
from datetime import datetime


class Venta(db.Model):
    __tablename__ = 'ventas'

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, default=datetime.now)
    total = db.Column(db.Float, nullable=False)

    # Relación: Una venta tiene muchos detalles
    # 'cascade="all, delete"' significa que si borras una venta, se borran sus detalles (limpieza automática)
    detalles = db.relationship('DetalleVenta', backref='venta', cascade="all, delete", lazy=True)

    def __repr__(self):
        return f'<Venta {self.id} - ${self.total}>'


class DetalleVenta(db.Model):
    __tablename__ = 'detalle_ventas'

    id = db.Column(db.Integer, primary_key=True)
    venta_id = db.Column(db.Integer, db.ForeignKey('ventas.id'), nullable=False)

    # Aquí guardamos el nombre manual (ej: "Copia oficio").
    # En el futuro, esto podría venir de una tabla de productos.
    producto = db.Column(db.String(200), nullable=False)

    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Float, nullable=False)
    subtotal = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f'<Detalle {self.producto}>'