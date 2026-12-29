import logging
import functools

class DataValidator:
    def __init__(self, schema):
        self.schema = schema

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(data):
            if not all(k in data for k in self.schema):
                logging.error(f'invalid payload structure: {data}')
                return None
            return func(data)
        return wrapper

logger = logging.getLogger('python-utils-61')
logging.basicConfig(level=logging.INFO)

@DataValidator(['id', 'payload'])
def process_event(event):
    logger.info(f'processing event {event["id"]}')
    return True

def main_loop(data_stream):
    for item in data_stream:
        if process_event(item) is None:
            logger.warning('skipping malformed input packet')
            continue

if __name__ == '__main__':
    samples = [{'id': 1, 'payload': 'test'}, {'invalid': 'data'}]
    main_loop(samples)