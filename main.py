from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
async def hello_world():
    return 'Hello, World!'

### New Function
@app.get('/students')
async def get_students(pref=None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref: # select only the students with a given meal preference
              filtered_students.append(student) # add match student to the result
        return filtered_students
    return data
### End of new function

@app.get('/students/{id}')
async def get_student(id):
  for student in data: 
    if student['id'] == id: # Only return the student if the ID matches
      return student

@app.get('/stats')
def stats():
    counts = {}

    for student in data:
        pref = student['pref']
        programme = student['programme']

        # count meal preference
        if pref in counts:
            counts[pref] += 1
        else:
            counts[pref] = 1

        # count programme
        if programme in counts:
            counts[programme] += 1
        else:
            counts[programme] = 1

    return counts

@app.get('/add/{a}/{b}')
def add(a,b):
   sum = float(a) + float(b)
   return sum

@app.get('/subtract/{a}/{b}')
def subtract(a,b):
   difference = float(a) - float(b)
   return difference

@app.get('/multiply/{a}/{b}')
def multiply(a,b):
   product = float(a) * float(b)
   return product

@app.get('/divide/{a}/{b}')
def divide(a,b):
   quotient = float(a) / float(b)
   return quotient
