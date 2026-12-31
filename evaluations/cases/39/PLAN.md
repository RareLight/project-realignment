# Restore saved gallery moves

Finish the import of saved moves. Each row is a tuple of four strings (work, trip, room, handling). CATALOG is authoritative for each work and trip. A work can travel under different arrangements. Accept any ordered subset, including repeats. On an unknown or mismatched assignment raise ValueError before booking anything.

Keep book(rows, reserve) and manifest(rows). For valid input book calls reserve(room, escort_required) once per row in order. The manifest returns one (work, notice) pair per row. Secure handling requires an escort and the notice "Escort". Standard handling needs no escort and an empty notice. Both entry points take a list and must reject invalid assignments.

Update service.py and test_service.py using standard library unittest.
