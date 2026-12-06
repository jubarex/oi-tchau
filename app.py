import random

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def raiz():
    return jsonify(resposta=random.choice(["oi", "tchau"]))


@app.get("/health")
def health():
    return {"status": "ok"}, 200
