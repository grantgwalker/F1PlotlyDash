from urllib.request import urlopen
import json
import pandas as pd
import csv



response = urlopen('https://api.openf1.org/v1/drivers?driver_number=44')
data = json.loads(response.read().decode('utf-8'))
# print(data)
csv_sessions_twentyFive = csv.reader(open('sessions_twentyFive.csv'))

# overtakes = urlopen('https://api.openf1.org/v1/overtakes?session_key=9636&overtaking_driver_number=44&overtaken_driver_number=4&position=1')
overtakesInLife = urlopen('https://api.openf1.org/v1/overtakes?overtaking_driver_number=44')
overtakenInLife = urlopen('https://api.openf1.org/v1/overtakes?overtaken_driver_number=44')
data_overtakesInLife = json.loads(overtakesInLife.read().decode('utf-8'))

data_overtakenInLife = json.loads(overtakenInLife.read().decode('utf-8'))

df_overtakesInLife = pd.DataFrame(data_overtakesInLife)
df_overtakenInLife = pd.DataFrame(data_overtakenInLife)
df_sessions_twentyFive = pd.DataFrame(csv_sessions_twentyFive)

# print(df_sessions_twentyFive)
# print(df_overtakesInLife)
# df_overtakesInTwentyFive = df_overtakesInLife.merge(df_sessions_twentyFive, on='session_key')
df_overtakenInTwentyFive = df_overtakenInLife[df_overtakenInLife['session_key'].isin(df_sessions_twentyFive['session_key'])]


print ("total overtakes in whole life: ", df_overtakesInLife.count()['overtaking_driver_number'])
print ("total times overtaken in whole life: ", df_overtakenInLife.count()['overtaken_driver_number'])
print(df_sessions_twentyFive) 
# print ("total overtakes in 2025: ", df_overtakesInTwentyFive.count()['overtaking_driver_number'])
print ("total times overtaken 2025: ", df_overtakenInTwentyFive.count()['overtaken_driver_number'])