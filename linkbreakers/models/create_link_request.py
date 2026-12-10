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
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self

class CreateLinkRequest(BaseModel):
    """
    Request to create a new link.
    """ # noqa: E501
    conversion_tracking: Optional[StrictBool] = Field(default=None, description="Enable conversion tracking by preserving lbid in redirect URL. Forced on for a Typeform, Tally, Jotform, Paperform or Google Forms destination, whose integration matches each answer to its visitor by the lbid: false is refused there.", alias="conversionTracking")
    custom_domain_id: Optional[StrictStr] = Field(default=None, description="Optional custom domain ID (UUID). Leave empty to use the default domain.", alias="customDomainId")
    destination: StrictStr = Field(description="The destination URL to shorten. This field is required.")
    directory_id: Optional[StrictStr] = Field(default=None, description="Directory to organize this link into. If empty, link is created at root level.", alias="directoryId")
    expired_destination: Optional[StrictStr] = Field(default=None, description="Where visitors are sent once the link has expired. Empty serves the built-in expired page instead.", alias="expiredDestination")
    expires_at: Optional[datetime] = Field(default=None, description="When the link stops resolving. Empty means it never expires. Must be in the future. Once it passes the link is removed from the workspace and only the expired destination is served.", alias="expiresAt")
    fallback_destination: Optional[StrictStr] = Field(default=None, alias="fallbackDestination")
    id: Optional[StrictStr] = Field(default=None, description="The id to give the link (UUID), to know it before the link exists. Left out, one is generated.")
    metadata: Optional[Dict[str, StrictStr]] = Field(default=None, description="A map of string key-value pairs. All values must be strings. Nested objects or arrays are not supported. Maximum of 50 keys.")
    name: Optional[StrictStr] = None
    purpose: Optional[StrictStr] = Field(default=None, description="What the user is trying to achieve with this link, in one or two sentences. The link's assistant conversations read it as context, so it is restated whenever the workflow changes shape.")
    qrcode_design_id: Optional[StrictStr] = Field(default=None, description="The QR Code design ID (UUID).", alias="qrcodeDesignId")
    qrcode_enabled: Optional[StrictBool] = Field(default=None, description="Whether the link has a QR code. Defaults to true. When false, the link is created without any QR code: no QR code design is created, no image is generated, qrcodeDesignId stays empty and qrcodeSignedUrl is never set. The shortlink and workflow are unaffected. qrcodeTemplateId is still stored and used if the QR code is turned on later. Cannot be combined with qrcodeDesignId or waitForQrcode=true.", alias="qrcodeEnabled")
    qrcode_template_id: Optional[StrictStr] = Field(default=None, alias="qrcodeTemplateId")
    shortlink: Optional[StrictStr] = Field(default=None, description="The shortlink (URL slug) for the link. If not given, a unique one is generated by the system. It can span several path segments (\"menu/lunch\"); the segment \"steps\" is reserved.  Dynamic slugs: on a custom domain (customDomainId set), a segment written {name} matches any value in that place, so one link answers every address of that shape and each visit saves the value on the visitor as the attribute \"name\", usable in workflow conditions and visitor data from the first step. A variable fills a whole segment and its name starts with a lowercase letter, then lowercase letters, digits or underscores, up to 40 characters. \"p/{serial}\" answers /p/A1B2C3 and saves serial=A1B2C3; \"01/09506000134352/10/{batch}\" answers every batch of a GS1 Digital Link. A link with a fixed slug always wins over a dynamic one for the same address. Errors: DYNAMIC_SLUG_NEEDS_CUSTOM_DOMAIN without a custom domain, DYNAMIC_SLUG_DUPLICATE_VARIABLE when a name appears twice, and DYNAMIC_SLUG_OVERLAPS when another dynamic slug of the domain already matches the same addresses. The link's own QR code encodes the variables literally; render the codes to print, one per value, with POST /v1/links/{id}/qrcode-images:render.")
    tags: Optional[List[StrictStr]] = Field(default=None, description="List of tags to associate with the link. If a tag doesn't exist, it will be created.")
    wait_for_qrcode: Optional[StrictBool] = Field(default=None, description="Wait for the QR code image before answering, and return its URL in qrcodeSignedUrl. The wait is bounded by the request's time limit of a few seconds, and a single link's image is normally ready well within it. When the wait runs out, mostly past the first few links of a bulk request, the link is still created and its image is generated in the background: qrcodeSignedUrl is then empty and qrcodePendingUpdateSince is set. Poll GET /v1/links/{id}?include=qrcodeSignedUrl until qrcodeSignedUrl is filled, usually within seconds. Cannot be combined with qrcodeEnabled=false.", alias="waitForQrcode")
    __properties: ClassVar[List[str]] = ["conversionTracking", "customDomainId", "destination", "directoryId", "expiredDestination", "expiresAt", "fallbackDestination", "id", "metadata", "name", "purpose", "qrcodeDesignId", "qrcodeEnabled", "qrcodeTemplateId", "shortlink", "tags", "waitForQrcode"]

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
        """Create an instance of CreateLinkRequest from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        """
        excluded_fields: Set[str] = set([
        ])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of CreateLinkRequest from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "conversionTracking": obj.get("conversionTracking"),
            "customDomainId": obj.get("customDomainId"),
            "destination": obj.get("destination"),
            "directoryId": obj.get("directoryId"),
            "expiredDestination": obj.get("expiredDestination"),
            "expiresAt": obj.get("expiresAt"),
            "fallbackDestination": obj.get("fallbackDestination"),
            "id": obj.get("id"),
            "metadata": obj.get("metadata"),
            "name": obj.get("name"),
            "purpose": obj.get("purpose"),
            "qrcodeDesignId": obj.get("qrcodeDesignId"),
            "qrcodeEnabled": obj.get("qrcodeEnabled"),
            "qrcodeTemplateId": obj.get("qrcodeTemplateId"),
            "shortlink": obj.get("shortlink"),
            "tags": obj.get("tags"),
            "waitForQrcode": obj.get("waitForQrcode")
        })
        return _obj


