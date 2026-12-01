from flask import Flask, request
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
# Expone métricas en /metrics para que Prometheus y Grafana monitoreen la app en producción
metrics = PrometheusMetrics(app)

@app.route('/')
def index():
    # VULNERABILIDAD: La entrada del usuario se inserta directamente en la respuesta HTML sin escapado (XSS Reflejado)
    user_input = request.args.get('input', '')
    return f'<h1>Bienvenido a SecureDev: {user_input}</h1>'

@app.route('/health')
def health():
    return {'status': 'ok'}, 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)