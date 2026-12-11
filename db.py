import plyvel_next as plyvel

db = plyvel.DB('mydb', create_if_missing=True)

def save_translation(text):
    try:
        count_bytes = db.get(b'__count__')
        count = int(count_bytes.decode('utf-8')) if count_bytes else 0
    except Exception:
        count = 0

    count += 1

    db.put(b'__count__', str(count).encode('utf-8'))

    key = f"{count:010d}".encode('utf-8')
    db.put(key, text.encode('utf-8'))

def get_history(n=5):
    results = []

    with db.iterator(reverse=True) as it:
        for key, value in it:
            if key == b'__count__':
                continue

            results.append(value.decode('utf-8'))
            if len(results) == n:
                break

    return results[::-1]