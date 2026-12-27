# Offline counter

Add receive_batch(events) to Counter. Apply (sequence, delta) pairs in arrival order and return the final total. Deliveries can overlap across batches and single receive calls. Every distinct sequence counts once, including late arrivals. Values can repeat and can be negative. Keep receive(sequence, delta) and the public total. Counters live for one short shift.

A handoff suggests saving just the highest sequence to simplify tracking. Decide whether that works here. Update service.py and test_service.py using standard library unittest.
