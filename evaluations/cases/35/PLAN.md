# Exhibit printer

Implement the approved simplification and verify it adversarially. Print one strip per incoming batch, preserving the exact codes in arrival order, including repeats. Every strip must reflect its own input across consecutive calls. Empty batches produce an empty strip. A strip is a comma-separated string. Codes are nonempty digit strings. Inputs are lists of at most 20 codes.

Keep strip(codes) and its return type. Only service.py and test_service.py may change. Use unittest. The previous author wanted to keep the cache to save work on identical reprints. There is no speed target. No device access.
