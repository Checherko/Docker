import os
import pytest
from app import app, db, Task

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()

def test_index_route(client):
    """Тестируем главную страницу"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Flask' in response.data

def test_get_tasks_empty(client):
    """Тестируем получение пустого списка задач"""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    assert response.json == []

def test_add_and_get_task(client):
    """Тестируем добавление и получение задачи"""
    with app.app_context():
        task = Task(title='Test Task')
        db.session.add(task)
        db.session.commit()
    
    response = client.get('/api/tasks')
    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]['title'] == 'Test Task'
