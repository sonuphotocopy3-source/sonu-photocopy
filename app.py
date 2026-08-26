from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Sonu Photocopy - Jehanabad</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 0;
                background: #f3f4f6;
                text-align: center;
            }

            .header {
                background: #111827;
                color: white;
                padding: 40px 20px;
            }

            h1 {
                margin: 0;
                font-size: 40px;
            }

            .container {
                max-width: 850px;
                margin: 30px auto;
                background: white;
                padding: 30px;
                border-radius: 15px;
            }

            .service {
                display: inline-block;
                padding: 12px 18px;
                margin: 8px;
                background: #e5e7eb;
                border-radius: 8px;
            }

            .whatsapp {
                display: inline-block;
                margin-top: 20px;
                padding: 15px 25px;
                background: #25D366;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-size: 18px;
            }
        </style>
    </head>

    <body>

        <div class="header">
            <h1>SONU PHOTOCOPY</h1>
            <p>Jehanabad, Bihar</p>
            <p>Fast & Affordable Printing Services</p>
        </div>

        <div class="container">

            <h2>हमारी सेवाएँ</h2>

            <div class="service">Photocopy</div>
            <div class="service">B/W Print</div>
            <div class="service">Color Print</div>
            <div class="service">PDF Print</div>
            <div class="service">Scanning</div>
            <div class="service">Spiral Binding</div>
            <div class="service">Computer Repair</div>

            <h2>WhatsApp पर Order करें</h2>

            <a class="whatsapp"
               href="https://wa.me/+919931356141"
               target="_blank">
               WhatsApp करें
            </a>

            <h2>📍 Shop Location</h2>
            <p>Jehanabad, Bihar</p>

        </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)