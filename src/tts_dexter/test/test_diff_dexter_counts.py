#Standard Library Imports
from pathlib import Path

#This Library Imports
from tts_data_utils.multimission.evr import EvrContainer

TEST_FILE_DIR = Path(__file__).parent.joinpath('test_files/diff')


def test_same_not_same_with_dexter():
    left = EvrContainer(csv_path=TEST_FILE_DIR.joinpath('diff_type/left.csv'), cast_fields=True)
    right = left._copy()
    left.records[0]['sclk'] = 156
    right.records[1]['sclk'] = 156
    left.records[2]['sclk'] = 156
    right.records[2]['sclk'] = 157
    actual_diff = left.diff(right)
    assert len(actual_diff.is_same()) == 5115
    assert len(actual_diff.not_same()) == 19
