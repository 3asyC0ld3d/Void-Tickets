import threading
from flask import Flask

# Initialize the Flask application
app = Flask('')

@app.route('/')
def home():
    """Defines the root route. This is the endpoint the hosting service will ping."""
    return "Bot is alive and running!"

def run_server():
    """Starts the Flask server."""
    # Running on 0.0.0.0 makes it accessible externally, and port 8080 is common for Render/similar services.
    # Set the port via environment variable if necessary, but 8080 is a good default.
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    """Starts the Flask server in a separate thread."""
    # Create a new thread for the server so it doesn't block the main bot process
    server_thread = threading.Thread(target=run_server)
    server_thread.daemon = True # Allows the main program to exit even if the thread is still running
    server_thread.start()
    print("Web server started successfully on a separate thread.")

# --- Helper Functions for Monitoring (Optional) ---
# You can add more routes here for monitoring status, uptime, etc.

# Example route to check uptime (requires saving start time in main.py)
# @app.route('/status')
# def status():
#     return {"status": "ok", "uptime_seconds": (time.time() - start_time)}
