import random
from flask import Blueprint, Flask, render_template, render_template_string, request, redirect, session, url_for
from pymongo import MongoClient
from datetime import datetime
from ..database import collectionInteraccion, respuestasCollection

dashboard_bp = Blueprint('dashboard', __name__, template_folder='../templates/')

@dashboard_bp.route("/dashboard")
def dashboard():

    pipeline_models = [
        {
            "$group": {
                "_id": "$model",
                "count": {"$sum": 1}
            }
        }
    ]
    models_data = list(collectionInteraccion.aggregate(pipeline_models))

    pipeline_users = [
        {
            "$group": {
                "_id": {
                    "$cond": [
                        {"$eq": ["$user", "Guest"]},
                        "Guest",
                        "User"
                    ]
                },
                "count": {"$sum": 1}
            }
        }
    ]
    users_data = list(collectionInteraccion.aggregate(pipeline_users))

    

    return render_template(
        "dashboard.html",
        models_data=models_data,
        users_data=users_data
    )