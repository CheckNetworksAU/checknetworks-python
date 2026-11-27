from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.create_end_users_from_xero_contacts_response_201_result_created_item import CreateEndUsersFromXeroContactsResponse201ResultCreatedItem
  from ..models.create_end_users_from_xero_contacts_response_201_result_error_type_0 import CreateEndUsersFromXeroContactsResponse201ResultErrorType0





T = TypeVar("T", bound="CreateEndUsersFromXeroContactsResponse201Result")



@_attrs_define
class CreateEndUsersFromXeroContactsResponse201Result:
    """ 
        Attributes:
            created (list[CreateEndUsersFromXeroContactsResponse201ResultCreatedItem]):
            skipped (list[str]): Contacts already linked, archived or not found.
            not_tried (list[str]): When Xero failed part way, the contact it failed on and every one after it; empty
                otherwise.
            error (CreateEndUsersFromXeroContactsResponse201ResultErrorType0 | None): Why Xero stopped part way; `null` when
                every contact was tried.
     """

    created: list[CreateEndUsersFromXeroContactsResponse201ResultCreatedItem]
    skipped: list[str]
    not_tried: list[str]
    error: CreateEndUsersFromXeroContactsResponse201ResultErrorType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_end_users_from_xero_contacts_response_201_result_created_item import CreateEndUsersFromXeroContactsResponse201ResultCreatedItem # noqa: PLC0415
        from ..models.create_end_users_from_xero_contacts_response_201_result_error_type_0 import CreateEndUsersFromXeroContactsResponse201ResultErrorType0 # noqa: PLC0415
        created = []
        for created_item_data in self.created:
            created_item = created_item_data.to_dict()
            created.append(created_item)



        skipped = self.skipped



        not_tried = self.not_tried



        error: dict[str, Any] | None
        if isinstance(self.error, CreateEndUsersFromXeroContactsResponse201ResultErrorType0):
            error = self.error.to_dict()
        else:
            error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "created": created,
            "skipped": skipped,
            "notTried": not_tried,
            "error": error,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_end_users_from_xero_contacts_response_201_result_created_item import CreateEndUsersFromXeroContactsResponse201ResultCreatedItem # noqa: PLC0415
        from ..models.create_end_users_from_xero_contacts_response_201_result_error_type_0 import CreateEndUsersFromXeroContactsResponse201ResultErrorType0 # noqa: PLC0415
        d = dict(src_dict)
        created = []
        _created = d.pop("created")
        for created_item_data in (_created):
            created_item = CreateEndUsersFromXeroContactsResponse201ResultCreatedItem.from_dict(created_item_data)



            created.append(created_item)


        skipped = cast(list[str], d.pop("skipped"))


        not_tried = cast(list[str], d.pop("notTried"))


        def _parse_error(data: object) -> CreateEndUsersFromXeroContactsResponse201ResultErrorType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = CreateEndUsersFromXeroContactsResponse201ResultErrorType0.from_dict(data)



                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateEndUsersFromXeroContactsResponse201ResultErrorType0 | None, data)

        error = _parse_error(d.pop("error"))


        create_end_users_from_xero_contacts_response_201_result = cls(
            created=created,
            skipped=skipped,
            not_tried=not_tried,
            error=error,
        )


        create_end_users_from_xero_contacts_response_201_result.additional_properties = d
        return create_end_users_from_xero_contacts_response_201_result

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
