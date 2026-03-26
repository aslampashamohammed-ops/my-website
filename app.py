from flask import Flask, send_from_directory

app = Flask(__name__)

# Route for homepage
@app.route("/")
def home():
    return send_from_directory('.', 'index.html')

# Route for second page
@app.route("/main.html")
def main():
    return send_from_directory('.', 'main.html')

# Run app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)