import hashlib
import json
import re
import sys
from collections import Counter
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fixtures/rulebook.json").read_bytes()
PATH = "mahdiaqal/dice-sum-distribution/" + "a" * 40 + "/fixtures/rulebook.json"
DIGEST = hashlib.sha256(SOURCE).hexdigest()
FACES = {"AMBER": [0, 0, 2, 2, 2, 2], "IVORY": [1, 1, 1, 3, 3, 3]}


@pytest.fixture
def distribution(direct_deploy):
    instance = direct_deploy(str(ROOT / "contracts/DiceSumDistribution.py"), PATH, DIGEST)
    return instance, sys.modules[type(instance._instance).__module__]


def mock(vm, faces=FACES, *, tampered=False):
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + PATH) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {},
                                     "body": SOURCE + (b" " if tampered else b"")},
    })
    vm.mock_llm(".*DICE SUM RULEBOOK.*", json.dumps({"dice": faces}))


def test_exact_conditioning_and_source(distribution, direct_vm):
    contract, _ = distribution
    assert contract.conditional(5, 5, 3, 5) == {"status": "PENDING"}
    mock(direct_vm)
    assert contract.compile() == DIGEST
    assert direct_vm.run_validator()
    assert contract.get_rulebook()["source"].encode() == SOURCE
    assert contract.conditional(5, 5, 3, 5) == {"status": "READY", "matching_outcomes": 12,
                                               "condition_outcomes": 30, "probability": [2, 5]}
    assert contract.conditional(1, 1, 3, 2**32 - 1)["probability"] == [0, 1]
    assert contract.conditional(0, 10, 2, 2) == {"status": "IMPOSSIBLE_CONDITION", "condition_outcomes": 0}
    direct_vm.clear_mocks()
    assert contract.compile() == DIGEST


def test_validator_agrees_on_multisets_but_rejects_changed_frequencies_and_source(distribution, direct_vm):
    contract, _ = distribution
    mock(direct_vm)
    contract.compile()
    mock(direct_vm, {name: list(reversed(faces)) for name, faces in FACES.items()})
    assert direct_vm.run_validator()
    mock(direct_vm, {**FACES, "AMBER": [0, 0, 0, 2, 2, 2]})
    assert not direct_vm.run_validator()
    mock(direct_vm, tampered=True)
    assert not direct_vm.run_validator()


def test_unresolved_has_no_probability(distribution, direct_vm):
    contract, _ = distribution
    mock(direct_vm, None)
    contract.compile()
    assert direct_vm.run_validator()
    assert contract.conditional(0, 60, 0, 60) == {"status": "UNRESOLVED"}


def test_convolution_equals_independent_roll_enumeration(distribution):
    _, module = distribution
    samples = [[0] * 6, [0, 0, 2, 3, 7, 12], [1, 1, 1, 4, 4, 4], [12] * 6]
    for dice in product(samples, repeat=3):
        expected = Counter(map(sum, product(*dice)))
        assert module.convolve(dice) == [expected[total] for total in range(37)]
