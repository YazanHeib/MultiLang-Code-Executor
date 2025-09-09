from flask import Flask, request, jsonify
import os
import uuid
import subprocess

app = Flask(__name__)

# Create A Directory To Save The User's Uploads.
UPLOAD_DIR = "/tmp/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_jave_file_path():
    """
    - This Function Will Create A Uniqe File Path For A Temporary Java File.
    - Return The Path For A Temporary Java File.
    """
    file_name = f'Main.java'

    return os.path.join(UPLOAD_DIR, file_name)


def save_java_code(code):
    """
    - At This Function Will Receives A Java Code, Create File Path And Write The Code Into.
    - Return The Java Code File Path. 
    """

    # Get The File Path, And Open It.
    file_path = get_jave_file_path()
    with open(file_path, 'w') as wf:
        wf.write(code)

    return file_path


def get_the_class_name(file_path):
    """
    - At This Function Will Receives A File Path, And Will Return The Class Name.
    """
    file_basename = os.path.basename(file_path)
    class_name = os.path.splitext(file_basename)[0]

    return class_name


def get_java_run_result(code_result, dir_path, class_name):
    """
    - This Function Will Receives The Code Compiling Result, And If The Compilation Failed
    - Will Return The Output And The Compilation Error, Otherwise Will Run The Compiling Code.
    - And Will Reuturn The Standard Output, The Standard Error, And The Return Code. 
    """

    # If The Compilation Is Failed.
    if code_result.returncode != 0:
        return code_result.stdout, code_result.stderr, code_result.returncode

    else:
        # Run The Compiled File With The Main Class.
        run_result = subprocess.run(["java", "-cp", dir_path, class_name], capture_output=True, text=True, timeout=5)
        return run_result.stdout, run_result.stderr, run_result.returncode


def compile_run_java_code(file_patg):
    """
    - At This Function Will Receives A File Path That Contain Java Code, 
    - And Will Compile And Run The Code, Return Stdout, Stderr, And The Return Code.
    """

    # Extracting The Directory Path From The File Path, And Extract The Class Name.
    directory_path = os.path.dirname(file_patg)
    java_class_name = get_the_class_name(file_patg)

    try:
        # Try To Compile The Java File.
        compile_code = subprocess.run(["javac", file_patg], capture_output=True, text=True, timeout=5)

        # Run The Java File If The Compilation Is Succsess.
        compile_result = get_java_run_result(compile_code, directory_path, java_class_name)
        return compile_result

    # If The File Take A Long Time To Compile. 
    except subprocess.TimeoutExpired:
        return {"error": "Execution timed out"}, 408


def format_execution_result(stdout, stderr, returncode):
    """
    - This Function Will Receives The Output Of Running The Java Code.
    - Return A JSON That Response With Stdout, Stderr, And Return Code.
    """
    return jsonify({
        "stdout": stdout,
        "stderr": stderr,
        "returncode": returncode
    }), 200


@app.route("/execute", methods=["POST"])
def execute():
    """
    - This Function Will Handle The POST Request To Execute The Last Java File.
    - Will Save The Code As Java File, Compile The Code And Run It.
    - Will Return The Standrd Output And Error, Also The Return Code In Json Format
    """

    # Extract The Data From The Request Body.
    data = request.get_json()
    code = data.get("code")

    # Check If The Code Is Exist.
    if not code:
        return jsonify({"error": "The Code Is Missing"}), 400

    try:
        # Save The Code To Java File, And Run The File.
        java_path = save_java_code(code)
        stdout, stderr, returncode = compile_run_java_code(java_path)

        # Return The Output As A Json Format.
        return format_execution_result(stdout, stderr, returncode)

    except Exception as ex:
        return jsonify({"error": str(ex)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
