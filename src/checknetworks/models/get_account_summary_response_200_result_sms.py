from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_account_summary_response_200_result_sms_activation_status import check_get_account_summary_response_200_result_sms_activation_status
from ..models.get_account_summary_response_200_result_sms_activation_status import GetAccountSummaryResponse200ResultSmsActivationStatus
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="GetAccountSummaryResponse200ResultSms")



@_attrs_define
class GetAccountSummaryResponse200ResultSms:
    """ Whether your account may send SMS, and its latest request to activate SMS. See `POST /sms/activation-requests`.

        Attributes:
            may_send (bool): True while SMS is active, or, for an account sending before activation was required, until the
                Scams Prevention Framework's SMS rules commence. False means `POST /sms` answers `sms_not_activated`.
            activation_status (GetAccountSummaryResponse200ResultSmsActivationStatus): The latest request's status, or
                `not_requested`.
            activation_request_id (None | UUID): The latest request's id, for `GET /sms/activation-requests/{id}`.
     """

    may_send: bool
    activation_status: GetAccountSummaryResponse200ResultSmsActivationStatus
    activation_request_id: None | UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        may_send = self.may_send

        activation_status: str = self.activation_status

        activation_request_id: None | str
        if isinstance(self.activation_request_id, UUID):
            activation_request_id = str(self.activation_request_id)
        else:
            activation_request_id = self.activation_request_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "maySend": may_send,
            "activationStatus": activation_status,
            "activationRequestId": activation_request_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        may_send = d.pop("maySend")

        activation_status = check_get_account_summary_response_200_result_sms_activation_status(d.pop("activationStatus"))




        def _parse_activation_request_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activation_request_id_type_0 = UUID(data)



                return activation_request_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        activation_request_id = _parse_activation_request_id(d.pop("activationRequestId"))


        get_account_summary_response_200_result_sms = cls(
            may_send=may_send,
            activation_status=activation_status,
            activation_request_id=activation_request_id,
        )


        get_account_summary_response_200_result_sms.additional_properties = d
        return get_account_summary_response_200_result_sms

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
