from flask import current_app as app
from flask import render_template, request, jsonify, redirect, url_for
from . import db
from .models import ExamQuestion, ExamResult, AccidentStat
import json

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quienes')
def quienes():
    return render_template('quienes.html')

@app.route('/introduccion')
def introduccion():
    return render_template('introduccion.html')




@app.route('/sustancias')
def sustancias():
    return render_template('sustancias.html')


@app.route('/consecuencias')
def consecuencias():
    return render_template('consecuencias.html')


@app.route('/estadisticas')
def estadisticas():
    # Traer últimos 3 años (si hay datos)
    stats = AccidentStat.query.order_by(AccidentStat.year.desc()).limit(3).all()
    stats = list(reversed(stats)) # ordenar ascendente por año
    return render_template('estadisticas.html', stats=stats)


# Juego
@app.route('/juego')
def juego():
    return render_template('juego.html')


# IA simple: endpoint que recibe `q` y devuelve respuesta
FAQ = [
    ("¿qué hago si me olvidé el cinturón?", "Siempre detente antes de arrancar y usa el cinturón. Es obligatorio y salva vidas."),
    ("alcohol y manejo", "No manejes si tomaste alcohol. El límite legal varía; en muchos casos 0.5 g/L es referencia. Mejor 0."),
    ("prioridad en una rotonda", "En general, el que está dentro de la rotonda tiene prioridad, pero respetá la señalización local."),
]

@app.route('/ai', methods=['GET','POST'])
def ai_chat():
    q = request.values.get('q','').lower()
    # búsqueda por palabra clave simple
    for pattern, answer in FAQ:
        if any(word in q for word in pattern.split()):
            return jsonify({"answer": answer})
    # coincidencia por palabras clave
    if 'alcohol' in q or 'bebidas' in q:
        return jsonify({"answer": "Evitar alcohol al volante. Consulta límites y sanciones en tu provincia."})
    return jsonify({"answer": "Lo siento, aún no sé esa respuesta. Podés dejar la pregunta y la añadiremos a nuestras FAQ."})
 
 
# Examen: recibir respuestas y guardar
@app.route('/examen', methods=['GET','POST'])
def examen():
    if request.method == 'GET':
        # cargar preguntas (si no hay, crear algunas de ejemplo)
        qlist = ExamQuestion.query.all()
        if not qlist:
            # semilla de ejemplo
            sample = [
                ExamQuestion(question='¿Cuál es la posición correcta del cinturón?', choices=json.dumps(['Sobre la clavícula','Debajo del brazo','Detrás de la espalda']), answer='Sobre la clavícula'),
                ExamQuestion(question='¿Qué hacer si consumiste alcohol?', choices=json.dumps(['Manejar igual','Tomar taxi o chofer designado','Esperar 10 minutos']), answer='Tomar taxi o chofer designado')
                ]
            db.session.add_all(sample)
            db.session.commit()
            qlist = ExamQuestion.query.all()
        return render_template('examen.html', questions=qlist)
        # POST: evaluar
    answers = dict(request.form)
    questions = ExamQuestion.query.all()
    correct = 0
    for q in questions:
        user = answers.get(str(q.id),'')
        if user == q.answer:
            correct += 1
            total = len(questions)
            score = correct/total*100
            res = ExamResult(score=score, total=total)
        db.session.add(res)
        db.session.commit()
        return render_template('examen.html', result={'score':score,'total':total,'correct':correct})
