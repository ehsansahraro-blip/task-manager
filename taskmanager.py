import csv

class Task :
    def __init__(self , title , description , priority):
        self.title = title
        self.description = description
        self.priority = priority
        
        
    def to_dict(self):
        return {
            "title" : self.title ,
            "description" : self.description ,
            "priority" : self.priority
            
            }
    


class TaskManager:
    def __init__(self, filename = "tasks.csv"):
        self.filename = filename
        self.tasks = []
        
    def add_task(self,task):
        self.tasks.append(task)
        
        
    def save_to_file(self):
        with open(self.filename , "w" ,newline = "", encoding = "utf-8" ) as file :
            writer = csv.DictWriter(file, fieldnames = ["title" , "description" , "priority"])
            writer.writeheader()
            for task in self.tasks:
                writer.writerow(task.to_dict())
                
                
    def load_from_file(self) :
        self.tasks = []
        try:
            
            with open(self.filename , "r" , encoding= "utf-8") as file:
                reader = csv.DictReader(file)
                for line in reader:
                    task = Task(line["title"], line["description"], line["priority"])
                    self.tasks.append(task)
        except FileNotFoundError :
             pass
         
    def list_tasks(self):
         for task in self.tasks:
              print(task.title, "-", task.priority)
