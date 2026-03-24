from flask import Flask, render_template, abort, request

# Ahora Flask usará su configuración oficial por defecto
app = Flask(__name__)

# --- TU BASE DE DATOS (Añadimos /static/ a las imágenes) ---
base_de_datos = {
    'cats': {
        'siames': {
            'nombre': 'Siamés',
            'seccion': 'gatos',
            'imagen': 'static/imagenes/gatos/siames.jpg', # <-- Nota el static/
            'caracteristicas': 'Ojos azules, cuerpo esbelto...',
            'descripcion_larga': 'El gato siamés es una de las primeras...'
        },
        'maine_coon': {
            'nombre': 'Maine Coon',
            'seccion': 'gatos',
            'imagen': 'static/imagenes/gatos/nº2.jpg', # <-- Nota el static/
            'caracteristicas': 'Gigante gentil...',
            'descripcion_larga': 'Es la raza de gato doméstico más grande...'
        }
    },
    'dogs': {
        'golden': {
            'nombre': 'Golden Retriever (O Gaviota)',
            'seccion': 'perros',
            'imagen': 'static/imagenes/perros/nº1.jpg', # <-- Nota el static/
            'caracteristicas': 'Pelaje dorado o plumas...',
            'descripcion_larga': 'Excelente perro/ave de compañía...'
        }
    }
}

# --- RUTAS ---

# 1. Ruta Principal: El Catálogo
@app.route("/")
def index():
    # Atrapamos lo que el usuario escribió en el buscador (si no escribió nada, queda vacío '')
    # Le ponemos .lower() para convertir todo a minúsculas y que la búsqueda no falle por mayúsculas
    query = request.args.get('q', '').lower()
    
    # Si el buscador está vacío, mostramos todo el catálogo normal
    if not query:
        return render_template('catalogo.html', datos=base_de_datos, busqueda_actual=query)
    
    # Si el usuario buscó algo, creamos un diccionario vacío para guardar los resultados
    resultados_filtrados = {}
    
    # Recorremos nuestra base de datos buscando coincidencias
    for seccion, animales in base_de_datos.items():
        animales_coincidentes = {}
        for id_animal, animal in animales.items():
            # Buscamos en el nombre O en las características
            if query in animal['nombre'].lower() or query in animal['caracteristicas'].lower():
                animales_coincidentes[id_animal] = animal
        
        # Si encontramos animales en esta sección, los guardamos en los resultados
        if animales_coincidentes:
            resultados_filtrados[seccion] = animales_coincidentes
            
    # Enviamos los resultados filtrados a la plantilla
    return render_template('catalogo.html', datos=resultados_filtrados, busqueda_actual=query)

if __name__ == "__main__":
    print("🚀 Servidor Dinámico de Animales en el puerto 5000...")
    app.run(debug=True, port=5000)