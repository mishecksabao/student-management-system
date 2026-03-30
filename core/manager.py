from .models import Student
from .data_structures import StudentLinkedList, StudentQueue, StudentStack

class CollegeManager:
    def __init__(self):
        self.linked_list = StudentLinkedList()
        self.queue = StudentQueue()
        self.stack = StudentStack()
        self._load_from_db()

    def _load_from_db(self):
        for s in Student.objects.all():
            self.linked_list.add(s)

    def add_student(self, sid, name, program, year):
        if self.linked_list.search(sid):
            return False, "Student ID already exists."
        student = Student.objects.create(student_id=sid, student_name=name, program=program, year=year)
        self.linked_list.add(student)
        return True, "Student added successfully."

    def add_to_pending(self, sid):
        student = self.linked_list.delete(sid)
        if student:
            student.delete() 
            self.queue.enqueue(student)
            return True, f"Student {sid} moved to pending queue."
        return False, "Student not found in main list."

    def search_student(self, sid):
        return self.linked_list.search(sid)

    def update_student(self, sid, name, program, year):
        student = self.linked_list.update(sid, name, program, year)
        if student:
            student.save() 
            return True, "Student updated successfully."
        return False, "Student not found."

    def process_pending(self):
        if self.queue.is_empty():
            return False, "Pending queue is empty."
        student = self.queue.dequeue()
        student.save()
        self.linked_list.add(student)
        return True, f"Student {student.student_id} processed from pending to main list."

    def delete_student(self, sid):
        student = self.linked_list.delete(sid)
        if student:
            student.delete() 
            self.stack.push(student) 
            return True, f"Student {sid} deleted. (Can be undone)"
        return False, "Student not found."

    def undo_delete(self):
        if self.stack.is_empty():
            return False, "Nothing to undo."
        student = self.stack.pop() 
        student.save() 
        self.linked_list.add(student) 
        return True, f"Successfully restored student {student.student_id}."


# ==========================================
# LAZY SINGLETON PATTERN (Error Prevention)
# ==========================================
_manager_instance = None

def get_manager():
    global _manager_instance
    if _manager_instance is None:
        _manager_instance = CollegeManager()
    return _manager_instance