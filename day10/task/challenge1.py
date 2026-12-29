class Bug:
    def __init__(self,Bug_id,summary,severity):
        self.Bug_id=Bug_id
        self.summary=summary
        self.severity=severity
        self.status="open"
    def display(self):
        print(f"{self.Bug_id}|{self.summary}|{self.severity}|{self.status}")
    def close(self):
        self.status="close"
bug1=Bug("001","Username field freezed","High")
bug2=Bug("002","forget password not working","Medium")
bug3=Bug("003","colour of the text is too light","low")
list_items=[bug1,bug2,bug3]

for list in list_items:
    list.display()

list_items[1].close()
print("After closing the bug2:")

list_items[1].display()

