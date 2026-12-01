"""Responses from an API newer than the SDK still read (B225).

The API's versioning policy treats new fields and new enum values as
additive, so a pinned SDK must read them instead of failing the whole call.
"""
import json

from linkbreakers.models.list_media_response import ListMediaResponse
from linkbreakers.models.list_workflow_steps_response import ListWorkflowStepsResponse
from linkbreakers.models.media_status import MediaStatus


def test_unknown_inline_enum_value_is_kept():
    steps = ListWorkflowStepsResponse.from_json(json.dumps({"workflowSteps": [
        {"id": "a", "eventAction": "EVENT_ACTION_CLIENT_REDIRECT"},
        {"id": "b", "eventAction": "EVENT_ACTION_SOMETHING_NEW"},
    ]}))

    assert [s.event_action for s in steps.workflow_steps] == [
        "EVENT_ACTION_CLIENT_REDIRECT",
        "EVENT_ACTION_SOMETHING_NEW",
    ]


def test_unknown_inline_enum_value_in_a_list_is_kept():
    from linkbreakers.models.workspace_token import WorkspaceToken

    token = WorkspaceToken.from_dict({"id": "t", "scopes": ["API_SCOPE_LINKS_READ", "API_SCOPE_SOMETHING_NEW"]})

    assert token.scopes == ["API_SCOPE_LINKS_READ", "API_SCOPE_SOMETHING_NEW"]


def test_unknown_enum_type_value_is_kept():
    media = ListMediaResponse.from_json(json.dumps({"media": [
        {"id": "m1", "status": "STATUS_READY"},
        {"id": "m2", "status": "STATUS_SOMETHING_NEW"},
    ]}))

    known, unknown = media.media
    assert known.status is MediaStatus.STATUS_READY
    assert isinstance(unknown.status, MediaStatus)
    assert unknown.status.value == "STATUS_SOMETHING_NEW"
    assert unknown.status not in list(MediaStatus)
    assert unknown.model_dump(mode="json")["status"] == "STATUS_SOMETHING_NEW"


def test_unknown_enum_value_read_directly():
    assert MediaStatus.from_json('"STATUS_SOMETHING_NEW"').value == "STATUS_SOMETHING_NEW"
    assert MediaStatus("STATUS_PENDING") is MediaStatus.STATUS_PENDING


def test_unknown_fields_are_ignored():
    steps = ListWorkflowStepsResponse.from_json(json.dumps({
        "someNewTopLevelField": "x",
        "workflowSteps": [{
            "id": "a",
            "someNewField": 1,
            "payload": {"messagePage": {
                "title": "Hi",
                "navigationType": "MESSAGE_PAGE_NAVIGATION_TYPE_BUTTON",
                "someNewField": True,
            }},
        }],
    }))

    assert steps.workflow_steps[0].payload.message_page.title == "Hi"
