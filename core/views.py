import json
from django.shortcuts import render
from .manager import get_manager

def index(request):
    manager = get_manager()
    
    message = ""
    message_type = "success"
    active_tab = "active"
    search_query = ""
    
    displayed_students = manager.linked_list.to_list()

    if request.method == "POST":
        action = request.POST.get("action")
        sid = request.POST.get("student_id", "").strip()
        name = request.POST.get("student_name", "").strip()
        program = request.POST.get("program", "").strip()
        year = request.POST.get("year", "").strip()

        if action == "Search":
            search_query = request.POST.get("search_query", "").strip()
            if search_query:
                displayed_students = [
                    s for s in displayed_students 
                    if search_query.lower() in s.student_id.lower() or search_query.lower() in s.student_name.lower()
                ]
            active_tab = "active"

        elif action == "Add Student":
            if sid and name and program and year:
                success, message = manager.add_student(sid, name, program, int(year))
                message_type = "success" if success else "danger"
            else:
                message, message_type = "Please fill out all fields to add a student.", "warning"

        elif action == "Update Student":
            if sid and name and program and year:
                success, message = manager.update_student(sid, name, program, int(year))
                message_type = "success" if success else "danger"
            else:
                message, message_type = "Please fill out all fields to update.", "warning"

        elif action == "Move to Pending":
            success, message = manager.add_to_pending(sid)
            message_type = "success" if success else "danger"

        elif action == "Delete Student":
            success, message = manager.delete_student(sid)
            message_type = "success" if success else "danger"

        elif action == "Restore Student":
            success, message = manager.undo_delete()
            message_type = "success" if success else "warning"
            active_tab = "trash"

        elif action == "Approve Pending":
            success, message = manager.process_pending()
            message_type = "success" if success else "warning"
            active_tab = "pending"

        if action != "Search":
            search_query = ""
            displayed_students = manager.linked_list.to_list()

    # Prepare data for JavaScript Auto-fill
    students_data = [
        {"id": s.student_id, "name": s.student_name, "program": s.program, "year": s.year} 
        for s in manager.linked_list.to_list()
    ]
    students_json = json.dumps(students_data)

    context = {
        "active_tab": active_tab,
        "displayed_students": displayed_students,
        "pending_students": manager.queue.to_list(),
        "deleted_students": manager.stack.to_list(),
        "message": message,
        "message_type": message_type,
        "search_query": search_query,
        "students_json": students_json, # New variable for JS
    }
    return render(request, "core/index.html", context)