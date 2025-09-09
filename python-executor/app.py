from flask import Flask, request, jsonify
import os
import uuid
import subprocess


app = Flask(__name__)

# Create A Directory To Save The User's Uploads.
UPLOAD_DIR = "/tmp/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_python_file_path():
    """
    - This Function Will Create The Python File Full Path.
    - Return The Python File Full Path.
    """
    uid = str(uuid.uuid4())
    file_name = f'python_{uid}.py'

    return os.path.join(UPLOAD_DIR, file_name)


def save_code_to_file(code):
    """
    - At This Function Will Receives A Python Code, Create File Path And Write The Code Into.
    - Return The Code File Path. 
    """

    # Get The File Path, And Open It.
    file_path = get_python_file_path()
    with open(file_path, 'w') as wf:
        wf.write(code)

    return file_path


def run_python_code(path):
    """
    - This Function Will Receives A Python File Code, And Will Create A Subprocess And Run It. 
    - Return A CompletedProcess Object With Stdout, Stderr, and The Return Code.
    """
    return subprocess.run(["python3", path], capture_output=True, text=True, timeout=5)


def format_execution_result(result):
    """
    - This Function Will Receives A Sub-Process Result Object.
    - Return A JSON That Response With Stdout, Stderr, And Return Code.
    """
    return jsonify({
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode
    }), 200


def format_timeout_error():
    """
    - This Function Will Return An Error Message That Response That The Execution Timed Out. 
    - And Will Return A JSON With An Error Message And Status 408.
    """
    return jsonify({"error": "The Execution Timed Out"}), 408


@app.route('/execute', methods=['POST'])
def execute():
    """
    - This Function Will Handle The POST Request To Execute The Last Python File.
    - And Will Run The Code, And Return The Result Or The Error In A JSON Format.
    """

    # Get The JSON From The Request Body.
    data = request.get_json()
    code = data.get("code")

    # Check If The Code Is Missing, If So Return Error Message With Status 404.
    if not code:
        return jsonify({"error": "Code Is Missing"}), 404

    # Save The Code Into TMP File And Get His Path.
    try:
        python_file_path = save_code_to_file(code)
        result = run_python_code(python_file_path)
        return format_execution_result(result)

    # Handle The Timeout If The Code Execution Takes Long Time. 
    except subprocess.TimeoutExpired:
        return format_timeout_error()

    # Handle All Other Unexpected Exceptions.
    except Exception as ex:
        return jsonify({"error": str(ex)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
