# Synthetic vendor trial

StreamKit 3.2 is a streaming decoder for the current instrument format. The MIT distribution includes one native compression dependency. Both apps can call the iterator through a small adapter. It emits raw readings and does no calibration.

A 10 MB sample including both incident files and repeated readings was replayed on both supported platforms. The console matched the reference row sequence exactly. The kiosk build silently collapsed adjacent identical readings before the iterator emitted them. This release offers no switch to disable that behavior.

Console elapsed time was 60 ms versus 90 ms locally. No peak memory figures, full-size runs, kiosk timings or security review are available.
