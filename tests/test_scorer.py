import pytest
from prioritizer.models import Feature


def test_rice_score_basic():
    f = Feature(name="Test", reach=500, impact=2, confidence=80, effort=4)
    assert f.rice_score == 200.0


def test_rice_score_zero_effort():
    f = Feature(name="Test", reach=500, impact=2, confidence=80, effort=0)
    assert f.rice_score == 0.0


def test_ice_score_basic():
    f = Feature(name="Test", impact=3, confidence=90, ease=2)
    assert f.ice_score == 5.4


def test_ranking_order():
    from prioritizer.scorer import rank
    features = [
        Feature(name="Low", reach=100, impact=1, confidence=50, effort=2),
        Feature(name="High", reach=1000, impact=3, confidence=90, effort=2),
        Feature(name="Mid", reach=400, impact=2, confidence=70, effort=3),
    ]
    ranked = rank(features, "rice")
    assert ranked[0].name == "High"
    assert ranked[-1].name == "Low"

