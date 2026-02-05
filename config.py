# config.py
import os


class Config:
    # Formato: mysql+pymysql://USUARIO:PASSWORD@HOST/NOMBRE_BD
    # Si tu usuario es 'root' y no tiene contraseña, borra 'TU_CONTRASEÑA' pero deja los dos puntos.
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:031003Ovy@127.0.0.1/pos_papeleria_db'
    # Desactiva notificaciones innecesarias para ahorrar memoria
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Una llave secreta para seguridad (necesaria para formularios)
    SECRET_KEY = 'papeleria-super-secreta-key'