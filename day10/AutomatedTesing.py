def test_division():
    try:
        result=10/0
    except ZeroDivisionError:
        print("test passes:Division by zero")
    else:
        print("test failed:exception niot generated")
    finally:
        print("test excecution completed")
test_division()