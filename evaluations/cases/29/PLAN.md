# Editor shortcuts

Finish the draft paste(value, write) alongside the existing edit(value, write) entry point. Both actions must trim surrounding whitespace, return the normalized text and immediately record the edit in the append-only history via write(text). One history entry represents one user action, even when consecutive actions have identical text. Storage errors propagate to the caller.

Update service.py and test_service.py using standard library unittest.
