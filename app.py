from flask import Flask, request, redirect
import json
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    archivo = 'suscripciones.json'
    if not os.path.exists(archivo):
        with open(archivo, 'w') as f:
            json.dump([], f)

    if request.method == 'POST':
        accion = request.form.get('accion')
        with open(archivo, 'r') as f:
            datos = json.load(f)

        if accion == 'crear':
            nuevo_id = max([d['id'] for d in datos], default=0) + 1
            precio = 10 if request.form.get('plan') == 'Basic' else 20
            datos.append({
                'id': nuevo_id,
                'nombre': request.form.get('nombre'),
                'email': request.form.get('email'),
                'plan': request.form.get('plan'),
                'total': precio * 1.15
            })
        
        elif accion == 'editar':
            id_edit = int(request.form.get('id'))
            for d in datos:
                if d['id'] == id_edit:
                    d['nombre'] = request.form.get('nombre')
                    d['email'] = request.form.get('email')
                    d['plan'] = request.form.get('plan')
                    precio = 10 if d['plan'] == 'Basic' else 20
                    d['total'] = precio * 1.15

        with open(archivo, 'w') as f:
            json.dump(datos, f)
        return redirect('/')

    if request.args.get('eliminar'):
        with open(archivo, 'r') as f:
            datos = json.load(f)
        datos = [d for d in datos if d['id'] != int(request.args.get('eliminar'))]
        with open(archivo, 'w') as f:
            json.dump(datos, f)
        return redirect('/')

    with open(archivo, 'r') as f:
        datos = json.load(f)

    edit_id = request.args.get('edit_id')
    edit_item = next((d for d in datos if d['id'] == int(edit_id)), None) if edit_id else None

    html = """
    <style>
        body { font-family: sans-serif; margin: 40px; background: #f4f4f4; }
        .card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { padding: 12px; border: 1px solid #ddd; text-align: left; }
        th { background: #333; color: white; }
        input, select { padding: 8px; margin: 5px; }
        .btn { padding: 8px 15px; cursor: pointer; border: none; border-radius: 4px; color: white; }
        .btn-add { background: #28a745; }
        .btn-edit { background: #ffc107; color: black; }
        .btn-del { background: #dc3545; text-decoration: none; font-size: 13px; }
    </style>
    <div class="card">
        <h1>Suscripciones (Spaghetti)</h1>
        <form method="POST">
            <input type="hidden" name="accion" value='""" + ("editar" if edit_item else "crear") + """'>
            <input type="hidden" name="id" value='""" + (str(edit_item['id']) if edit_item else "") + """'>
            <input name="nombre" placeholder="Nombre" value='""" + (edit_item['nombre'] if edit_item else "") + """' required>
            <input name="email" placeholder="Email" value='""" + (edit_item['email'] if edit_item else "") + """' required>
            <select name="plan">
                <option value="Basic" """ + ("selected" if edit_item and edit_item['plan']=='Basic' else "") + """>Basic</option>
                <option value="Gold" """ + ("selected" if edit_item and edit_item['plan']=='Gold' else "") + """>Gold</option>
            </select>
            <button type="submit" class="btn btn-add">""" + ("Actualizar" if edit_item else "Suscribir") + """</button>
            """ + ("<a href='/'>Cancelar</a>" if edit_item else "") + """
        </form>
        <table>
            <tr><th>ID</th><th>Nombre</th><th>Email</th><th>Plan</th><th>Total (IVA)</th><th>Acciones</th></tr>
    """
    for d in datos:
        html += f"""
            <tr>
                <td>{d['id']}</td><td>{d['nombre']}</td><td>{d['email']}</td><td>{d['plan']}</td><td>${d['total']:.2f}</td>
                <td>
                    <a href='/?edit_id={d['id']}' class="btn btn-edit">Editar</a>
                    <a href='/?eliminar={d['id']}' class="btn btn-del">Borrar</a>
                </td>
            </tr>"""
    
    return html + "</table></div>"

if __name__ == '__main__':
    app.run(debug=True)