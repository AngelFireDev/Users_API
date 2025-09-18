from flask import Flask, request, jsonify
from models import db, Usuario, Marcas
import bcrypt
import urllib.parse
from datetime import datetime

# SQL Server
params = urllib.parse.quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=LAPTOP-VSF5OKOU\\SQLDEVELOPER;"
    "DATABASE=IntelligentDevicesDB;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = f"mssql+pyodbc:///?odbc_connect={params}"
db.init_app(app)

# Create Users
@app.route('/usuarios', methods=['POST'])
def create_users():
    datos = request.get_json()

    campos = ['tipo_documento', 'numero_documento', 'nombres', 'email', 'clave']
    if not all(c in datos for c in campos):
        return jsonify({'error': 'Faltan campos obligatorios'}), 400

    clave_encriptada = bcrypt.hashpw(datos['clave'].encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    nuevo = Usuario(
        tipo_documento = datos['tipo_documento'],
        numero_documento = datos['numero_documento'],
        nombres = datos['nombres'],
        email = datos['email'],
        clave = clave_encriptada,
        created_date = datetime.now()
    )

    db.session.add(nuevo)
    db.session.commit()
    return jsonify({'mensaje': 'Usuario creado correctamente'}), 201

# List Users
@app.route('/usuarios', methods=['GET'])
def get_users():
    usuarios = Usuario.query.all()
    resultado = []

    for u in usuarios:
        resultado.append({
            'id': u.id,
            'tipo_documento': u.tipo_documento,
            'numero_documento': u.numero_documento,
            'nombres': u.nombres,
            'email': u.email,
            'created_date': u.created_date.strftime('%Y-%m-%d %H:%M:%S') if u.created_date else None
        })

    return jsonify(resultado), 200

# Update Users
@app.route('/usuarios/<int:id>', methods=['PUT'])
def update_users(id):
    usuario = Usuario.query.get(id)

    if not usuario:
        return jsonify({'mensaje': 'Usuario no existe'}), 404

    datos = request.get_json()

    usuario.tipo_documento = datos.get('tipo_documento', usuario.tipo_documento)
    usuario.numero_documento = datos.get('numero_documento', usuario.numero_documento)
    usuario.nombres = datos.get('nombres', usuario.nombres)
    usuario.email = datos.get('email', usuario.email)

    if 'clave' in datos:
        usuario.clave = bcrypt.hashpw(datos['clave'].encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    db.session.commit()
    return jsonify({'mensaje': 'Usuario actualizado correctamente'}), 200

# Delete Users
@app.route('/usuarios/<int:id>', methods=['DELETE'])
def delete_users(id):
    usuario = Usuario.query.get(id)

    if not usuario:
        return jsonify({'mensaje': 'Usuario no existe'}), 404

    db.session.delete(usuario)
    db.session.commit()
    return jsonify({'mensaje': 'Usuario eliminado exitosamente'}), 200



# Create Marcas
@app.route('/marcas', methods=['POST'])
def create_marcas():
    datos = request.get_json()

    nuevo = Marcas(
        nombre = datos['nombre']
    )

    db.session.add(nuevo)
    db.session.commit()
    return jsonify({'mensaje': 'Marca creada correctamente'}), 201

# List Marcas
@app.route('/marcas', methods=['GET'])
def get_marcas():
    marcas = Marcas.query.all()
    resultado = []

    for u in marcas:
        resultado.append({
            'id': u.id,
            'nombre': u.nombre
        })

    return jsonify(resultado), 200

# Update Marcas
@app.route('/marcas/<int:id>', methods=['PUT'])
def update_marcas(id):
    marcas = Marcas.query.get(id)

    if not marcas:
        return jsonify({'mensaje': 'Marca no existe'}), 404

    datos = request.get_json()

    marcas.nombre = datos.get('nombre', marcas.nombre)

    db.session.commit()
    return jsonify({'mensaje': 'Marca actualizada correctamente'}), 200

# Delete Marcas
@app.route('/marcas/<int:id>', methods=['DELETE'])
def delete_marcas(id):
    marcas = Marcas.query.get(id)

    if not marcas:
        return jsonify({'mensaje': 'Marca no existe'}), 404

    db.session.delete(marcas)
    db.session.commit()
    return jsonify({'mensaje': 'Marca eliminada exitosamente'}), 200

# Execute
if __name__ == '__main__':
    app.run(debug=True)
