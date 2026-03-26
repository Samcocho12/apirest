from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# Base de datos en memoria
tareas = []
contador_id = 1

# ── CREAR tarea (POST) ──────────────────────────
@app.route('/tareas', methods=['POST'])
def crear_tarea():
    global contador_id
    datos = request.get_json()
    if not datos or 'titulo' not in datos:
        return jsonify({'error': 'Se requiere el campo titulo'}), 400

    tarea = {
        'id': contador_id,
        'titulo': datos['titulo'],
        'descripcion': datos.get('descripcion', ''),
        'completada': False
    }
    tareas.append(tarea)
    contador_id += 1
    return jsonify(tarea), 201

# ── LEER todas las tareas (GET) ─────────────────
@app.route('/tareas', methods=['GET'])
def obtener_tareas():
    return jsonify(tareas), 200

# ── LEER una tarea por ID (GET) ─────────────────
@app.route('/tareas/<int:id>', methods=['GET'])
def obtener_tarea(id):
    tarea = next((t for t in tareas if t['id'] == id), None)
    if tarea is None:
        return jsonify({'error': 'Tarea no encontrada'}), 404
    return jsonify(tarea), 200

# ── ACTUALIZAR tarea (PUT) ──────────────────────
@app.route('/tareas/<int:id>', methods=['PUT'])
def actualizar_tarea(id):
    tarea = next((t for t in tareas if t['id'] == id), None)
    if tarea is None:
        return jsonify({'error': 'Tarea no encontrada'}), 404

    datos = request.get_json()
    tarea['titulo']      = datos.get('titulo',      tarea['titulo'])
    tarea['descripcion'] = datos.get('descripcion', tarea['descripcion'])
    tarea['completada']  = datos.get('completada',  tarea['completada'])
    return jsonify(tarea), 200

# ── ELIMINAR tarea (DELETE) ─────────────────────
@app.route('/tareas/<int:id>', methods=['DELETE'])
def eliminar_tarea(id):
    global tareas
    tarea = next((t for t in tareas if t['id'] == id), None)
    if tarea is None:
        return jsonify({'error': 'Tarea no encontrada'}), 404

    tareas = [t for t in tareas if t['id'] != id]
    return jsonify({'mensaje': f'Tarea {id} eliminada'}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
