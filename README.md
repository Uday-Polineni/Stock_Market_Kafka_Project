📈 Stock Market Real-Time Data Project with Kafka & AWS

📌 Project Description
This project demonstrates how to build a real-time stock market data pipeline using Apache Kafka and AWS services.
The workflow starts with a Python-based stock market simulation producing live data into Kafka (running on an EC2 instance). Kafka consumers then process and push the data into Amazon S3, where it is cataloged with AWS Glue and queried using Amazon Athena.

🏗️ Architecture
Dataset (CSV)
     |
     v
Stock App Simulation (Python Producer)
     |
     v
Kafka (on EC2)
     |
     v
Consumer (Python)
     |
     v
Amazon S3 (Data Lake)
     |
     v
AWS Glue Crawler --> AWS Glue Data Catalog
     |
     v
Amazon Athena (Serverless SQL queries)

⚙️ Process Flow
Data Simulation:
A Python script simulates stock market data from a dataset.

Kafka on EC2:
Producer sends data to Kafka which is on AWS EC2 Instance.
Producer publishes messages to Kafka topics.

Data Storage in S3:
Kafka consumers subscribe to topics and write the data into Amazon S3.

Data Cataloging with AWS Glue:
An AWS Glue crawler scans the S3 bucket.
Data schema is registered in the AWS Glue Data Catalog.

Querying with Athena:
Analysts query the stock data using Amazon Athena (serverless SQL).

🛠️ Tech Stack
Apache Kafka (deployed on EC2)
Python (Producer & Consumer)
Amazon S3 (Data Lake)
AWS Glue (ETL & Cataloging)
Amazon Athena (Serverless SQL queries)

🙏 Credits
Original idea and tutorial: <a href = https://github.com/darshilparmar>Darshil Parmar </a>
