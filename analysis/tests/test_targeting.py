"""Checks for the targeting (decile lift) output.

Standard library only, so these run without scikit-learn. They recompute the
decile arithmetic from the committed CSV and cross-check it against
analysis/model_results.json, the same drift protection the rest of the Python
layer has.
"""

import csv
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DECILES = ROOT / 'analysis' / 'targeting_deciles.csv'
MODEL_RESULTS = ROOT / 'analysis' / 'model_results.json'
FIGURES = ROOT / 'analysis' / 'figures'


@pytest.fixture(scope='module')
def rows():
    with open(DECILES, newline='') as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope='module')
def targeting():
    return json.loads(MODEL_RESULTS.read_text())['targeting']


def test_deciles_cover_the_test_split(rows, targeting):
    assert len(rows) == 10
    assert [int(r['decile']) for r in rows] == list(range(1, 11))
    assert sum(int(r['n']) for r in rows) == targeting['n']
    split = json.loads(MODEL_RESULTS.read_text())['split']
    assert targeting['n'] == split['test']
    # Equal-sized deciles apart from the remainder in the last one.
    sizes = [int(r['n']) for r in rows]
    assert max(sizes) - min(sizes) <= 1


def test_capture_accumulates_to_every_churner(rows):
    running = 0
    for r in rows:
        running += int(r['churned'])
        assert int(r['cumulative_churned']) == running
    assert rows[-1]['cumulative_capture'] == '1.0'
    captures = [float(r['cumulative_capture']) for r in rows]
    assert captures == sorted(captures), 'capture cannot fall as you contact more'
    assert captures[0] > 0


def test_rates_and_lift_match_the_counts(rows, targeting):
    # base_rate is committed rounded to 4 dp, so lift is checked to 2e-3.
    base = targeting['base_rate']
    for r in rows:
        n, churned = int(r['n']), int(r['churned'])
        assert float(r['churn_rate']) == pytest.approx(churned / n, abs=1e-4)
        assert float(r['lift']) == pytest.approx((churned / n) / base, abs=2e-3)


def test_ranking_beats_random_at_the_top(rows, targeting):
    base = targeting['base_rate']
    top = rows[0]
    assert float(top['churn_rate']) > base
    assert float(top['lift']) > 1
    # A model with no signal would capture about its share of the list.
    assert float(top['cumulative_capture']) > 0.10


def test_committed_json_matches_the_csv(rows, targeting):
    assert len(targeting['deciles']) == len(rows)
    for csv_row, json_row in zip(rows, targeting['deciles']):
        assert int(json_row['decile']) == int(csv_row['decile'])
        assert int(json_row['n']) == int(csv_row['n'])
        assert int(json_row['churned']) == int(csv_row['churned'])
        assert json_row['churn_rate'] == pytest.approx(float(csv_row['churn_rate']))
        assert json_row['cumulative_capture'] == pytest.approx(
            float(csv_row['cumulative_capture']))
    assert targeting['split'] == 'test'


def test_gains_chart_is_a_valid_png():
    blob = (FIGURES / 'cumulative_gains.png').read_bytes()
    assert blob[:8] == b'\x89PNG\r\n\x1a\n'
    assert len(blob) > 10_000
