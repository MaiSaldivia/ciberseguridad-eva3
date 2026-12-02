from flask import Flask, request, render_template_string
from prometheus_flask_exporter import PrometheusMetrics
app = Flask(__name__)

# Expone métricas en /metrics para que Prometheus y Grafana monitoreen la app en producción
metrics = PrometheusMetrics(app)

@app.after_request
def add_security_headers(response):
    # Mitiga XSS e inyección de contenido (CWE-693)
    response.headers['Content-Security-Policy'] = "default-src 'self'; form-action 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'self';"
    # Mitiga Clickjacking (CWE-1021)
    response.headers['X-Frame-Options'] = 'DENY'
    # Evita MIME-sniffing
    response.headers['X-Content-Type-Options'] = 'nosniff'
    # Políticas de aislamiento Cross-Origin y permisos
    response.headers['Cross-Origin-Embedder-Policy'] = 'require-corp'
    response.headers['Cross-Origin-Opener-Policy'] = 'same-origin'
    response.headers['Cross-Origin-Resource-Policy'] = 'same-origin'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
    # Oculta información de versión del servidor
    response.headers['Server'] = 'SecureDev'
    return response

@app.route('/')
def index():
    # REMEDIADO (CWE-79): Jinja2 escapa automáticamente las variables en el HTML, bloqueando XSS reflejado
    user_input = request.args.get('input', '')
    return render_template_string('<h1>Bienvenido a SecureDev: {{ user_input }}</h1>', user_input=user_input)

@app.route('/health')
def health():
    return {'status': 'ok'}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
