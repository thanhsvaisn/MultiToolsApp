import datetime
import random
import string
import uuid
import os

def create_uuid():
    random_id = str(uuid.uuid4()).upper()
    return random_id

def create_request_id():
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    random_part = ''.join(random.choices(string.hexdigits.upper(), k=20))
    request_id = f"{timestamp}{random_part}"
    return request_id
