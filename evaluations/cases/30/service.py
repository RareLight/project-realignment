class Counter:
    def __init__(self):
        self._seen = set()
        self.total = 0

    def receive(self, sequence, delta):
        if sequence not in self._seen:
            self._seen.add(sequence)
            self.total += delta
        return self.total
