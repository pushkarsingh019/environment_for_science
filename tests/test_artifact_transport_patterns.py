import pytest

from studio.policy_evaluation.artifact_safety import _contains_transport_material


@pytest.mark.parametrize("value", [
    "service.team.internal", "a.b.c.example", "client.localdomain",
    'temporary_token = "sample"', "access-token: sample", "token  : sample",
])
def test_restricted_host_and_label_detection(value):
    assert _contains_transport_material(value)


@pytest.mark.parametrize("value", [
    "Review the token count", "ordinary text", "test the interface", "service.publication",
])
def test_ordinary_annotations_are_supported(value):
    assert not _contains_transport_material(value)
