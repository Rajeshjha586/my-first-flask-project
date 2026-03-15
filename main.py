from flask import Flask, render_template, request
my_app = Flask("My First Application")

@my_app.route("/sample")
def get_sample_template():
    return render_template("sample.html")

@my_app.route("/user/<username>", methods=["GET"])
def greet_user(username):
    return render_template("greet.html", username=username)

@my_app.route("/user", methods=["GET"])
def get_user():
    username = request.args.get("username")
    return render_template("greet.html", username=username)

if __name__ == "__main__":
    my_app.run(debug=True)