import ml_project_template


def test_hello_returns_greeting():
    result = ml_project_template.hello()
    assert result == "Hello from ml-project-template!"
