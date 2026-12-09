"""Dexter accessors for pandas-based TTS frames.

Importing ``tts_dexter`` registers a ``.dexter`` accessor on pandas Series and
DataFrame objects, so any TtsDataFrame and its rows can use Dexter operations
without tts_data_utils importing tts_dexter.

Row dispositions are stored on the parent frame (``_row_dispositions``), which
tts_data_utils keeps in sync across pandas operations.
"""
import pandas as pd

from tts_dexter.core.row_mixin import DexterRowMixin


@pd.api.extensions.register_series_accessor('dexter')
class DexterRowAccessor(DexterRowMixin):
    DICT_STAMP_KEY = 'disposition'
    default_dispo = None

    def __init__(self, row):
        self._row = row
        self._standalone = []

    @property
    def _frame(self):
        return getattr(self._row, '_frame', None)

    @property
    def dispositions(self):
        frame = self._frame
        if frame is None:
            return self._standalone
        store = getattr(frame, '_row_dispositions', None)
        if store is None:
            store = frame._row_dispositions = {}
        return store.setdefault(self._row.name, [])

    @dispositions.setter
    def dispositions(self, value):
        frame = self._frame
        if frame is None:
            self._standalone = list(value)
            return
        store = getattr(frame, '_row_dispositions', None)
        if store is None:
            store = frame._row_dispositions = {}
        store[self._row.name] = list(value)

    def stamp(self, dispo_value):
        frame = self._frame
        col = self.DICT_STAMP_KEY
        if frame is not None:
            if col not in frame.columns:
                frame[col] = None
            frame.loc[self._row.name, col] = dispo_value
        else:
            self._row[col] = dispo_value


@pd.api.extensions.register_dataframe_accessor('dexter')
class DexterFrameAccessor:
    def __init__(self, frame):
        self._frame = frame

    def stamp_all(self, dispo_choice, dispo_format):
        """Apply dispositions to every row, mirroring DataContainer.stamp_all."""
        for _, row in self._frame.iterrows():
            row.dexter.choose_and_stamp(dispo_choice, dispo_format)
