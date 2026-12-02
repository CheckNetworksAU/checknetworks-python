from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.provisioning_details import ProvisioningDetails
  from ..models.reason_code import ReasonCode
  from ..models.related_item import RelatedItem





T = TypeVar("T", bound="ProvisioningResponse")



@_attrs_define
class ProvisioningResponse:
    """ 
        Attributes:
            id (str): Our Service ID
            href (str): URL to retrieve the provisioned service details
            status (str): The status of the Provisioning request
            related_order (RelatedItem):
            provisioning (ProvisioningDetails):
            query_date_time (str | Unset): When this query response was generated
            created_at (datetime.datetime | None | Unset): When the order was placed, in UTC. Present on `GET
                /nbn/provisioning/{reference}`.
            updated_at (datetime.datetime | None | Unset): When the order last changed, in UTC. Present on `GET
                /nbn/provisioning/{reference}`.
            related_product (RelatedItem | Unset):
            related_place (RelatedItem | Unset):
            reason_code (ReasonCode | Unset):
            warnings (list[str] | Unset): On `POST /nbn/provisioning/order` and `POST /opticomm/provisioning/order` with a
                `destination` (Layer 2) only. One sentence for each of your other pending orders that has chosen the same `cTag`
                on this destination, naming the order. The tag is still accepted: the service built first keeps it, and the
                other is refused when it is built. Empty otherwise, as `warnings` on `POST /data/provisioning/layer2`.
     """

    id: str
    href: str
    status: str
    related_order: RelatedItem
    provisioning: ProvisioningDetails
    query_date_time: str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    related_product: RelatedItem | Unset = UNSET
    related_place: RelatedItem | Unset = UNSET
    reason_code: ReasonCode | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.provisioning_details import ProvisioningDetails # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_item import RelatedItem # noqa: PLC0415
        id = self.id

        href = self.href

        status = self.status

        related_order = self.related_order.to_dict()

        provisioning = self.provisioning.to_dict()

        query_date_time = self.query_date_time

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        related_product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_product, Unset):
            related_product = self.related_product.to_dict()

        related_place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_place, Unset):
            related_place = self.related_place.to_dict()

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "status": status,
            "relatedOrder": related_order,
            "provisioning": provisioning,
        })
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if related_product is not UNSET:
            field_dict["relatedProduct"] = related_product
        if related_place is not UNSET:
            field_dict["relatedPlace"] = related_place
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provisioning_details import ProvisioningDetails # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_item import RelatedItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href")

        status = d.pop("status")

        related_order = RelatedItem.from_dict(d.pop("relatedOrder"))




        provisioning = ProvisioningDetails.from_dict(d.pop("provisioning"))




        query_date_time = d.pop("queryDateTime", UNSET)

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        _related_product = d.pop("relatedProduct", UNSET)
        related_product: RelatedItem | Unset
        if isinstance(_related_product,  Unset):
            related_product = UNSET
        else:
            related_product = RelatedItem.from_dict(_related_product)




        _related_place = d.pop("relatedPlace", UNSET)
        related_place: RelatedItem | Unset
        if isinstance(_related_place,  Unset):
            related_place = UNSET
        else:
            related_place = RelatedItem.from_dict(_related_place)




        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: ReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = ReasonCode.from_dict(_reason_code)




        warnings = cast(list[str], d.pop("warnings", UNSET))


        provisioning_response = cls(
            id=id,
            href=href,
            status=status,
            related_order=related_order,
            provisioning=provisioning,
            query_date_time=query_date_time,
            created_at=created_at,
            updated_at=updated_at,
            related_product=related_product,
            related_place=related_place,
            reason_code=reason_code,
            warnings=warnings,
        )


        provisioning_response.additional_properties = d
        return provisioning_response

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
