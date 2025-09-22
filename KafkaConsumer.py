#pip install s3fs

from kafka import KafkaConsumer
from json import dumps,loads
import json
from s3fs import S3FileSystem

consumer = KafkaConsumer(
    'demo_test',
     bootstrap_servers=['a.b.c.d:9092'], #add your IP here
    value_deserializer=lambda x: loads(x.decode('utf-8')))

s3 = S3FileSystem()

for count, i in enumerate(consumer):
    with s3.open("s3://kafka-stock-data-analysis/stock_market_{}.json".format(count), 'w') as file:
        json.dump(i.value, file)  