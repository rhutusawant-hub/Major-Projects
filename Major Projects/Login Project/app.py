from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "Rhutu" and password == "1234":
            return "Login Successful!"
        else:
            return "Invalid username or password "

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)