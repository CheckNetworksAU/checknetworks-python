from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_error_code import check_error_error_code
from ..models.error_error_code import ErrorErrorCode
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.error_error_allowance import ErrorErrorAllowance
  from ..models.error_error_charge import ErrorErrorCharge
  from ..models.error_error_fields_item import ErrorErrorFieldsItem
  from ..models.error_error_res_lines_item import ErrorErrorResLinesItem





T = TypeVar("T", bound="ErrorError")



@_attrs_define
class ErrorError:
    """ 
        Attributes:
            status (int): HTTP status code for the error. Example: 404.
            code (ErrorErrorCode): A stable code to branch on. `reason` is free text and may change. Each code has an entry
                at `docUrl` saying what to do. A refusal says why. `key_revoked`, `key_expired`, `secret_rotated`,
                `scopes_changed` and `missing_scope` need a new key, token or scope. `ip_not_allowed` needs the caller's address
                on the key's allowlist. `account_suspended` and `account_inactive` need a person on your side.
                `end_user_keys_off` is a key limited to one end user while their provider has API keys switched off for them.
                `owner_protected` is a change to an Owner, which a key, acting as an Admin, may never make. That covers an
                Owner's name, email, role, two-factor or removal. `app_disabled` and `app_access_revoked` mean the app must be
                connected again. Both come from an OAuth app's token. `idempotency_in_progress` comes with `Retry-After` and
                means retry later. `idempotency_key_reused` means send the new request under a new key. The `carrier_` codes and
                the five before them are the canonical carrier errors. They are the same whichever carrier refused.
                `address_not_serviceable`, `duplicate_order`, `insufficient_capacity`, `auth_validation_failed`,
                `customer_authority_required` and `charge_acknowledgement_required` mean a carrier refused the request on its
                merits. `carrier_bad_request` means a carrier refused it for any other reason, and its own code is in
                `carrierCode`. `carrier_unauthenticated`, `carrier_rate_limited` and `carrier_unavailable` mean our link to the
                carrier failed, so retry later. `carrier_unknown` is a carrier failure we could not classify.
                `caller_id_authorisation_required` means a trunk's caller ID is one your account neither holds nor has had
                approved. Ask for it with `POST /caller-id-authorisations`. `hold_expired` means a number order named a hold
                that has run out. Hold the number again. `no_end_user_portal_access` means you asked for a sign-in link for an
                end user who cannot use the end-user portal. `sender_not_approved` means a `POST /sms` or `POST /sms/bulk` used
                a sender your account has no approval for. Request one with `POST /sms/senders`. `emergency_call` means we
                refused a hang-up because the call is to 000, 112 or 106. `sq_batch_allowance_exceeded` means a qualification
                batch is over your account's allowance. `remainingRows` says how many rows you may still send today.
                `no_live_session` means you asked for a session reset with nothing connected to drop. `session_not_resettable`
                means you asked for one on a network where a reset is not possible. `res_line_needs_number` means a change would
                leave a Res Line with no number. `resLines` names each line. Send the request again with a `resLineResolutions`
                choice for each. `bundle_draft_limit` means you sent a data order for a bundle that already holds as many draft
                orders as one may. Send or remove some of its drafts, or start another bundle. We may add codes. Treat an
                unknown code by its `status`. Example: not_found.
            reason (str): Client-friendly reason for the error. Example: Resource not found..
            message_id (str | Unset): This request's id, the same as the `CN-Message-Id` response header. Quote it to
                support. Example: 01JD3Q5V8Y6W2K4N7R9T1B3C5E.
            doc_url (str | Unset): The `code`'s entry on the developer site's errors page. Example:
                https://api.checknetworks.tools/docs/concepts/errors/#not_found.
            carrier_code (str | Unset): The carrier's own error code, where the failure was a carrier rejection of the
                request. Examples are NBN's RJ002003 and 001013. Absent when the error did not originate at a carrier. Example:
                RJ002003.
            remaining_rows (int | None | Unset): On a `sq_batch_allowance_exceeded` error, the rows your account may still
                qualify by batch today. Null when the day has no row limit and the refusal is the hourly batch count. Absent on
                every other error. Example: 120.
            charge (ErrorErrorCharge | Unset): On a `charge_acknowledgement_required` error, the charge the request would
                incur. Repeat the request accepting it to go ahead. Absent on every other error.
            consent (str | Unset): On a `charge_acknowledgement_required` error for call recording, the consent you accept
                by sending `acknowledgeRecording: true`. Absent on every other error.
            hold_id (str | Unset): On a `POST /numbers` that took an offered number but could not place the order, a hold on
                that number, until `heldUntil`. Order again with this `holdId` and the same `type`, `szu` and `blockSize`. That
                order takes the same number. Absent on every other error.
            held_until (datetime.datetime | Unset): When the `holdId` beside it runs out. Absent on every other error.
            allowance (ErrorErrorAllowance | Unset): On a `rate_limited` error from `POST /numbers/lookup`, the account's
                daily number lookup allowance. It says how many lookups the account is allowed, how many it used today, and how
                many the refused batch asked for. It resets at midnight Brisbane time. `Retry-After` gives the seconds until
                then. Absent on every other error.
            res_lines (list[ErrorErrorResLinesItem] | Unset): On a `res_line_needs_number` error, each Res Line the change
                would leave with no number, and the choices for it. Send the request again with `resLineResolutions` holding one
                choice per line. Absent on every other error.
            existing_webhook_id (str | Unset): On a `409` from `POST /webhooks`, the endpoint already registered at that
                URL. Absent on every other error. Example: 12.
            fields (list[ErrorErrorFieldsItem] | Unset): On a `validation_failed` error, one entry per failed rule, naming
                the input it was about. Absent on every other error.
     """

    status: int
    code: ErrorErrorCode
    reason: str
    message_id: str | Unset = UNSET
    doc_url: str | Unset = UNSET
    carrier_code: str | Unset = UNSET
    remaining_rows: int | None | Unset = UNSET
    charge: ErrorErrorCharge | Unset = UNSET
    consent: str | Unset = UNSET
    hold_id: str | Unset = UNSET
    held_until: datetime.datetime | Unset = UNSET
    allowance: ErrorErrorAllowance | Unset = UNSET
    res_lines: list[ErrorErrorResLinesItem] | Unset = UNSET
    existing_webhook_id: str | Unset = UNSET
    fields: list[ErrorErrorFieldsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.error_error_allowance import ErrorErrorAllowance # noqa: PLC0415
        from ..models.error_error_charge import ErrorErrorCharge # noqa: PLC0415
        from ..models.error_error_fields_item import ErrorErrorFieldsItem # noqa: PLC0415
        from ..models.error_error_res_lines_item import ErrorErrorResLinesItem # noqa: PLC0415
        status = self.status

        code: str = self.code

        reason = self.reason

        message_id = self.message_id

        doc_url = self.doc_url

        carrier_code = self.carrier_code

        remaining_rows: int | None | Unset
        if isinstance(self.remaining_rows, Unset):
            remaining_rows = UNSET
        else:
            remaining_rows = self.remaining_rows

        charge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charge, Unset):
            charge = self.charge.to_dict()

        consent = self.consent

        hold_id = self.hold_id

        held_until: str | Unset = UNSET
        if not isinstance(self.held_until, Unset):
            held_until = self.held_until.isoformat()

        allowance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.allowance, Unset):
            allowance = self.allowance.to_dict()

        res_lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.res_lines, Unset):
            res_lines = []
            for res_lines_item_data in self.res_lines:
                res_lines_item = res_lines_item_data.to_dict()
                res_lines.append(res_lines_item)



        existing_webhook_id = self.existing_webhook_id

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "code": code,
            "reason": reason,
        })
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if doc_url is not UNSET:
            field_dict["docUrl"] = doc_url
        if carrier_code is not UNSET:
            field_dict["carrierCode"] = carrier_code
        if remaining_rows is not UNSET:
            field_dict["remainingRows"] = remaining_rows
        if charge is not UNSET:
            field_dict["charge"] = charge
        if consent is not UNSET:
            field_dict["consent"] = consent
        if hold_id is not UNSET:
            field_dict["holdId"] = hold_id
        if held_until is not UNSET:
            field_dict["heldUntil"] = held_until
        if allowance is not UNSET:
            field_dict["allowance"] = allowance
        if res_lines is not UNSET:
            field_dict["resLines"] = res_lines
        if existing_webhook_id is not UNSET:
            field_dict["existingWebhookId"] = existing_webhook_id
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.error_error_allowance import ErrorErrorAllowance # noqa: PLC0415
        from ..models.error_error_charge import ErrorErrorCharge # noqa: PLC0415
        from ..models.error_error_fields_item import ErrorErrorFieldsItem # noqa: PLC0415
        from ..models.error_error_res_lines_item import ErrorErrorResLinesItem # noqa: PLC0415
        d = dict(src_dict)
        status = d.pop("status")

        code = check_error_error_code(d.pop("code"))




        reason = d.pop("reason")

        message_id = d.pop("messageId", UNSET)

        doc_url = d.pop("docUrl", UNSET)

        carrier_code = d.pop("carrierCode", UNSET)

        def _parse_remaining_rows(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remaining_rows = _parse_remaining_rows(d.pop("remainingRows", UNSET))


        _charge = d.pop("charge", UNSET)
        charge: ErrorErrorCharge | Unset
        if isinstance(_charge,  Unset):
            charge = UNSET
        else:
            charge = ErrorErrorCharge.from_dict(_charge)




        consent = d.pop("consent", UNSET)

        hold_id = d.pop("holdId", UNSET)

        _held_until = d.pop("heldUntil", UNSET)
        held_until: datetime.datetime | Unset
        if isinstance(_held_until,  Unset):
            held_until = UNSET
        else:
            held_until = datetime.datetime.fromisoformat(_held_until)




        _allowance = d.pop("allowance", UNSET)
        allowance: ErrorErrorAllowance | Unset
        if isinstance(_allowance,  Unset):
            allowance = UNSET
        else:
            allowance = ErrorErrorAllowance.from_dict(_allowance)




        _res_lines = d.pop("resLines", UNSET)
        res_lines: list[ErrorErrorResLinesItem] | Unset = UNSET
        if _res_lines is not UNSET:
            res_lines = []
            for res_lines_item_data in _res_lines:
                res_lines_item = ErrorErrorResLinesItem.from_dict(res_lines_item_data)



                res_lines.append(res_lines_item)


        existing_webhook_id = d.pop("existingWebhookId", UNSET)

        _fields = d.pop("fields", UNSET)
        fields: list[ErrorErrorFieldsItem] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = ErrorErrorFieldsItem.from_dict(fields_item_data)



                fields.append(fields_item)


        error_error = cls(
            status=status,
            code=code,
            reason=reason,
            message_id=message_id,
            doc_url=doc_url,
            carrier_code=carrier_code,
            remaining_rows=remaining_rows,
            charge=charge,
            consent=consent,
            hold_id=hold_id,
            held_until=held_until,
            allowance=allowance,
            res_lines=res_lines,
            existing_webhook_id=existing_webhook_id,
            fields=fields,
        )


        error_error.additional_properties = d
        return error_error

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
