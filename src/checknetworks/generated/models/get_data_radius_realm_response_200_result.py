from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_data_radius_realm_response_200_result_status import check_get_data_radius_realm_response_200_result_status
from ..models.get_data_radius_realm_response_200_result_status import GetDataRadiusRealmResponse200ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetDataRadiusRealmResponse200Result")



@_attrs_define
class GetDataRadiusRealmResponse200Result:
    """ 
        Attributes:
            realm (str | Unset):  Example: example.net.au.
            status (GetDataRadiusRealmResponse200ResultStatus | Unset): `Active` once the realm is on your account. A
                request you have made is `Pending` until Check Networks decides it, then `Approved` (and `Active` from the next
                read) or `Rejected`.
            reason (None | str | Unset): Why a request was rejected; null otherwise.
            users (int | Unset): Active RADIUS users in this realm (0 for a request).
     """

    realm: str | Unset = UNSET
    status: GetDataRadiusRealmResponse200ResultStatus | Unset = UNSET
    reason: None | str | Unset = UNSET
    users: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        realm = self.realm

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        users = self.users


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if realm is not UNSET:
            field_dict["realm"] = realm
        if status is not UNSET:
            field_dict["status"] = status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if users is not UNSET:
            field_dict["users"] = users

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        realm = d.pop("realm", UNSET)

        _status = d.pop("status", UNSET)
        status: GetDataRadiusRealmResponse200ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_get_data_radius_realm_response_200_result_status(_status)




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        users = d.pop("users", UNSET)

        get_data_radius_realm_response_200_result = cls(
            realm=realm,
            status=status,
            reason=reason,
            users=users,
        )


        get_data_radius_realm_response_200_result.additional_properties = d
        return get_data_radius_realm_response_200_result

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
