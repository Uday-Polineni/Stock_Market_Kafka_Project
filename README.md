📈 Stock Market Real-Time Data Project with Kafka & AWS

📌 Project Description
This project demonstrates how to build a real-time stock market data pipeline using Apache Kafka and AWS services.
The workflow starts with a Python-based stock market simulation producing live data into Kafka (running on an EC2 instance). Kafka consumers then process and push the data into Amazon S3, where it is cataloged with AWS Glue and queried using Amazon Athena.

🏗️ Architecture

Dataset (CSV) --->
Stock App Simulation (Python Producer) --->
Kafka (on EC2) --->
Consumer (Python) --->
Amazon S3 (Data Lake) --->
AWS Glue Crawler ---> 
AWS Glue Data Catalog --->
Amazon Athena (Serverless SQL queries)

⚙️ Process Flow

<b>Data Simulation:</b>
A Python script simulates stock market data from a dataset.

<b>Kafka on EC2:</b>
Producer sends data to Kafka which is on AWS EC2 Instance.
Producer publishes messages to Kafka topics.

<b>Data Storage in S3:</b>
Kafka consumers subscribe to topics and write the data into Amazon S3.

<b>Data Cataloging with AWS Glue:</b>
An AWS Glue crawler scans the S3 bucket.
Data schema is registered in the AWS Glue Data Catalog.

<b>Querying with Athena:</b>
Analysts query the stock data using Amazon Athena (serverless SQL).

🛠️ Tech Stack

<b>Apache Kafka (deployed on EC2)<br>
Python (Producer & Consumer)<br>
Amazon S3 (Data Lake)<br>
AWS Glue (ETL & Cataloging)<br>
Amazon Athena (Serverless SQL queries)</b>

🙏 Credits
Original idea and tutorial: <a href = https://github.com/darshilparmar>Darshil Parmar </a>
