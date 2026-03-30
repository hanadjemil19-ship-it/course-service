import json
import os
import logging

import pika
from pika.exceptions import AMQPConnectionError, AMQPError

from course_service.rabbitmq import create_connection

logger = logging.getLogger(__name__)


def send_course_created_event(course):
    """
    Publish a 'course.created' event to RabbitMQ.

    Payload: {"id": <int>, "title": <str>}
    """
    exchange = os.getenv('RABBITMQ_EXCHANGE', 'course.events')
    routing_key = os.getenv('RABBITMQ_ROUTING_KEY', 'course.created')

    payload = {'id': int(course.id), 'title': str(course.title)}
    body = json.dumps(payload).encode('utf-8')

    try:
        connection = create_connection()
        try:
            channel = connection.channel()
            channel.exchange_declare(exchange=exchange, exchange_type='topic', durable=True)
            channel.basic_publish(
                exchange=exchange,
                routing_key=routing_key,
                body=body,
                properties=pika.BasicProperties(
                    content_type='application/json',
                    delivery_mode=2,  # persistent
                ),
            )
        finally:
            connection.close()
    except (AMQPConnectionError, ConnectionError):
        # In dev, RabbitMQ might not be running. Do not fail the API request.
        # (In production you may want to raise or send to a DLQ/outbox.)
        logger.exception('RabbitMQ connection failed while publishing course.created')
        return False
    except AMQPError:
        # Broker is reachable but publishing failed.
        logger.exception('RabbitMQ publish failed for course.created')
        return False
    return True


# Backwards-compatible alias (if other code imports the old name)
publish_course_created = send_course_created_event

