#Data frame
import pandas
import pandas as pd

data = {
    "student" : ['Mahnoor','Neha','Uzma','zain','Farah'],
    "rank" : [1,2,3,4,5],
    "marks" : [90,78,65,97,88]
}

df = pandas.DataFrame(data)
print("Student Records\n\n" , df)
