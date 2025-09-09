from flask import Flask, request, jsonify
import os
import uuid
import subprocess

app = Flask(__name__)

# Create A Directory To Save The User's Uploads.
UPLOAD_DIR = "/tmp/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_dart_file_path():
    """
    - This Function Will Create A Uniqe File Path For A Temporary dart File.
    - Return The Path For A Temporary dart File.
    """

    uid = str(uuid.uuid4())
    file_name = f'main_{uid}.dart'

    return os.path.join(UPLOAD_DIR, file_name)


def save_the_dart_code(code):
    """
    - This Function Will Receives A Dart Code, And Will Create dart File.
    - And Will Write And Save The Code Into, Return The Dart Code File Path.
    """

    dart_file_path = get_dart_file_path()

    # Open The File, And Write The Code Into.
    with open(dart_file_path, "w") as rf:
        rf.write(code)

    return dart_file_path


def run_the_dart_code(path):
    """
    - This Function Will Receives A Dart File Path, And Will Create A Sub-process And Run It.
    - Return A Completed Process Object The Contain: Stdout, Stderr, And The Return Code.
    """
    return subprocess.run(["dart", path], capture_output=True, text=True, timeout=5)


def format_execution_result(result):
    """
    - This Function Will Receives A CompletedProcess Object.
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
    - Return A JSON With Error Message And 408 Status.
    """
    return jsonify({"error": "The Execution Timed Out"}), 408


@app.route("/execute", methods=["POST"])
def execute():
    """
    - At This Function Will Handle A POST Request To Execute The Dart File.
    - And Will Run The Code, And Will Return The Run Code Result.
    - Or The Error Message If The Code Is Not Run.
    """

    # Get The Request Data From The Request.
    data = request.get_json()
    code = data.get("code")

    # Check If 'code' Field Is Missing.
    if not code:
        return jsonify({"error": "The Code Is Missing"}), 400

    try:
        # Save The Dart Code Into File, And Run It. 
        dart_file_oath = save_the_dart_code(code)
        run_result = run_the_dart_code(dart_file_oath)

        # Return The Execution Result
        return format_execution_result(run_result)

    # Handle The Timeout Errors.
    except subprocess.TimeoutExpired:
        return format_timeout_error()

    # Handle The Other Exceptions.
    except Exception as ex:
        return jsonify({"error": str(ex)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
