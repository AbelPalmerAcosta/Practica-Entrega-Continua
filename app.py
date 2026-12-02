import os
import socket
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DevOps - Hola Mundo</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        body {
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0284c7 100%);
            color: #f8fafc;
            padding: 20px;
        }
        .card {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(56, 189, 248, 0.3);
            border-radius: 16px;
            padding: 40px 35px;
            max-width: 520px;
            width: 100%;
            text-align: center;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
            backdrop-filter: blur(10px);
        }
        .badge {
            display: inline-block;
            background: rgba(14, 165, 233, 0.15);
            color: #38bdf8;
            border: 1px solid rgba(56, 189, 248, 0.4);
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 0.85rem;
            font-weight: 600;
            letter-spacing: 0.5px;
            margin-bottom: 20px;
        }
        h1 {
            font-size: 1.9rem;
            margin-bottom: 14px;
            line-height: 1.3;
            color: #ffffff;
        }
        p {
            color: #94a3b8;
            font-size: 1rem;
            line-height: 1.6;
            margin-bottom: 25px;
        }
        .info-box {
            background: rgba(30, 41, 59, 0.9);
            border-radius: 10px;
            padding: 14px;
            font-size: 0.9rem;
            color: #cbd5e1;
            border-left: 4px solid #38bdf8;
            text-align: left;
        }
        .info-box span {
            color: #38bdf8;
            font-weight: bold;
        }
        .status-dot {
            height: 10px;
            width: 10px;
            background-color: #22c55e;
            border-radius: 50%;
            display: inline-block;
            margin-right: 6px;
        }
    </style>
</head>
<body>
    <div class="card">
        <div class="badge">🐳 DOCKER + 🐍 PYTHON</div>
        <h1>¡Hola Mundo desde DevOps!</h1>
        <p>Aplicación web contenerizada y desplegada exitosamente siguiendo el ciclo completo de integración y entrega continua.</p>
        <div class="info-box">
            <div><span class="status-dot"></span>Estado: <span>Contenedor Activo</span></div>
            <div style="margin-top: 6px;">ID del Contenedor: <span>{{ hostname }}</span></div>
        </div>
    </div>
</body>
</html>
"""


@app.route("/")
def hola_mundo():
  hostname = socket.gethostname()
  return render_template_string(HTML_TEMPLATE, hostname=hostname)


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)