#pip install kafka-python

import pandas as pd
from kafka import KafkaProducer
from time import sleep
from json import dumps

producer = KafkaProducer(bootstrap_servers=['a.b.c.d:9092'], #change ip here
                         value_serializer=lambda x: 
                         dumps(x).encode('utf-8'))
    

producer.send('demo_test', value={'surnasdasdame':'parasdasdmar'})

df = pd.read_csv("data/Stock_market_data.csv")


while True:
    dict_stock = df.sample(1).to_dict(orient="records")[0]
    producer.send('demo_test', value=dict_stock)
    sleep(1)
    
producer.flush() #clear data from kafka server