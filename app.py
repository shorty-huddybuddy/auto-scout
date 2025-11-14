# app.py
from flask import Flask, render_template
import database # Import our database module

app = Flask(__name__) # Initialize the Flask app

@app.route('/')
def index():
    """The main homepage route."""
    
    # Get all jobs from the database
    jobs = database.get_all_jobs()
    
    # 'render_template' looks for 'index.html' in the 'templates' folder
    # and passes the 'jobs' list to it.
    return render_template('index.html', jobs=jobs, job_count=len(jobs))

# This allows you to run with 'python app.py'
if __name__ == '__main__':
    # debug=True reloads the server on code changes
    app.run(debug=True)