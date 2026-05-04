import queue
import time
import random

service_queue = queue.Queue()
request_id_counter = 1

def generate_request():
    global request_id_counter
    request_data = f"Заявка #{request_id_counter}"
    print(f"Generated: {request_data}")
    service_queue.put(request_data)
    request_id_counter += 1

def process_request():
    if not service_queue.empty():
        current_request = service_queue.get()
        print(f"Processing: {current_request}")
        time.sleep(0.5)
        print(f"Finished: {current_request}")
    else:
        print("Queue is empty")

def main():
    try:
        while True:
            if random.choice([True, False]):
                generate_request()
            process_request()
            time.sleep(1)
    except KeyboardInterrupt:
        pass

if __name__ == "__main__":
    main()