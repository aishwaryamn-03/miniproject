from flask import Flask, render_template, request
import config

app = Flask(__name__)

@app.route('/add', methods=['GET', 'POST'])
def add_feedback():
    """
    This function handles the feedback form.
    GET: Shows the form
    POST: Processes submitted data
    """
    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')

        return f"Feedback submitted by {name}"

    return render_template('add_feedback.html')


if __name__ == "__main__":
    app.run(port=5000, debug=config.DEBUG)