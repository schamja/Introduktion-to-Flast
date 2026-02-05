import os
from flask import Flask, request, render_template

# Findet den Ordner, in dem diese app.py Datei liegt
base_dir = os.path.abspath(os.path.dirname(__file__))
template_dir = os.path.join(base_dir, 'templates')

app = Flask(__name__, template_folder=template_dir)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/greet')
def greet():
    # Daten sicher abrufen
    user = request.args.get('username', 'World').strip() or 'World'
    food = request.args.get('favfood', '').strip()

    if food:
        msg = f"Ich liebe {food} auch!"
    else:
        msg = "Du hast kein Lieblingsessen angegeben."

    # Die Variablen 'name' und 'botschaft' werden an das Template geschickt
    return render_template('greet.html', name=user, botschaft=msg)

def debug():
    import os
    files = os.listdir(os.path.join(os.path.abspath(os.path.dirname(__file__)), 'templates'))
    return f"Gefundene Dateien im templates-Ordner: {files}"


if __name__ == "__main__":
    app.run(host= "0.0.0.0", port = 5001,debug=True)