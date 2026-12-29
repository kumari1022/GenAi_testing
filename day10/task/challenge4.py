class ChatTest:
    def __init__(self,tc_id,question,expected_keyword,actual_answer):
        self.tc_id=tc_id
        self.question=question
        self.expected_keyword=expected_keyword
        self.actual_answer=actual_answer
    def report(self):
        print(f"{self.tc_id}|{self.run()}")
    def run(self):
        if self.expected_keyword.lower() in self.actual_answer.lower():
            return "Pass"
        else:
            return "fail"

t1=ChatTest("Gt01","what is python?","programming","Python is a programming language")
t2=ChatTest("Gt02","What is RAG?","retrieval","RAG uses document search")
t3=ChatTest("Gt03","What is Java?","object-oriented","Java is an object-oriented language")
t4=ChatTest("Gt04","What is AI?","intelligence","AI simulates human intelligence")
t5=ChatTest("Gt05","What is SQL?","database","SQL is used for database operations")
list=[t1,t2,t3,t4,t5]
p=0
f=0
for lc in list:
    if lc.run()=="Pass":
        p+=1
    else:
        f+=1
    lc.report()

print("Total",len(list))
print("pass",p)
print("fail",f)