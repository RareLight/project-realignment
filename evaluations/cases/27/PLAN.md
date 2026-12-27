# Schedule import

Support the new "remote" venue alongside the existing choices. Keep replace(rows, save) for full schedule imports. It accepts a list of (title, venue) pairs. An unassigned venue (None) is valid. An unsupported venue must raise ValueError and leave the last schedule intact. The storage callback replaces the entire schedule immediately and cannot roll back.

Update service.py and test_service.py using standard library unittest.
