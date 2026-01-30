from flask import Flask, request, jsonify
from flask_cors import CORS
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

app = Flask(__name__)
CORS(app)  # Dit MOET er staan om WebStorm binnen te laten


@app.route('/')
def home():
    return "Quantum Engine is ONLINE. Gebruik /simulate om te rekenen."


@app.route('/simulate')
def simulate():
    try:
        n = int(request.args.get('qubits', 2))
        qc = QuantumCircuit(n)
        qc.h(0)
        for i in range(n - 1):
            qc.cx(i, i + 1)
        qc.measure_all()

        sim = AerSimulator()
        # Voer de simulatie uit
        counts = sim.run(qc, shots=1024).result().get_counts()
        return jsonify(counts)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == '__main__':
    # We draaien op poort 5000 zonder SSL (geen HTTPS)
    app.run(host='127.0.0.1', port=5000, debug=True)