# --- LINKED LIST ---
class StudentNode:
    def __init__(self, student):
        self.student = student
        self.next = None

class StudentLinkedList:
    def __init__(self):
        self.head = None

    def add(self, student):
        new_node = StudentNode(student)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def search(self, sid):
        current = self.head
        while current:
            if current.student.student_id == sid:
                return current.student
            current = current.next
        return None

    def update(self, sid, name, program, year):
        current = self.head
        while current:
            if current.student.student_id == sid:
                current.student.student_name = name
                current.student.program = program
                current.student.year = year
                return current.student
            current = current.next
        return None

    def delete(self, sid):
        current = self.head
        prev = None
        while current:
            if current.student.student_id == sid:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return current.student
            prev = current
            current = current.next
        return None

    def to_list(self):
        students = []
        current = self.head
        while current:
            students.append(current.student)
            current = current.next
        return students

# --- QUEUE ---
class QueueNode:
    def __init__(self, student):
        self.student = student
        self.next = None

class StudentQueue:
    def __init__(self):
        self.front = self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, student):
        new_node = QueueNode(student)
        if self.rear is None:
            self.front = self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            return None
        temp = self.front
        self.front = temp.next
        if self.front is None:
            self.rear = None
        return temp.student

    def to_list(self):
        students = []
        current = self.front
        while current:
            students.append(current.student)
            current = current.next
        return students

# --- STACK ---
class StackNode:
    def __init__(self, student):
        self.student = student
        self.next = None

class StudentStack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, student):
        new_node = StackNode(student)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            return None
        temp = self.top
        self.top = self.top.next
        return temp.student

    def to_list(self):
        students = []
        current = self.top
        while current:
            students.append(current.student)
            current = current.next
        return students