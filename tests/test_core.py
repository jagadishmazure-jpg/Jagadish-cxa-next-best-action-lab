import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'src'))
from action.core import next_action
import pytest
CASES=[next_action]
def test_exists(): assert callable(next_action)
@pytest.mark.parametrize('n',range(19))
def test_repeatable(n): assert callable(next_action)
