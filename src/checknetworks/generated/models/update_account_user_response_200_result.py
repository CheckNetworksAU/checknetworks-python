from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_account_user_response_200_result_new_details import UpdateAccountUserResponse200ResultNewDetails
  from ..models.update_account_user_response_200_result_old_details import UpdateAccountUserResponse200ResultOldDetails





T = TypeVar("T", bound="UpdateAccountUserResponse200Result")



@_attrs_define
class UpdateAccountUserResponse200Result:
    """ JSON Object containing the request result.

        Attributes:
            id (str | Unset): The User ID of the Modified User.
            old_details (UpdateAccountUserResponse200ResultOldDetails | Unset): A JSON Object containing the details as they
                were previously stored with Check Networks.
            new_details (UpdateAccountUserResponse200ResultNewDetails | Unset): A JSON Object containing the details as they
                are now stored with Check Networks.
     """

    id: str | Unset = UNSET
    old_details: UpdateAccountUserResponse200ResultOldDetails | Unset = UNSET
    new_details: UpdateAccountUserResponse200ResultNewDetails | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_account_user_response_200_result_new_details import UpdateAccountUserResponse200ResultNewDetails # noqa: PLC0415
        from ..models.update_account_user_response_200_result_old_details import UpdateAccountUserResponse200ResultOldDetails # noqa: PLC0415
        id = self.id

        old_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.old_details, Unset):
            old_details = self.old_details.to_dict()

        new_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_details, Unset):
            new_details = self.new_details.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if old_details is not UNSET:
            field_dict["oldDetails"] = old_details
        if new_details is not UNSET:
            field_dict["newDetails"] = new_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_account_user_response_200_result_new_details import UpdateAccountUserResponse200ResultNewDetails # noqa: PLC0415
        from ..models.update_account_user_response_200_result_old_details import UpdateAccountUserResponse200ResultOldDetails # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _old_details = d.pop("oldDetails", UNSET)
        old_details: UpdateAccountUserResponse200ResultOldDetails | Unset
        if isinstance(_old_details,  Unset):
            old_details = UNSET
        else:
            old_details = UpdateAccountUserResponse200ResultOldDetails.from_dict(_old_details)




        _new_details = d.pop("newDetails", UNSET)
        new_details: UpdateAccountUserResponse200ResultNewDetails | Unset
        if isinstance(_new_details,  Unset):
            new_details = UNSET
        else:
            new_details = UpdateAccountUserResponse200ResultNewDetails.from_dict(_new_details)




        update_account_user_response_200_result = cls(
            id=id,
            old_details=old_details,
            new_details=new_details,
        )


        update_account_user_response_200_result.additional_properties = d
        return update_account_user_response_200_result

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
