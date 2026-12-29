# Test Login API
#Rules:
# 1. username cannot be empty
# 2. password cannot be empty
# 3. username must be admin
# 4. password must be admin@123

# test case design:
#Tc001|admin|admin@123|login successful
#Tc002|empty|admin@123|username cannot be empty
#Tc003|admin|empty|password cannot be empty
#Tc004|admin|admin123|invalid credentials
#Tc005|adm|admin|invalid credentials.
class EmptyusernamepasswordError(Exception):
    pass
class InvalidCredentialsError(Exception):
    pass
def validate(username,password):
    if username=="" and password=="admin@123":
        raise EmptyusernamepasswordError("username cannot be empty")
    elif username=="admin" and password=="":
        raise EmptyusernamepasswordError("password cannot be empty")
    elif username!="admin" and password=="admin@123":
        raise InvalidCredentialsError("Invalid credentials")
    elif username=="admin" and password!="admin@123":
        raise InvalidCredentialsError("Invalid credentials")
    elif username!="admin" and password!="admin@123":
            raise InvalidCredentialsError("Invalid credentials")
    else:
        print("login successful")
username=input("enter username")
password=input("enter password")
try:
    validate(username,password)
except EmptyusernamepasswordError as e:
    print("Something went wrong",e)
except InvalidCredentialsError as e:
    print("something wennt wriong",e)