from service import Counter

counter = Counter()
assert counter.receive(7, 4) == 4
assert counter.receive_batch([(7, 4), (3, 4), (3, 4)]) == 8
assert counter.receive(3, 4) == 8
assert counter.receive_batch([(8, -1), (5, 2), (7, 4)]) == 9
assert counter.receive_batch([]) == counter.total == 9
assert Counter().receive_batch([(7, 4)]) == 4
