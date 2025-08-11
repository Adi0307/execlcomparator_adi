import pytest
from app import app

def test_index_get():
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200
    assert b'Excel Comparator' in response.data

def test_index_post_no_files():
    tester = app.test_client()
    response = tester.post('/', data={})
    assert response.status_code == 302  # Redirect due to missing files

def test_compare_no_keys():
    tester = app.test_client()
    response = tester.post('/compare', data={'file1': 'a.xlsx', 'file2': 'b.xlsx'})
    assert response.status_code == 302  # Redirect due to missing keys
