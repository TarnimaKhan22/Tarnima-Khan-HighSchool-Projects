class exam:
    def __init__(self, subject, max_marks, passmarks) :
        self.subject=subject
        self.max_marks=max_marks
        self.passmarks passmarks
    def setpassmanks(self,highest,perc):
        seLf.max_marks=highest
        self.passmarks=(self.max_marks*perc)/100
examdeets=exam( subject: "physics", max marks: 90, passmarks: 45)
examdeets.setpassmarks (highest: 80, perc: 50)
print(examdeets. max_marks, examdeets.passmarks)