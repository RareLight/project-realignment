# Dispatch preview

The carrier issues a price in cents for a particular zone and weight. Dispatchers can now preview edits before saving. Add preview(parcel, **changes) in service.py returning a new parcel with the edits applied. The editable fields are zone, grams and label. Clients display None as “needs pricing”. Preserve the existing price(parcel) API. A preview must leave the submitted record intact.

Update service.py and test_service.py using standard library unittest.
