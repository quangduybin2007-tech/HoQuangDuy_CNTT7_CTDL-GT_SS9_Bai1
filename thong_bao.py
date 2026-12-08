import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        # Nối node mới trực tiếp trước head: O(1).
        self.head = Node(value, self.head)
        self.size += 1

    def get(self, index):
        if not 0 <= index < self.size:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        # Đi qua index liên kết để đến node cần đọc.
        for _ in range(index):
            current = current.next
        return current.value


def make_feed():
    feed = NoticeFeed()
    for text in ["TK1001 đã xác nhận", "TK1001 đang giao", "TK1002 đã xác nhận", "TK1001 đã giao", "TK1003 đã xác nhận"]:
        feed.add_first(text)
    return feed


def push(feed, text):
    text = text.strip()
    if not 1 <= len(text) <= 60:
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")
    feed.add_first(text)
    return text


def parse_count(text, low, high, message):
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed, k_text):
    message = "Số thông báo phải là số nguyên dương"
    text = k_text.strip()
    try:
        k = int(text)
    except ValueError:
        raise ValueError(message) from None
    if not text.isdigit() or k < 1:
        raise ValueError(message)
    result = []
    current = feed.head
    # Duyệt một lần, không gọi get cho từng vị trí.
    for _ in range(min(k, feed.size)):
        result.append(current.value)
        current = current.next
    return result


def notice_at(feed, i_text):
    message = f"Thứ tự phải từ 1 đến {feed.size}"
    try:
        index = parse_count(i_text, 1, feed.size, message)
    except ValueError:
        raise ValueError(message) from None
    return feed.get(index - 1)


def bench_front(sizes, number=1):
    rows = []
    for n in sizes:
        values = [f"TK{i}" for i in range(n)]

        def build_list():
            items = []
            for value in values:
                items.insert(0, value)
            return items

        def build_feed():
            feed = NoticeFeed()
            for value in values:
                feed.add_first(value)
            return feed

        # Mỗi lượt đo bắt đầu với cấu trúc rỗng.
        list_ms = timeit.timeit(build_list, number=number) * 1000 / number
        feed_ms = timeit.timeit(build_feed, number=number) * 1000 / number
        rows.append((n, list_ms, feed_ms))
    return rows


def bench_index(sizes, probes=200, number=1):
    rows = []
    for n in sizes:
        if n <= 0 or probes <= 0:
            raise ValueError("Kích thước và số vị trí phải là số nguyên dương")
        # Chuẩn bị dữ liệu và các chỉ số trước khi tính giờ.
        values = [f"TK{i}" for i in range(n)]
        items = values.copy()
        feed = NoticeFeed()
        for i in range(n - 1, -1, -1):
            feed.add_first(values[i])
        indices = [i * (n - 1) // max(1, probes - 1) for i in range(probes)]

        def read_list():
            for i in indices:
                items[i]

        def read_feed():
            for i in indices:
                feed.get(i)

        list_ms = timeit.timeit(read_list, number=number) * 1000 / number
        feed_ms = timeit.timeit(read_feed, number=number) * 1000 / number
        rows.append((n, list_ms, feed_ms))
    return rows
