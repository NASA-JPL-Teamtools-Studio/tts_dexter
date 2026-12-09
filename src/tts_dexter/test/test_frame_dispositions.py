#Standard Library Imports
from datetime import datetime, timedelta

#Installed Library Imports
import pytest

#This Library Imports
from tts_data_utils.core.data_frame import TtsDataFrame
from tts_dexter.core.data import DISPO_CHOICE
from tts_dexter.core.dispo import DISPO_FORMAT


class MockFrame(TtsDataFrame):
    DEFAULT_TIME_LABEL = "time"
    LABEL_COL = "label"
    VALUE_COL = "value"
    LABEL_COLUMN = "label"

    SCHEMA = [
        ("time", datetime),
        ("label", str),
        ("value", (int, float, type(None))),
        ("meta", dict),
    ]

    TIME_FORMATS = {"time": "%Y-%m-%d %H:%M:%S"}


@pytest.fixture
def simple_frame():
    times = [datetime(2020, 1, 1) + timedelta(seconds=i) for i in range(5)]
    data = [
        {"time": times[0], "label": "a", "value": 1.0, "meta": {"k": 1}},
        {"time": times[1], "label": "a", "value": 3.0, "meta": {"k": 2}},
        {"time": times[2], "label": "a", "value": 5.0, "meta": {"k": 3}},
        {"time": times[3], "label": "b", "value": 10.0, "meta": {"k": 4}},
        {"time": times[4], "label": "b", "value": 20.0, "meta": {"k": 5}},
    ]
    return MockFrame(data, coerce=False, validate=False)


@pytest.mark.unreviewed_ai_generated_test
class TestDexterRowBehavior:
    def test_row_dispositions_and_stamp(self, simple_frame):
        df = simple_frame.copy()
        # Take a row via loc (ensures _frame is attached)
        row = df.loc[df.index[0]]
        # Create dispositions and stamp
        dispo = row.dexter.new_dispo()
        dispo.expected("OK")
        row.dexter.choose_and_stamp(DISPO_CHOICE.ALL, DISPO_FORMAT.HTML)

        # Disposition column should now exist and have a non-empty value
        assert "disposition" in df.columns
        assert df.loc[df.index[0], "disposition"]

        # Frame-level store should know about this row
        dispos = df.get_row_dispositions(df.index[0])
        assert len(dispos) == 1

    def test_row_dispositions_pruned_on_filter(self, simple_frame):
        df = simple_frame.copy()
        # Add a disposition on first row
        idx0 = df.index[0]
        row0 = df.loc[idx0]
        row0.dexter.new_dispo().expected("OK")
        row0.dexter.choose_and_stamp(DISPO_CHOICE.ALL, DISPO_FORMAT.HTML)

        # Filter to drop the first row
        df2 = df[df["label"] == "b"].copy()

        # First index should no longer be present
        assert idx0 not in df2.index
        # And its dispositions should be pruned
        all_dispos = df2.get_row_dispositions()
        assert idx0 not in all_dispos