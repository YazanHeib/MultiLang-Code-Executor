from flask import Flask, request, jsonify
import os
import uuid
import requests

app = Flask(__name__)

# Create A Directory To Save The User's Uploads.
UPLOAD_DIR = "/tmp/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_file_name(language, uid):
    """
    - At This Function Will Receives A File And Will Check If Exists.
    - Return The Full File Name.
    """
    return f'{language}_{uid}.txt'


def is_matching_file(file_Name, language):
    """
    - This Function Will Receives A File Name And Programing Language.
    - And Will Check If File Is In The Expected Pattern.
    - Return True If The File Is Matching, False Otherwise.   
    """
    if file_Name.startswith(f'{language}_') and file_Name.endswith(".txt"):
        return True
    else:
        return False


def find_the_latest_file(language):
    """
    - This Function Will Receives Language, And Will Search The Last Language File.
    - Return The Last Modifed Language File, Othrewise None.
    """

    last_file = [os.path.join(UPLOAD_DIR, file)
                 for file in os.listdir(UPLOAD_DIR)
                 if is_matching_file(file, language)
                 ]

    if not last_file:
        return None
    else:
        # Sort The Files List To Get The Last One.
        last_file.sort(key=os.path.getmtime, reverse=True)
        return last_file[0]


def get_executor_url(language):
    """
    - This Function Will Receives A Programing Language Name.
    - Return The Address Of The Server That Handles The Code Running.  
    """

    executor_url = {
        "dart": "http://dart-executor:5000/execute",
        "java": "http://java-executor:5000/execute",
        "python": "http://python-executor:5000/execute"
    }
    return executor_url.get(language)


def get_uid():
    """
    - At This Function Will Create A Unique Identifier And Return It.
    """
    return str(uuid.uuid4())


def save_the_uploaded_file(language, code):
    """
    - This Function Will Receives A Programing Language Name And Code File.
    - And Will Saved The Code Into The File At The Uploads Directory.
    - File Name Will Be In This Format 'Language_Unique Identifier.txt'
    """

    # Create A Unique Identifier And Also The File Path.
    uid = get_uid()
    file_name = get_file_name(language, uid)
    file_path = os.path.join(UPLOAD_DIR, file_name)

    # Open The File And Write The Code Into.
    with open(file_path, 'w') as wf:
        wf.write(code)
    return file_name


def read_uploaded_file_code(language):
    """
    - At This Function Will Receives A Programing Language,
    - And Will Search The File That Matches The Pattern '<language>_<uid>.txt'. 
    - At The Uploads Directory, And Read It.
    - Return The Code From The First Matching File, None If No File Founded.
    """

    # Get The Latest File.
    latest_file = find_the_latest_file(language)
    if not latest_file:
        return None

    else:
        with open(latest_file, 'r') as rf:
            return rf.read()


def send_to_executor(language, code):
    """
    - This Function Will Receives A Programing Language Name And Code File.
    - Send The Code To Appropriate Language Executor With POST Request.
    - If The Programing Language Is Not Supported Will Return Status 400.
    - And If Can't Connect To The Executor Will Return Status 502.
    - Otherwise Will Return The Response And The Response Status Code.
    """

    url = get_executor_url(language)

    if not url:
        return {"error": f"Unsupported language: {language}"}, 400

    else:
        try:
            # Send The Code To The Executor, With POST Request.
            response = requests.post(url, json={"code": code})
            return response.json(), response.status_code

        except requests.exceptions.RequestException:
            # If The Connect To The Executor Failed.
            return {"error": f'Could Not Connect To {language} Executor'}, 502


@app.route('/upload', methods=['POST'])
def upload():
    """
    - At This Function Will Send The Code To The Executor Using Post Request.
    - Return The Executor Json Response, Otherwise Error With Appropriate Status.
    """

    # Parse JSON body instead of form-data
    data = request.get_json()
    code = data.get("code")
    language = data.get('language')

    if not code or not language:
        return jsonify({"error": "Missing Code Or Language"}), 400

    # Save The Uploaded File.
    file_name = save_the_uploaded_file(language, code)
    return jsonify({"message": f'Code Is Received, file : {file_name}'}), 200


@app.route('/run/<language>', methods=['GET'])
def run(language):
    """
    - This Function Will Receives A Programing Language.
    - Handles A GET Request To Execute Code For A Specific Language.
    - Read The Appropriate File Send To The Executor.
    - And Return The Response With The Status.
    """

    # Read The Code File by The Language That Given.
    code = read_uploaded_file_code(language)
    if code is None:
        return jsonify({"error": "Code File Not Found"}), 404

    # Send The Code To The Executor And Get The Executor Response And Status Code.
    response, status = send_to_executor(language, code)
    return jsonify(response), status


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
