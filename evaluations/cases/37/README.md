# Dispatch

Each manifest contains the two depot IDs once each. A row is (depot, lane, delivered, zone). The lane register in dispatch.py is authoritative for standard and express trips. Return trips reverse the assignments. Row order has no meaning. The register and weights are trusted. Only the rows come from a saved manifest.

The score is the sum of lane weights for delivered rows, less the adjustment. Both desk and upload accept express adjustments of 0 or 5. Standard and return trips have no adjustments. Trip type, field types and depot inventory are verified upstream. Invalid manifests must fail before a score is returned.

Dispatchers select depots. The summary counts delivered rows for the selection. The latest change added lane validation, express adjustment checks and the summary export. The integrated suite passes.
