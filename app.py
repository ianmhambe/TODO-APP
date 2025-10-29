from flask import Flask, request, render_template_string

app = Flask(__name__)

# In-memory task list
tasks = []

# HTML template for the To-Do List
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>To-Do List</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <h1>To-Do List</h1>
    <p>Welcome to mhambe to do list</p>
    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Enter a task" required>
        <button type="submit">Add Task</button>

    </form>
    <ul>
        {% for task in tasks %}
            <li>{{ task }}</li>
        {% endfor %}
    </ul>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form['task']
    tasks.append(task)
    return render_template_string(HTML_TEMPLATE, tasks=tasks)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)