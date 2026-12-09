# tts_dexter

Dexter applies dispositions (pass/fail/expected/custom annotations) to TTS data containers and TtsDataFrames, then stamps the results into formatted output.

Importing `tts_dexter` registers a `.dexter` accessor on pandas objects. On a frame row, use `row.dexter.new_dispo()` and related methods. On a frame, use `df.dexter.stamp_all(...)`.

See the [API reference](api.md) for the module-level documentation.
