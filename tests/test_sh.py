"""sh() не держит замок запуска вечно: зависшая команда прерывается и даёт Failed.

    python3 tests/test_sh.py
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import core  # noqa: E402
from core import Failed, sh  # noqa: E402

assert sh('echo', 'hi').strip() == 'hi'

started = time.time()
try:
    sh('sleep', '30', timeout=1)
except Failed as e:
    assert 'прервана' in str(e) and 'sleep 30' in str(e), str(e)
else:
    raise AssertionError('зависшая команда не прервана')
assert time.time() - started < 10

core.SH_TIMEOUT = 1
try:
    sh('sleep', '30', check=False)
except Failed:
    pass
else:
    raise AssertionError('предел по умолчанию не действует')

print('ok')
