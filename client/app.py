from flask import Flask, request, jsonify, render_template_string
import os
import requests

app = Flask(__name__)

# Create A HTML Template For The Form.
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Code Executor</title>
    <style>

       body
       {
        font-family: Arial, sans-serif;
        background-color: #e6f2ff;
        padding: 40px;
        text-align: center;
       }

       h1, h2 
       {
           color: #0059b3;
       }

       form
       {
        background-color: #ffffff;
        padding: 25px;
        margin: auto;
        display: inline-block;
        border-radius: 10px;
        box-shadow: 0 0 15px rgba(0, 89, 179, 0.2);
        border: 2px solid #cce0ff;
       }

       select, textarea, input[type="submit"]
       {
        font-size: 16px;
        margin: 10px 0;
        width: 100%;
        max-width: 500px;
        border: 1px solid #80bfff;
        border-radius: 5px;
        padding: 8px;
       }

       textarea 
       {
        height: 200px;
        resize: vertical;
       }

        input[type="submit"]
        {
        background-color: #3399ff;
        color: white;
        cursor: pointer;
        transition: background-color 0.3s;
        }

        input[type="submit"]:hover
        {
        background-color: #1a75ff;
        }

         pre 
        {
        text-align: left;
        background-color: #001f3f;
        color: #e6f7ff;
        padding: 15px;
        border-radius: 5px;
        overflow-x: auto;
        max-width: 800px;
        margin: 20px auto;
        }

    </style>
</head>

<body>
    <h1>Hello: Welcome Again</h1>
    <h2>The Excellenteam In Acadimea Code Executor</h2>
    <form method="post">
        <label>Please Choose Your Programming Language:</label><br>
            <select name="language">
                <option value="python">Python</option>
                <option value="java">Java</option>
                <option value="dart">Dart</option>
            </select><br>
        <label>Code:</label><br>

        <textarea name="code">{{ code }}</textarea><br>
        <input type="submit" value="Execute">
    </form>
    {% if output %}
    <h3>Output:</h3>
    <pre>{{ output }}</pre>
    {% endif %}

</body>
</html>
"""


def send_client_execute_request(language, code):
    """
    - This Function Will Receives A Programing Language, And User Code.
    - And Will Send A Request To The Execution Server, With The Code And The Language.
    - Return The Standrd Output And Error After Code Execution.
    """

    # Send The Execution Request To The Execution Server.
    response = requests.post("http://router:5000/upload", json={
        "language": language,
        "code": code
    })

    if response.status_code != 200 :
        return {"error" : f'Upload Error {response.text}'}
    
    # Run The Code And Get The Response.
    run_code = requests.get(f"http://router:5000/run/{language}")
    return run_code.text


def handle_the_form_submission():
    """
    - At This Function Will Handle The Form Submission From The Web Interface.
    - Will Extract The User Selected Language And Get His Code From The Form.
    - Also Will Send The Code To Execute.
    - And Return The Original Code, And Also The Execute.
    """

    # Get The Code And The Language From The Form.
    lang = request.form["language"]
    code = request.form["code"]

    try:
        # Send The Code To Execution Server, And Get The Run Code Output.
        code_execution_output = send_client_execute_request(lang, code)

    # Handle Any An Unexpected Error.
    except Exception as ex:
        code_execution_output = f'error : {str(ex)}'

    return code, code_execution_output


@app.route("/", methods=["GET", "POST"])
def index():
    """
    - At This Function Will Handle The Main Page Requstes.
    - On The GET : Will Display An Empty Code Form.
    - And At The POST : Will Processes The Form And The Code Execution Results.
    """

    code = ""
    output = ""

    # If User Has Submit The Form. 
    if request.method == "POST":
        code, output = handle_the_form_submission()

    # Render The HTML Form With The Code And Also The Output.
    return render_template_string(HTML_TEMPLATE, code=code, output=output)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
