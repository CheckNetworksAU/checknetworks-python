from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_inventory_suspension_takes_effect import check_product_inventory_suspension_takes_effect
from ..models.product_inventory_suspension_takes_effect import ProductInventorySuspensionTakesEffect
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.billing_account import BillingAccount
  from ..models.product import Product
  from ..models.product_specification import ProductSpecification
  from ..models.related_party import RelatedParty
  from ..models.related_place import RelatedPlace





T = TypeVar("T", bound="ProductInventory")



@_attrs_define
class ProductInventory:
    """ 
        Attributes:
            id (str | Unset): Product ID
            href (str | Unset): URL to NBN Product Record
            first_activation_date (datetime.datetime | Unset):
            billing_account (BillingAccount | Unset):
            access_service_technology_type (str | Unset):
            service_restoration_sla (str | Unset):
            battery_backup_service (str | Unset):
            informed_consent (str | Unset):
            priority_assist (str | Unset):
            order_sla (str | Unset):
            end_user_type (str | Unset):
            related_party (RelatedParty | Unset):
            related_place (RelatedPlace | Unset):
            product_ref (list[Product] | Unset):
            product_specification (list[ProductSpecification] | Unset):
            suspension_takes_effect (ProductInventorySuspensionTakesEffect | Unset): Our own field. It is present only while
                we hold the service suspended, and the carrier's product stays Active. It says how soon the suspension takes
                effect. Absent otherwise. Example: within 15 minutes.
            type_ (str | Unset):
            base_type (str | Unset):
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    first_activation_date: datetime.datetime | Unset = UNSET
    billing_account: BillingAccount | Unset = UNSET
    access_service_technology_type: str | Unset = UNSET
    service_restoration_sla: str | Unset = UNSET
    battery_backup_service: str | Unset = UNSET
    informed_consent: str | Unset = UNSET
    priority_assist: str | Unset = UNSET
    order_sla: str | Unset = UNSET
    end_user_type: str | Unset = UNSET
    related_party: RelatedParty | Unset = UNSET
    related_place: RelatedPlace | Unset = UNSET
    product_ref: list[Product] | Unset = UNSET
    product_specification: list[ProductSpecification] | Unset = UNSET
    suspension_takes_effect: ProductInventorySuspensionTakesEffect | Unset = UNSET
    type_: str | Unset = UNSET
    base_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.billing_account import BillingAccount # noqa: PLC0415
        from ..models.product import Product # noqa: PLC0415
        from ..models.product_specification import ProductSpecification # noqa: PLC0415
        from ..models.related_party import RelatedParty # noqa: PLC0415
        from ..models.related_place import RelatedPlace # noqa: PLC0415
        id = self.id

        href = self.href

        first_activation_date: str | Unset = UNSET
        if not isinstance(self.first_activation_date, Unset):
            first_activation_date = self.first_activation_date.isoformat()

        billing_account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_account, Unset):
            billing_account = self.billing_account.to_dict()

        access_service_technology_type = self.access_service_technology_type

        service_restoration_sla = self.service_restoration_sla

        battery_backup_service = self.battery_backup_service

        informed_consent = self.informed_consent

        priority_assist = self.priority_assist

        order_sla = self.order_sla

        end_user_type = self.end_user_type

        related_party: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_party, Unset):
            related_party = self.related_party.to_dict()

        related_place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_place, Unset):
            related_place = self.related_place.to_dict()

        product_ref: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_ref, Unset):
            product_ref = []
            for product_ref_item_data in self.product_ref:
                product_ref_item = product_ref_item_data.to_dict()
                product_ref.append(product_ref_item)



        product_specification: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_specification, Unset):
            product_specification = []
            for product_specification_item_data in self.product_specification:
                product_specification_item = product_specification_item_data.to_dict()
                product_specification.append(product_specification_item)



        suspension_takes_effect: str | Unset = UNSET
        if not isinstance(self.suspension_takes_effect, Unset):
            suspension_takes_effect = self.suspension_takes_effect


        type_ = self.type_

        base_type = self.base_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if first_activation_date is not UNSET:
            field_dict["firstActivationDate"] = first_activation_date
        if billing_account is not UNSET:
            field_dict["billingAccount"] = billing_account
        if access_service_technology_type is not UNSET:
            field_dict["accessServiceTechnologyType"] = access_service_technology_type
        if service_restoration_sla is not UNSET:
            field_dict["serviceRestorationSla"] = service_restoration_sla
        if battery_backup_service is not UNSET:
            field_dict["batteryBackupService"] = battery_backup_service
        if informed_consent is not UNSET:
            field_dict["informedConsent"] = informed_consent
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if order_sla is not UNSET:
            field_dict["orderSla"] = order_sla
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if related_party is not UNSET:
            field_dict["relatedParty"] = related_party
        if related_place is not UNSET:
            field_dict["relatedPlace"] = related_place
        if product_ref is not UNSET:
            field_dict["productRef"] = product_ref
        if product_specification is not UNSET:
            field_dict["productSpecification"] = product_specification
        if suspension_takes_effect is not UNSET:
            field_dict["suspensionTakesEffect"] = suspension_takes_effect
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_account import BillingAccount # noqa: PLC0415
        from ..models.product import Product # noqa: PLC0415
        from ..models.product_specification import ProductSpecification # noqa: PLC0415
        from ..models.related_party import RelatedParty # noqa: PLC0415
        from ..models.related_place import RelatedPlace # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        _first_activation_date = d.pop("firstActivationDate", UNSET)
        first_activation_date: datetime.datetime | Unset
        if isinstance(_first_activation_date,  Unset):
            first_activation_date = UNSET
        else:
            first_activation_date = datetime.datetime.fromisoformat(_first_activation_date)




        _billing_account = d.pop("billingAccount", UNSET)
        billing_account: BillingAccount | Unset
        if isinstance(_billing_account,  Unset):
            billing_account = UNSET
        else:
            billing_account = BillingAccount.from_dict(_billing_account)




        access_service_technology_type = d.pop("accessServiceTechnologyType", UNSET)

        service_restoration_sla = d.pop("serviceRestorationSla", UNSET)

        battery_backup_service = d.pop("batteryBackupService", UNSET)

        informed_consent = d.pop("informedConsent", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        order_sla = d.pop("orderSla", UNSET)

        end_user_type = d.pop("endUserType", UNSET)

        _related_party = d.pop("relatedParty", UNSET)
        related_party: RelatedParty | Unset
        if isinstance(_related_party,  Unset):
            related_party = UNSET
        else:
            related_party = RelatedParty.from_dict(_related_party)




        _related_place = d.pop("relatedPlace", UNSET)
        related_place: RelatedPlace | Unset
        if isinstance(_related_place,  Unset):
            related_place = UNSET
        else:
            related_place = RelatedPlace.from_dict(_related_place)




        _product_ref = d.pop("productRef", UNSET)
        product_ref: list[Product] | Unset = UNSET
        if _product_ref is not UNSET:
            product_ref = []
            for product_ref_item_data in _product_ref:
                product_ref_item = Product.from_dict(product_ref_item_data)



                product_ref.append(product_ref_item)


        _product_specification = d.pop("productSpecification", UNSET)
        product_specification: list[ProductSpecification] | Unset = UNSET
        if _product_specification is not UNSET:
            product_specification = []
            for product_specification_item_data in _product_specification:
                product_specification_item = ProductSpecification.from_dict(product_specification_item_data)



                product_specification.append(product_specification_item)


        _suspension_takes_effect = d.pop("suspensionTakesEffect", UNSET)
        suspension_takes_effect: ProductInventorySuspensionTakesEffect | Unset
        if isinstance(_suspension_takes_effect,  Unset):
            suspension_takes_effect = UNSET
        else:
            suspension_takes_effect = check_product_inventory_suspension_takes_effect(_suspension_takes_effect)




        type_ = d.pop("@type", UNSET)

        base_type = d.pop("@baseType", UNSET)

        product_inventory = cls(
            id=id,
            href=href,
            first_activation_date=first_activation_date,
            billing_account=billing_account,
            access_service_technology_type=access_service_technology_type,
            service_restoration_sla=service_restoration_sla,
            battery_backup_service=battery_backup_service,
            informed_consent=informed_consent,
            priority_assist=priority_assist,
            order_sla=order_sla,
            end_user_type=end_user_type,
            related_party=related_party,
            related_place=related_place,
            product_ref=product_ref,
            product_specification=product_specification,
            suspension_takes_effect=suspension_takes_effect,
            type_=type_,
            base_type=base_type,
        )


        product_inventory.additional_properties = d
        return product_inventory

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
