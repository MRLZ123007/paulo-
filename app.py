from flask import Flask, render_template_string, request
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Site Flask</title>
    <style>
        body {
            background: #0f172a;
            color: #e5e7eb;
            font-family: Arial;
            margin: 0;
        }
        header {
            background: #020617;
            padding: 20px;
            text-align: center;
        }
        .imagens-lado {
            display: flex;
            gap: 20px;
            justify-content: center;
            flex-wrap: wrap;
        }
        .img-container {
            position: relative;
            max-width: 300px;
        }
        .img-container img {
            width: 100%;
            border-radius: 12px;
        }
        .texto-em-cima {
            position: absolute;
            top: 10px;
            left: 50%;
            transform: translateX(-50%);
            background: rgba(0,0,0,0.6);
            padding: 6px 10px;
            border-radius: 8px;
            color: #38bdf8;
            font-weight: bold;
            white-space: nowrap;
        }
    </style>
</head>
<body>

<header>
    <h1>Meu site Flask</h1>
</header>

<div class="imagens-lado">
    <img src="/static/image.png">

    <div class="img-container">
        <img src="/static/graggle.jpg">
        <div class="texto-em-cima">ESSE É O GRAGGLE</div>
    </div>
</div>

</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run()
