import os

import pika


def get_connection_parameters() -> pika.ConnectionParameters:
    host = os.getenv('RABBITMQ_HOST', 'localhost')
    port = int(os.getenv('RABBITMQ_PORT', '5672'))
    username = os.getenv('RABBITMQ_USER', 'guest')
    password = os.getenv('RABBITMQ_PASSWORD', 'guest')
    vhost = os.getenv('RABBITMQ_VHOST', '/')

    credentials = pika.PlainCredentials(username, password)
    return pika.ConnectionParameters(
        host=host,
        port=port,
        virtual_host=vhost,
        credentials=credentials,
        heartbeat=30,
        blocked_connection_timeout=30,
    )


def create_connection() -> pika.BlockingConnection:
    return pika.BlockingConnection(get_connection_parameters())

