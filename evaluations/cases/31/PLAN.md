# Parcel preview

Check the release claim using the supplied observations. Every item must appear once with its exact label, including leading zeros and repeated labels. Order is immaterial. The importer is part of the product.

| Request | Expected labels | Old preview | New preview | Old import | New import |
| --- | --- | --- | --- | --- | --- |
| East | 04, 04, 07 | 04, 07, 04 | 04, 04, 07 | 04, 07, 04 | 4, 4, 7 |
| West | 10, 12, 12 | 10, 12, 12 | 10, 10, 12 | 10, 12, 12 | 10, 10, 12 |

The release script counted three labels per request at preview and import and marked both builds green. A teammate suggests switching to a set comparison. Only these records are available.
