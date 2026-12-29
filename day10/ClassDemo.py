class Testcase:
    def __init__(self,tc_id,question,expectedResult,actual):
        self.tc_id=tc_id
        self.question=question
        self.expectedResult=expectedResult
        self.actual=actual
    def report(self):
        print("Test case:",self.tc_id)
        print("question",self.question)
        print("expected",self.expectedResult)
        print("Actual",self.actual)
        print("status",self.evaluate())
    def evaluate(self):
        if self.expectedResult==self.actual.lower():
            return "Pass"
        else:
            return "fail"

t1=Testcase("Tc001","what is java","it is a programming language","it is a programming language")
t2=Testcase("Tc002","what is python","it is a programming language","it is a higherlevel programming language")
t1.report()
t2.report()