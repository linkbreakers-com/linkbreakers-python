# coding: utf-8

"""
    Linkbreakers API

    The Linkbreakers REST API: links, QR codes, workflows, visitors and analytics, as JSON over HTTPS. Send a workspace API token as `Authorization: Bearer <token>`.  ## Entry points  `GET https://api.linkbreakers.com/` and `GET https://api.linkbreakers.com/v1` answer without credentials with the API's name, version and links. This document is served at `https://api.linkbreakers.com/openapi.json`.  ## Rate limits  Every response describes where the caller stands in the IETF `RateLimit-Policy` and `RateLimit` header fields (draft-ietf-httpapi-ratelimit-headers), and in `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset` and `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` (a Unix timestamp) for clients that read those. A request past the limit gets `429 Too Many Requests` with `Retry-After` in seconds.  - Workspace API token: 720 requests per 60 seconds, per token. - Dashboard session or OAuth token: 600 requests per 60 seconds, per token. - No credentials: 300 requests per 60 seconds, per client IP.  Each plan also includes a number of API calls per billing cycle. Past it, calls answer `429` with the code `MAX_PUBLIC_API_QUERIED_REACHED` until the cycle renews or the plan changes.  ## Pagination  Every list pages with opaque cursors (AIP-158). Pass `pageSize`, then send the `nextPageToken` of each response back as `pageToken` (or its alias `cursor`) to get the next page. An empty or absent `nextPageToken` means the list is complete. Each list operation describes this in `x-pagination`.  ## Batches and background jobs  `POST /v1/links/bulk` creates up to 250 links in one transactional request; `POST /v1/links/batch` takes the same links as a bare JSON array. `POST /v1/links/bulk/jobs` accepts the same batch and answers `202 Accepted` at once with a link job and a `Location` header; poll `GET /v1/links/jobs/{id}` until `status` is `LINK_JOB_STATUS_SUCCEEDED` (the created link ids are in `linksBulkCreate.linkIds`) or `LINK_JOB_STATUS_FAILED` (`error` says why, and nothing was created). Link jobs can be read for 24 hours after they finish.  ## Paused workspaces  A free workspace whose members have not verified any email address is paused 7 days after sign-up. Its calls then answer `403` with the code `WORKSPACE_UNVERIFIED` and change nothing; QR codes and links keep working for visitors. To lift the pause, ask the workspace owner to verify their email: `POST /v1/members/email-verification` sends the verification email again, and works while the workspace is paused. `unverifiedPauseAt` on the workspace says when the pause starts.  ## Versioning and deprecation  The version is in the path: every operation lives under `/v1`. Within a version, changes are additive only: new operations, new optional request fields, new response fields and new enum values. Clients should ignore fields and enum values they do not know. Anything that would break an existing client ships under a new path version instead.  An operation is retired in two steps. First it is deprecated: it keeps working, is flagged `deprecated: true` in this document, and every response carries a `Deprecation` header field (RFC 9745) with the time it was deprecated and a `Link` with `rel=\"deprecation\"` to the policy. Then, at least 180 days later, it may be removed; that date is announced in advance in a `Sunset` header field (RFC 8594) and as `x-sunset` on the operation. The full policy: https://linkbreakers.com/help/article/api-versioning-and-deprecation-policy  A renamed operation keeps answering its former path while clients still call it, until that path's sunset at the latest: a former path no client calls for 14 days is removed. Responses on a former path carry the same `Deprecation`, `Sunset` and `Link` header fields; this document lists only the current path, and the policy lists the former paths that still answer.  ## Idempotent retries  Every POST, PUT and PATCH accepts an optional `Idempotency-Key` header (draft-ietf-httpapi-idempotency-key-header). Send a new unique value, such as a UUID, with each logical request and reuse it only to retry that request. A retry with the same key and the same request returns the first response, marked `Idempotent-Replayed: true`, instead of running again. Keys are scoped to the token and kept for 24 hours. The same key with a different request is refused with `422`, and a retry while the first request is still running gets `409` with `Retry-After`. Server errors (5xx) and refusals such as 401, 403 and 429 are not stored, so retrying them runs the request again.  ## Identifying your client  Send a `Linkbreakers-Client` request header saying which client made the call: `<client>/<version> (<details>)`, for example `my-integration/1.2.0 (python 3.12; linux)`. The official SDKs, the CLI and the MCP bridge set it for you, as `sdk-python/2.3.1 (python 3.12.4; linux)` or `cli/1.4.0 (darwin arm64)`. It is optional and changes nothing about how a request is handled; it tells us which clients and versions are in use, so we know what can be retired and what to fix first. Keep the details short and free of personal data. Browsers may send it too: it is allowed by CORS.

    The version of the OpenAPI document: 1.207.0
    Contact: support@linkbreakers.com
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from linkbreakers.models.api_tag import ApiTag
from linkbreakers.models.custom_domain import CustomDomain
from linkbreakers.models.page_theme import PageTheme
from linkbreakers.models.qrcode_design import QrcodeDesign
from typing import Optional, Set
from typing_extensions import Self

class Link(BaseModel):
    """
    A shortlink and its QR code, with the workflow that runs when someone scans or clicks it. Holds its destination, settings and analytics metadata.
    """ # noqa: E501
    created_at: Optional[datetime] = Field(default=None, description="When the link was created.", alias="createdAt")
    custom_domain: Optional[CustomDomain] = Field(default=None, description="The custom domain that is used to access the link. Use the include parameter when available to include the custom domain in the response.", alias="customDomain")
    custom_domain_id: Optional[StrictStr] = Field(default=None, description="The ID of the custom domain (UUID). This is the custom domain that is used to access the link. If not defined, the link will be accessed using the default domain.", alias="customDomainId")
    directory_id: Optional[StrictStr] = Field(default=None, description="The ID of the directory this link belongs to (UUID). If not set, the link is at the root level (not in any directory).", alias="directoryId")
    entrypoint: Optional[StrictStr] = Field(default=None, description="The short URL that opens the link: what its QR code holds and what you share.")
    event_count: Optional[StrictInt] = Field(default=None, description="How many times the link has been opened, by a scan or a click. This number is counted in the background: a new scan can take up to about two minutes to show here.", alias="eventCount")
    expired_destination: Optional[StrictStr] = Field(default=None, description="Where visitors are sent once the link has expired. Empty serves the built-in expired page instead.", alias="expiredDestination")
    expires_at: Optional[datetime] = Field(default=None, description="When the link stops resolving. Empty means it never expires. Must be in the future. Once it passes the link is removed from the workspace and only the expired destination is served.", alias="expiresAt")
    fallback_destination: Optional[StrictStr] = Field(default=None, alias="fallbackDestination")
    id: Optional[StrictStr] = None
    metadata: Optional[Dict[str, StrictStr]] = Field(default=None, description="A map of string key-value pairs. All values must be strings. Nested objects or arrays are not supported. Maximum of 50 keys.")
    name: Optional[StrictStr] = None
    page_theme: Optional[PageTheme] = Field(default=None, description="The page theme configuration for this link. Use the include parameter with \"pageTheme\" to include page theme data in the response.", alias="pageTheme")
    page_theme_id: Optional[StrictStr] = Field(default=None, description="The ID of the page theme for this link (UUID).", alias="pageThemeId")
    page_theme_template_id: Optional[StrictStr] = Field(default=None, description="The page theme template this link's styling was applied from (UUID).  Empty when the theme was styled by hand rather than taken from a template. Set when a template is applied, and unchanged by later edits, so it records where the look came from rather than what it is now.", alias="pageThemeTemplateId")
    purpose: Optional[StrictStr] = Field(default=None, description="What the user is trying to achieve with this link, in one or two sentences.")
    qrcode_design: Optional[QrcodeDesign] = Field(default=None, description="The custom domain that is used to access the link. Use the include parameter when available to include the custom domain in the response.", alias="qrcodeDesign")
    qrcode_design_id: Optional[StrictStr] = Field(default=None, description="The ID of the link design (UUID). This is the ID of the design that is used to generate the QR Code. If not defined, the design from the QR Code template will be used.", alias="qrcodeDesignId")
    qrcode_enabled: Optional[StrictBool] = Field(default=None, description="Whether the link has a QR code. When false the link has no QR code at all: qrcodeDesignId, qrcodeDesign and qrcodeSignedUrl are empty, and the QR code design endpoints refuse the link until it is turned back on with UpdateLink.", alias="qrcodeEnabled")
    qrcode_pending_update_since: Optional[datetime] = Field(default=None, description="Since when the QR code image has been generating; empty once it is ready. Set after a design change, or after a create that did not wait for it.", alias="qrcodePendingUpdateSince")
    qrcode_signed_url: Optional[StrictStr] = Field(default=None, description="The signed URL for the QR Code image. This URL eventually expires.", alias="qrcodeSignedUrl")
    qrcode_template_id: Optional[StrictStr] = Field(default=None, description="The ID of the design template (UUID). This is the template that is used to generate the first QR Code Design assigned to the link. If not defined, a default QR Code Design will be generated.", alias="qrcodeTemplateId")
    shortlink: Optional[StrictStr] = Field(default=None, description="The short link for the link. This is the path attached to the URL, one segment or several (\"menu/lunch\"). It can be defined by the client or generated by the system but is never null. It is unique within a custom domain or Linkbreakers default domain. On a custom domain it can be dynamic, with {name} segments that match any value and save it on the visitor (\"01/09506000134352/10/{batch}\"); see CreateLinkRequest.shortlink for the rules.")
    tags: Optional[List[ApiTag]] = Field(default=None, description="The tags associated with the link.")
    updated_at: Optional[datetime] = Field(default=None, description="When the link was last updated.", alias="updatedAt")
    workspace_id: Optional[StrictStr] = Field(default=None, alias="workspaceId")
    __properties: ClassVar[List[str]] = ["createdAt", "customDomain", "customDomainId", "directoryId", "entrypoint", "eventCount", "expiredDestination", "expiresAt", "fallbackDestination", "id", "metadata", "name", "pageTheme", "pageThemeId", "pageThemeTemplateId", "purpose", "qrcodeDesign", "qrcodeDesignId", "qrcodeEnabled", "qrcodePendingUpdateSince", "qrcodeSignedUrl", "qrcodeTemplateId", "shortlink", "tags", "updatedAt", "workspaceId"]

    model_config = ConfigDict(
        populate_by_name=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        # TODO: pydantic v2: use .model_dump_json(by_alias=True, exclude_unset=True) instead
        return json.dumps(self.to_dict())

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        """Create an instance of Link from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        * OpenAPI `readOnly` fields are excluded.
        * OpenAPI `readOnly` fields are excluded.
        * OpenAPI `readOnly` fields are excluded.
        * OpenAPI `readOnly` fields are excluded.
        * OpenAPI `readOnly` fields are excluded.
        * OpenAPI `readOnly` fields are excluded.
        """
        excluded_fields: Set[str] = set([
            "created_at",
            "entrypoint",
            "event_count",
            "qrcode_pending_update_since",
            "qrcode_signed_url",
            "updated_at",
        ])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        # override the default output from pydantic by calling `to_dict()` of custom_domain
        if self.custom_domain:
            _dict['customDomain'] = self.custom_domain.to_dict()
        # override the default output from pydantic by calling `to_dict()` of page_theme
        if self.page_theme:
            _dict['pageTheme'] = self.page_theme.to_dict()
        # override the default output from pydantic by calling `to_dict()` of qrcode_design
        if self.qrcode_design:
            _dict['qrcodeDesign'] = self.qrcode_design.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in tags (list)
        _items = []
        if self.tags:
            for _item_tags in self.tags:
                if _item_tags:
                    _items.append(_item_tags.to_dict())
            _dict['tags'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of Link from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "createdAt": obj.get("createdAt"),
            "customDomain": CustomDomain.from_dict(obj["customDomain"]) if obj.get("customDomain") is not None else None,
            "customDomainId": obj.get("customDomainId"),
            "directoryId": obj.get("directoryId"),
            "entrypoint": obj.get("entrypoint"),
            "eventCount": obj.get("eventCount"),
            "expiredDestination": obj.get("expiredDestination"),
            "expiresAt": obj.get("expiresAt"),
            "fallbackDestination": obj.get("fallbackDestination"),
            "id": obj.get("id"),
            "metadata": obj.get("metadata"),
            "name": obj.get("name"),
            "pageTheme": PageTheme.from_dict(obj["pageTheme"]) if obj.get("pageTheme") is not None else None,
            "pageThemeId": obj.get("pageThemeId"),
            "pageThemeTemplateId": obj.get("pageThemeTemplateId"),
            "purpose": obj.get("purpose"),
            "qrcodeDesign": QrcodeDesign.from_dict(obj["qrcodeDesign"]) if obj.get("qrcodeDesign") is not None else None,
            "qrcodeDesignId": obj.get("qrcodeDesignId"),
            "qrcodeEnabled": obj.get("qrcodeEnabled"),
            "qrcodePendingUpdateSince": obj.get("qrcodePendingUpdateSince"),
            "qrcodeSignedUrl": obj.get("qrcodeSignedUrl"),
            "qrcodeTemplateId": obj.get("qrcodeTemplateId"),
            "shortlink": obj.get("shortlink"),
            "tags": [ApiTag.from_dict(_item) for _item in obj["tags"]] if obj.get("tags") is not None else None,
            "updatedAt": obj.get("updatedAt"),
            "workspaceId": obj.get("workspaceId")
        })
        return _obj


