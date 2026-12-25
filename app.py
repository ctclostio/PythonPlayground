from flask import Flask, render_template
import subprocess
import sys
import os
import threading

app = Flask(__name__)

SNAKE_GAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'snake_game.py')

# The running game, so that a refresh or second click doesn't open another window
snake_process = None
snake_lock = threading.Lock()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/snake')
def snake():
    global snake_process

    # Get the Python executable path
    python_exe = sys.executable
    
    # Launch snake game in a new process, unless one is still open
    with snake_lock:
        if snake_process is None or snake_process.poll() is not None:
            snake_process = subprocess.Popen([python_exe, SNAKE_GAME])
    
    # Return a simple page indicating the game has been launched
    return """
    <html>
    <head>
        <title>Snake Game Launched</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background-color: #f4f4f4;
            }
            .message {
                text-align: center;
                padding: 20px;
                background: white;
                border-radius: 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }
        </style>
    </head>
    <body>
        <div class="message">
            <h2>Snake Game Launched!</h2>
            <p>The game opens in its own window. If it is already running, switch to that window.</p>
            <p><a href="/">Return to Home</a></p>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)