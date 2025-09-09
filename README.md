# Multi-Language Code Execution System

## Overview
This project is a **multi-container system** built with **Docker** and **Flask**, allowing users to write and run code in **Python**, **Java**, and **Dart** directly from a simple web interface.  

The system uses a **Client → Router → Executor** architecture:
- **Client** : Web interface where the users can write the code and choose the programming language.
- **Router** : Receives the code from the client, stores it, and forwards it to the correct executor service.
- **Executors** : Run the code securely in isolated containers (Python, Java, Dart).



## System Components
The system consists of **5 containers**:
1. **client** – Flask web app that provides the UI.
2. **router** – Manages requests, saves code, and sends it to the right executor.
3. **python-executor** – Runs the Python code (Python 3.12).
4. **java-executor** – Compiles and runs the Java code (OpenJDK 17).
5. **dart-executor** – Runs the Dart code (Dart SDK).



## Directory Structure
```bash
├── client/
│   ├── app.py
│   └── Dockerfile
├── dart-executor/
│   ├── app.py
│   └── Dockerfile
├── java-executor/
│   ├── app.py
│   └── Dockerfile
├── python-executor/
│   ├── app.py
│   └── Dockerfile
├── router/
│   ├── app.py
│   └── Dockerfile
├── docker-compose.yml
├── README.md
└── .gitignore
```



## How to Run the Project

1. **Install Docker**  
  Follow the official guide To install docker: [Install Docker](https://docs.docker.com/get-docker)


2. Build and start the containers
```bash
  docker-compose build
  docker-compose up
```

3. Access the web interface
  Open your browser and go to: 
    http://localhost:8080



## Example Usage

  ### **Python**:
        print("Hello from Python!")

        

  ## **Java**:  
        public class Main   
        {  
          public static void main(String[] args)    
          {    
            System.out.println("Hello from Java!");      
          }      
        }

        
  
  ## **Dart**:   
        void main()    
        {    
          print("Hello from Dart!");     
        }     




## Notes

- Each executor runs in an isolated container for safety.
- Execution time is limited (timeout ~5 seconds).
- Errors (compilation/runtime) are also returned to the UI.


## Development (without Docker)

If you prefer to run the services locally without Docker, you can use a Python virtual environment:

1. **Create the virtual environment**
  ```bash
  python3 -m venv venv
  ```

2. Activate the environment
  - Linux / macOS / WSL:
    ```bash
    source venv/bin/activate
    ```

  - Windows (PowerShell):
    ```bash
    source venv/bin/activate
    ```

3. Install dependencies
  ```bash
  pip install -r requirements.txt
  ```

  - (create a requirements.txt file with the following content)
    ```bash 
    flask
    requests
    ```

4. Run a service manually
  - For example, to run the Python executor locally:
    ```bash
    cd python-executor
    python app.py
    ```

5. Deactivate the environment when finished
  ```bash
  deactivate 
  ```

## Credits
Developed by: **Yazan Heib**.  
As part of the **Excellent program** at Tel-Hai Academic College.