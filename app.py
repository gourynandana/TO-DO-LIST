from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

CATEGORIES = ["All", "Home", "School", "Work", "Personal"]

tasks = []
task_id_counter = 1

@app.route("/", methods=["GET", "POST"])
def todo_list():
    global task_id_counter
    global CATEGORIES

    if request.method == "POST" and "task_description" in request.form:
        new_task_description = request.form.get("task_description")
        
        selected_or_new_category = request.form.get("category_select")
        new_category_name = request.form.get("new_category_name")
        
        if new_category_name and new_category_name.strip():
            final_category = new_category_name.strip()
        elif selected_or_new_category and selected_or_new_category != "new_folder":
            final_category = selected_or_new_category
        else:
            final_category = None 

        if new_task_description and final_category:
            
            if final_category not in CATEGORIES:
                CATEGORIES.append(final_category)
                
                CATEGORIES.sort(key=lambda x: (x != "All", x))
            
            new_task = {
                "id": task_id_counter,
                "description": new_task_description.strip(),
                "category": final_category,
                "done": False
            }
            tasks.append(new_task)
            task_id_counter += 1
            
            return redirect(url_for('todo_list'))
            
    selected_category = request.args.get("filter_category", "All")
    
    if selected_category == "All":
        filtered_tasks = tasks
    else:
        filtered_tasks = [task for task in tasks if task['category'] == selected_category]
            
    return render_template(
        "index.html",
        tasks=filtered_tasks,
        categories=CATEGORIES, 
        selected_category=selected_category
    )

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = 'done' in request.form
            break
            
    current_category = request.args.get("filter_category", "All")
    return redirect(url_for('todo_list', filter_category=current_category))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    
    current_category = request.args.get("filter_category", "All")
    return redirect(url_for('todo_list', filter_category=current_category))

if __name__ == "__main__":
    app.run(debug=True, port=5001)