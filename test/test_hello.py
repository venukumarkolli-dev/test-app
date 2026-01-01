from app.hello import hello

def test_hello_default():
    assert hello() == "Hello, World!"

def test_hello_custom_name():
    assert hello("Jenkins") == "Hello, Jenkins!"

