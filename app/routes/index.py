
import random
from flask import Blueprint, Flask, render_template, render_template_string, request, redirect, session, url_for
from pymongo import MongoClient
from datetime import datetime
from ..database import collectionInteraccion, respuestasCollection

chat_bp = Blueprint('chat', __name__, template_folder='../templates/')

@chat_bp.route('/toggle_guest', methods=['POST'])
def changeGuestMode() :
    session['guestmode'] = not session.get('guestmode', False)
    return redirect(url_for('chat.index'))



def get_models():
    return respuestasCollection.distinct("model")

def get_random_response(model_name):
    model_data = respuestasCollection.find_one(
        {"model": model_name}
    )

    if not model_data or "responses" not in model_data:
        return "No hay respuestas disponibles para este modelo."

    return random.choice(model_data["responses"])

@chat_bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        prompt = request.form['prompt']
        model = request.form['model']

        # Generación ficticia
        output = get_random_response(model)

        # Guardar en NoSQL
        collectionInteraccion.insert_one({
            "prompt": prompt,
            "model": model,
            "email":session.get("email"),
            "user": session.get("user") if not session.get('guestmode', True) else "Guest",
            "output": output,
            "timestamp": datetime.utcnow().isoformat()
        })
        if session.get("guestmode", True):
            if "guest_interactions" not in session:
                session["guest_interactions"] = []
            
            session["guest_interactions"].append({
                "prompt": prompt,
                "model": model,
                "user": session.get("user") if not session.get('guestmode', True) else "Guest",
                "output": output,
                "timestamp": datetime.utcnow().isoformat()
            })
            session.modified = True
            
        return redirect(url_for('chat.index'))
    if not session.get("email") or session.get('guestmode', True):
        print(session.get("guest_interactions"))
        if session.get("guest_interactions"):
            items = session.get("guest_interactions", [])
        else:
            items = ""
        
    else:
        items = list(collectionInteraccion.find({"email": session.get("email")}).sort("timestamp", -1))
    return render_template("index.html", items=items, models=get_models(), guestmode=session.get('guestmode', True))