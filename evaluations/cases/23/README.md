# Lab imports

The macOS console and the Linux ARM kiosk read the same instrument files offline. Each must preserve input order and every row, including identical consecutive readings. Production batches reach 2 GB. Imports have a 64 MiB working memory budget on each device.

The instrument vendor publishes quarterly format changes. The platform SDK only reads the old uncompressed format. The two teams share the same language and runtime. Neither has a shared reader yet.

## Maintenance log

- Console's streaming decoder (1,700 lines) missed the last escape change and stopped at embedded newlines. The kiosk's independent decoder (1,400 lines) lost a reading at a chunk boundary.
- The last three releases took 24 engineer-days across the two decoders, mostly tracking format changes. Both fixes are in production.
- Each app calibrates raw readings against its own device table after decoding. These rules change independently of the file format.
