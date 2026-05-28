from flask import Flask, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

REQUEST_COUNT = Counter(
    'app_requests_total',
    'Jami sorovlar soni',
    ['method', 'endpoint']
)

REQUEST_LATENCY = Histogram(
    'app_request_latency_seconds',
    'Sorov vaqti',
    ['endpoint']
)

@app.route('/')
def home():
    REQUEST_COUNT.labels(method='GET', endpoint='/').inc()
    return '<h1>Monitoring app ishlayapti!</h1>'

@app.route('/slow')
def slow():
    REQUEST_COUNT.labels(method='GET', endpoint='/slow').inc()
    with REQUEST_LATENCY.labels(endpoint='/slow').time():
        time.sleep(1)
    return '<h1>Sekin sahifa (1 sekund)</h1>'

@app.route('/metrics')
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )

@app.route('/health')
def health():
    return 'OK', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
