from locust import HttpUser, task, SequentialTaskSet, TaskSet, between
from faker import Faker
import random

fake = Faker("ru_RU")


class TodoTasks(TaskSet):
    @task(5)
    def view_todos(self):
        self.client.get("/api/todos")
    
    @task(5)
    def view_todos_active(self):
        self.client.get("/api/todos?filter=active")
    
    @task(5)
    def view_todos_completed(self):
        self.client.get("/api/todos?filter=completed")
    
    @task(5)
    def view_homepage(self):
        self.client.get("/")
    
    @task(1)
    def create_todo(self):
        todo_data = {
            "text": fake.sentence(nb_words=5),
            "completed": False
        }
        self.client.post("/api/todos", json=todo_data)
    
    @task(1)
    def create_todo_with_completed(self):
        todo_data = {
            "text": fake.sentence(nb_words=4),
            "completed": True
        }
        self.client.post("/api/todos", json=todo_data)
    
    @task(1)
    def create_todo_short(self):
        todo_data = {
            "text": fake.word(),
            "completed": False
        }
        self.client.post("/api/todos", json=todo_data)


class TodoManagementTasks(TaskSet):
    def on_start(self):
        todo_data = {
            "text": fake.sentence(nb_words=4),
            "completed": False
        }
        self.client.post("/api/todos", json=todo_data)
    
    @task(5)
    def view_todos(self):
        self.client.get("/api/todos")
    
    @task(5)
    def view_todo_details(self):
        todo_id = random.randint(1, 100)
        self.client.get(f"/api/todos/{todo_id}")
    
    @task(1)
    def create_new_todo(self):
        todo_data = {
            "text": fake.sentence(nb_words=6),
            "completed": False
        }
        self.client.post("/api/todos", json=todo_data)
    
    @task(1)
    def update_todo(self):
        todo_id = random.randint(1, 100)
        update_data = {
            "text": fake.sentence(nb_words=4),
            "completed": random.choice([True, False])
        }
        self.client.put(f"/api/todos/{todo_id}", json=update_data)
    
    @task(1)
    def delete_todo(self):
        todo_id = random.randint(1, 100)
        self.client.delete(f"/api/todos/{todo_id}")


class UserFlowTasks(SequentialTaskSet):
    @task
    def step1_view_todos(self):
        self.client.get("/api/todos")
    
    @task
    def step2_create_todo(self):
        todo_data = {
            "text": fake.sentence(nb_words=6),
            "completed": False
        }
        self.client.post("/api/todos", json=todo_data)
    
    @task
    def step3_view_todos_again(self):
        self.client.get("/api/todos")


class WebsiteUser(HttpUser):
    wait_time = between(1, 3)
    host = "http://localhost:3000"
    
    tasks = [TodoTasks, TodoManagementTasks]


class RegisteredUser(HttpUser):
    wait_time = between(2, 5)
    host = "http://localhost:3000"
    
    tasks = [UserFlowTasks]
