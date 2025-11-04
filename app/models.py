from . import db
from datetime import datetime


class ExamQuestion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(500), nullable=False)
    choices = db.Column(db.String(1000), nullable=False) # JSON string
    answer = db.Column(db.String(200), nullable=False)


class ExamResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Float, nullable=False)
    total = db.Column(db.Integer, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)


class AccidentStat(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.Integer, nullable=False)
    accidents = db.Column(db.Integer, nullable=False)
    injuries = db.Column(db.Integer, nullable=True)
    deaths = db.Column(db.Integer, nullable=True)