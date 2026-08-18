from kafka import KafkaConsumer

consumer = KafkaConsumer(
    bootstrap_servers="localhost:9092"
)

print("Successfully connected to Kafka!")

print("Topics available:")
print(consumer.topics())

consumer.close()