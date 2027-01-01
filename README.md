# Kafka Saga demo

Run: `docker compose up -d --build`

Order (change yes/no):

    curl -X POST localhost:5000/checkout -H "Content-Type: application/json" -d '{"inventory":"yes","payment":"no"}'

Status: `curl localhost:5000/orders/<order_id>`

Logs: `docker compose logs -f checkout inventory payment`

Stop: `docker compose down`
