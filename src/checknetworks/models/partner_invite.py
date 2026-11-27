from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.partner_product_ref import PartnerProductRef





T = TypeVar("T", bound="PartnerInvite")



@_attrs_define
class PartnerInvite:
    """ An open invitation to a partner login.

        Attributes:
            id (str):  Example: 7e2d1c9b-4a5f-4b6c-9d8e-1f0a2b3c4d5e.
            email (str):
            end_users (list[str]): The end users the partner will reach, by end-user number.
            products (list[PartnerProductRef]):
            expires_at (datetime.datetime):
            created_at (datetime.datetime | None):
     """

    id: str
    email: str
    end_users: list[str]
    products: list[PartnerProductRef]
    expires_at: datetime.datetime
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_product_ref import PartnerProductRef # noqa: PLC0415
        id = self.id

        email = self.email

        end_users = self.end_users



        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)



        expires_at = self.expires_at.isoformat()

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "email": email,
            "endUsers": end_users,
            "products": products,
            "expiresAt": expires_at,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_product_ref import PartnerProductRef # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        email = d.pop("email")

        end_users = cast(list[str], d.pop("endUsers"))


        products = []
        _products = d.pop("products")
        for products_item_data in (_products):
            products_item = PartnerProductRef.from_dict(products_item_data)



            products.append(products_item)


        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        partner_invite = cls(
            id=id,
            email=email,
            end_users=end_users,
            products=products,
            expires_at=expires_at,
            created_at=created_at,
        )


        partner_invite.additional_properties = d
        return partner_invite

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
