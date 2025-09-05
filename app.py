import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64

# Initialize the Flask app
app = Flask(__name__)

# Configure the SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define the Task model (the database table)
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200), nullable=False)
    due_date = db.Column(db.Date, nullable=True)
    priority = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), default='To Do')
    created_date = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Task {self.id}>'

# Create the database and tables within the application context
with app.app_context():
    db.create_all()

# Main route for displaying tasks
@app.route('/')
def index():
    tasks = Task.query.order_by(Task.created_date).all()
    return render_template('index.html', tasks=tasks)

# Route to add a new task
@app.route('/add', methods=['POST'])
def add_task():
    description = request.form.get('description')
    due_date = datetime.strptime(request.form.get('due_date'), '%Y-%m-%d').date() if request.form.get('due_date') else None
    priority = request.form.get('priority')
    
    new_task = Task(description=description, due_date=due_date, priority=priority)
    db.session.add(new_task)
    db.session.commit()
    
    return redirect(url_for('index'))

# Route to update a task (change status)
@app.route('/update/<int:task_id>', methods=['POST'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    new_status = request.form.get('status')
    
    if new_status == 'Done':
        task.status = 'Done'
    elif new_status == 'In Progress':
        task.status = 'In Progress'
    elif new_status == 'To Do':
        task.status = 'To Do'

    db.session.commit()
    return redirect(url_for('index'))

# Route to delete a task
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('index'))

# Dashboard route
@app.route('/dashboard')
def dashboard():
    tasks = Task.query.all()
    data = [{
        'description': t.description,
        'due_date': t.due_date,
        'priority': t.priority,
        'status': t.status,
        'created_date': t.created_date,
    } for t in tasks]

    df = pd.DataFrame(data)

    img_priority_base64 = None
    img_status_base64 = None
    
    if not df.empty:
        df['created_date'] = pd.to_datetime(df['created_date'])

        sns.set_style("whitegrid")

        # --- Generate Visualizations ---
        
        # 1. Task Status Breakdown (To Do vs In Progress vs Done)
        status_counts = df['status'].value_counts()
        plt.figure(figsize=(8, 6))
        sns.barplot(x=status_counts.index, y=status_counts.values, palette='coolwarm')
        plt.title('Task Status Breakdown', fontsize=16)
        plt.xlabel('Status', fontsize=12)
        plt.ylabel('Number of Tasks', fontsize=12)
        plt.ylim(0, max(status_counts.values) + 2)
        img_status = BytesIO()
        plt.savefig(img_status, format='png')
        plt.close()
        img_status.seek(0)
        img_status_base64 = base64.b64encode(img_status.getvalue()).decode('utf8')
        
        # 2. Tasks by Priority
        priority_counts = df['priority'].value_counts()
        plt.figure(figsize=(8, 6))
        sns.barplot(x=priority_counts.index, y=priority_counts.values, palette='viridis')
        plt.title('Task Distribution by Priority', fontsize=16)
        plt.xlabel('Priority', fontsize=12)
        plt.ylabel('Number of Tasks', fontsize=12)
        plt.ylim(0, max(priority_counts.values) + 2)
        img_priority = BytesIO()
        plt.savefig(img_priority, format='png')
        plt.close()
        img_priority.seek(0)
        img_priority_base64 = base64.b64encode(img_priority.getvalue()).decode('utf8')

    return render_template('dashboard.html', 
                           img_priority=img_priority_base64, 
                           img_status=img_status_base64)

if __name__ == '__main__':
    app.run(debug=True)