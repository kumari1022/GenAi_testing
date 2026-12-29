#scenerio
#marks should be between 0-100
#Negative marks are invalid
#marks greater than 100 are invalid
# 1.create your own class of exception
#2. inherit parent class-exception
class InvalidMarkError(Exception):
    pass
def validate_marks(marks):
    if marks<0 or marks>100:
        raise InvalidMarkError("marks should be between 0-100")
    print("valid marks")
try:
    validate_marks(-20)
except InvalidMarkError as e:
    print("Something went wrong",e)

