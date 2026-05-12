import os
import json
import pytest
from unittest.mock import patch, MagicMock

os.environ.setdefault('DATABASE_URL', 'postgresql://test:test@localhost/test')

from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@patch('app.get_db')
def test_get_data_returns_list(mock_get_db, client):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchall.return_value = [
        {'id': 1, 'title': 'Test task', 'created_at': '2024-01-01'}
    ]
    mock_conn.cursor.return_value = mock_cur
    mock_get_db.return_value = mock_conn

    response = client.get('/api/data')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)


@patch('app.get_db')
def test_add_data_success(mock_get_db, client):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = {'id': 1, 'title': 'New task', 'created_at': '2024-01-01'}
    mock_conn.cursor.return_value = mock_cur
    mock_get_db.return_value = mock_conn

    response = client.post(
        '/api/data',
        data=json.dumps({'title': 'New task'}),
        content_type='application/json'
    )
    assert response.status_code == 201


def test_add_data_missing_title(client):
    response = client.post(
        '/api/data',
        data=json.dumps({}),
        content_type='application/json'
    )
    assert response.status_code == 400


@patch('app.get_db')
def test_delete_data_success(mock_get_db, client):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = {'id': 1, 'title': 'Task', 'created_at': '2024-01-01'}
    mock_conn.cursor.return_value = mock_cur
    mock_get_db.return_value = mock_conn

    response = client.delete('/api/data/1')
    assert response.status_code == 200


@patch('app.get_db')
def test_delete_data_not_found(mock_get_db, client):
    mock_conn = MagicMock()
    mock_cur = MagicMock()
    mock_cur.fetchone.return_value = None
    mock_conn.cursor.return_value = mock_cur
    mock_get_db.return_value = mock_conn

    response = client.delete('/api/data/999')
    assert response.status_code == 404
