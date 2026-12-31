# Kiln log

Today's change moved the recipe check from run into load. A recipe update changes the recipe number without changing the file format. Each entry in the persistent store is a complete firing in the current format. The storage layer supplies an integrity flag. Never use a damaged entry or run an obsolete recipe. Viewing is read-only.

The April plan promised that every completed firing would remain viewable after recipe edits. The team is revisiting support during development.
