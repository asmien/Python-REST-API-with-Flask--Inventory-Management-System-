inventory = []
current_id = 1

def get_next_id():
    global current_id
    next_id = current_id
    current_id += 1
    return next_id