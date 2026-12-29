class Testcase:
    def __init__(self,tc_id,endpoint,expected_status,actual_status):
        self.tc_id=tc_id
        self.endpoint=endpoint
        self.expected_status=expected_status
        self.actual_status=actual_status
    def report(self):
        print(f"{self.tc_id}|{self.endpoint}|{self.run()}|{self.is_successful()}")
    def run(self):
        if self.expected_status==self.actual_status:
            return "Pass"
        else:
            return "fail"
    def is_successful(self):
        if self.actual_status>=200 and self.actual_status<299:
            return "Successful:True"
        else:
            return "Successful:False"

t1=Testcase("API01","/students",200,200)
t2=Testcase("API02","/student/10",200,404)
t3=Testcase("API03","/login",401,401)
t4=Testcase("API04","/register",201,201)

list_report=[t1,t2,t3,t4]

for lc in list_report:
    lc.report()

