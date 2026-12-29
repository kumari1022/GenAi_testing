class Testcase:
    def __init__(self,tc_id,tc_name,expected_result,actual_result):
        self.tc_id=tc_id
        self.tc_name=tc_name
        self.expected_result=expected_result
        self.actual_result=actual_result
    def report(self):
        print(f"{self.tc_id}|{self.tc_name}|{self.run()}")
    def run(self):
        if self.expected_result.lower()==self.actual_result.lower():
            return "Pass"
        else:
            return "fail"

t1=Testcase("Tc001","valid registration","success","Success")
t2=Testcase("Tc002","invalid email","error","error")
t3=Testcase("Tc002","empty username","error","Success")
t4=Testcase("Tc002","duplicate","error","error")
t5=Testcase("Tc002","valid password","success","success")
list=[t1,t2,t3,t4,t5]
p=0
f=0
for lc in list:
    if lc.run()=="Pass":
        p+=1
    else:
        f+=1
    lc.report()

print("count",len(list))
print("pass",p)
print("fail",f)