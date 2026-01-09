from flask import Flask, render_template, request, redirect, url_for, abort
app = Flask(__name__)

# Sample data - your tasks list
TASKS = [
    {'id': 1, 'title': 'Learn Flask', 'status': 'Completed', 'priority': 'High'},
    {'id': 2, 'title': 'Build To-Do App', 'status': 'In Progress', 'priority': 'Medium'},
    {'id': 3, 'title': 'Push to GitHub', 'status': 'Pending', 'priority': 'Low'},
]

# Home page - display all tasks
@app.route('/')
def index():
    return render_template('index.html', tasks=TASKS)

# Add new task
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        status = request.form.get('status', 'Pending')
        priority = request.form.get('priority', 'Low')
        if title:
            new_id = max([task['id'] for task in TASKS], default=0) + 1
            TASKS.append({
                'id': new_id,
                'title': title,
                'status': status,
                'priority': priority
            })
            return redirect(url_for('index'))
    return render_template('add.html')

# View single task details
@app.route('/task/<int:id>')
def task_detail(id):
    task = next((t for t in TASKS if t['id'] == id), None)
    if not task:
        abort(404)
    return render_template('task.html', task=task)

# About page
@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(debug=True)
