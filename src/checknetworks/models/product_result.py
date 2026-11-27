from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_result_primary_access_technology import check_product_result_primary_access_technology
from ..models.product_result_primary_access_technology import ProductResultPrimaryAccessTechnology
from ..models.product_result_product_type import check_product_result_product_type
from ..models.product_result_product_type import ProductResultProductType
from ..models.product_result_status import check_product_result_status
from ..models.product_result_status import ProductResultStatus
from ..models.product_result_suspension_takes_effect import check_product_result_suspension_takes_effect
from ..models.product_result_suspension_takes_effect import ProductResultSuspensionTakesEffect
from ..models.product_result_technology import check_product_result_technology
from ..models.product_result_technology import ProductResultTechnology
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.product_customer import ProductCustomer
  from ..models.product_end_user import ProductEndUser
  from ..models.product_result_deletion import ProductResultDeletion
  from ..models.related_product_sku import RelatedProductSKU
  from ..models.service_result import ServiceResult





T = TypeVar("T", bound="ProductResult")



@_attrs_define
class ProductResult:
    """ 
        Attributes:
            id (str | Unset): The NBN Reference # for the product instance
            product_type (ProductResultProductType | Unset): The Product Type of the Product Instance Example: TC1.
            status (ProductResultStatus | Unset): The Status of the Product Instance Example: Active.
            suspension_takes_effect (ProductResultSuspensionTakesEffect | Unset): Our own field. It is present only while we
                hold the service suspended, and the carrier's product stays Active. It says how soon the suspension takes
                effect. Absent otherwise. Example: within 15 minutes.
            customer_ref (str | Unset): The Reseller Customer Account # of the Product Instance
            technology (ProductResultTechnology | Unset): The Technology of the Product Instance Example: NFAS.
            primary_access_technology (ProductResultPrimaryAccessTechnology | Unset): The Primary Access Technology of the
                Product Instance Example: Fibre.
            location_ref (str | Unset): The Address Location # of the Product Instance
            restoration_sla (RelatedProductSKU | Unset):
            bandwidth_product (RelatedProductSKU | Unset):
            customer (ProductCustomer | Unset):
            end_user (ProductEndUser | Unset):
            services (list[ServiceResult] | Unset):
            deletion (ProductResultDeletion | Unset):
     """

    id: str | Unset = UNSET
    product_type: ProductResultProductType | Unset = UNSET
    status: ProductResultStatus | Unset = UNSET
    suspension_takes_effect: ProductResultSuspensionTakesEffect | Unset = UNSET
    customer_ref: str | Unset = UNSET
    technology: ProductResultTechnology | Unset = UNSET
    primary_access_technology: ProductResultPrimaryAccessTechnology | Unset = UNSET
    location_ref: str | Unset = UNSET
    restoration_sla: RelatedProductSKU | Unset = UNSET
    bandwidth_product: RelatedProductSKU | Unset = UNSET
    customer: ProductCustomer | Unset = UNSET
    end_user: ProductEndUser | Unset = UNSET
    services: list[ServiceResult] | Unset = UNSET
    deletion: ProductResultDeletion | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.product_customer import ProductCustomer # noqa: PLC0415
        from ..models.product_end_user import ProductEndUser # noqa: PLC0415
        from ..models.product_result_deletion import ProductResultDeletion # noqa: PLC0415
        from ..models.related_product_sku import RelatedProductSKU # noqa: PLC0415
        from ..models.service_result import ServiceResult # noqa: PLC0415
        id = self.id

        product_type: str | Unset = UNSET
        if not isinstance(self.product_type, Unset):
            product_type = self.product_type


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        suspension_takes_effect: str | Unset = UNSET
        if not isinstance(self.suspension_takes_effect, Unset):
            suspension_takes_effect = self.suspension_takes_effect


        customer_ref = self.customer_ref

        technology: str | Unset = UNSET
        if not isinstance(self.technology, Unset):
            technology = self.technology


        primary_access_technology: str | Unset = UNSET
        if not isinstance(self.primary_access_technology, Unset):
            primary_access_technology = self.primary_access_technology


        location_ref = self.location_ref

        restoration_sla: dict[str, Any] | Unset = UNSET
        if not isinstance(self.restoration_sla, Unset):
            restoration_sla = self.restoration_sla.to_dict()

        bandwidth_product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bandwidth_product, Unset):
            bandwidth_product = self.bandwidth_product.to_dict()

        customer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.customer, Unset):
            customer = self.customer.to_dict()

        end_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.end_user, Unset):
            end_user = self.end_user.to_dict()

        services: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = []
            for services_item_data in self.services:
                services_item = services_item_data.to_dict()
                services.append(services_item)



        deletion: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deletion, Unset):
            deletion = self.deletion.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if product_type is not UNSET:
            field_dict["productType"] = product_type
        if status is not UNSET:
            field_dict["status"] = status
        if suspension_takes_effect is not UNSET:
            field_dict["suspensionTakesEffect"] = suspension_takes_effect
        if customer_ref is not UNSET:
            field_dict["customerRef"] = customer_ref
        if technology is not UNSET:
            field_dict["technology"] = technology
        if primary_access_technology is not UNSET:
            field_dict["primaryAccessTechnology"] = primary_access_technology
        if location_ref is not UNSET:
            field_dict["locationRef"] = location_ref
        if restoration_sla is not UNSET:
            field_dict["restorationSla"] = restoration_sla
        if bandwidth_product is not UNSET:
            field_dict["bandwidthProduct"] = bandwidth_product
        if customer is not UNSET:
            field_dict["customer"] = customer
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if services is not UNSET:
            field_dict["services"] = services
        if deletion is not UNSET:
            field_dict["deletion"] = deletion

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_customer import ProductCustomer # noqa: PLC0415
        from ..models.product_end_user import ProductEndUser # noqa: PLC0415
        from ..models.product_result_deletion import ProductResultDeletion # noqa: PLC0415
        from ..models.related_product_sku import RelatedProductSKU # noqa: PLC0415
        from ..models.service_result import ServiceResult # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _product_type = d.pop("productType", UNSET)
        product_type: ProductResultProductType | Unset
        if isinstance(_product_type,  Unset):
            product_type = UNSET
        else:
            product_type = check_product_result_product_type(_product_type)




        _status = d.pop("status", UNSET)
        status: ProductResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_product_result_status(_status)




        _suspension_takes_effect = d.pop("suspensionTakesEffect", UNSET)
        suspension_takes_effect: ProductResultSuspensionTakesEffect | Unset
        if isinstance(_suspension_takes_effect,  Unset):
            suspension_takes_effect = UNSET
        else:
            suspension_takes_effect = check_product_result_suspension_takes_effect(_suspension_takes_effect)




        customer_ref = d.pop("customerRef", UNSET)

        _technology = d.pop("technology", UNSET)
        technology: ProductResultTechnology | Unset
        if isinstance(_technology,  Unset):
            technology = UNSET
        else:
            technology = check_product_result_technology(_technology)




        _primary_access_technology = d.pop("primaryAccessTechnology", UNSET)
        primary_access_technology: ProductResultPrimaryAccessTechnology | Unset
        if isinstance(_primary_access_technology,  Unset):
            primary_access_technology = UNSET
        else:
            primary_access_technology = check_product_result_primary_access_technology(_primary_access_technology)




        location_ref = d.pop("locationRef", UNSET)

        _restoration_sla = d.pop("restorationSla", UNSET)
        restoration_sla: RelatedProductSKU | Unset
        if isinstance(_restoration_sla,  Unset):
            restoration_sla = UNSET
        else:
            restoration_sla = RelatedProductSKU.from_dict(_restoration_sla)




        _bandwidth_product = d.pop("bandwidthProduct", UNSET)
        bandwidth_product: RelatedProductSKU | Unset
        if isinstance(_bandwidth_product,  Unset):
            bandwidth_product = UNSET
        else:
            bandwidth_product = RelatedProductSKU.from_dict(_bandwidth_product)




        _customer = d.pop("customer", UNSET)
        customer: ProductCustomer | Unset
        if isinstance(_customer,  Unset):
            customer = UNSET
        else:
            customer = ProductCustomer.from_dict(_customer)




        _end_user = d.pop("endUser", UNSET)
        end_user: ProductEndUser | Unset
        if isinstance(_end_user,  Unset):
            end_user = UNSET
        else:
            end_user = ProductEndUser.from_dict(_end_user)




        _services = d.pop("services", UNSET)
        services: list[ServiceResult] | Unset = UNSET
        if _services is not UNSET:
            services = []
            for services_item_data in _services:
                services_item = ServiceResult.from_dict(services_item_data)



                services.append(services_item)


        _deletion = d.pop("deletion", UNSET)
        deletion: ProductResultDeletion | Unset
        if isinstance(_deletion,  Unset):
            deletion = UNSET
        else:
            deletion = ProductResultDeletion.from_dict(_deletion)




        product_result = cls(
            id=id,
            product_type=product_type,
            status=status,
            suspension_takes_effect=suspension_takes_effect,
            customer_ref=customer_ref,
            technology=technology,
            primary_access_technology=primary_access_technology,
            location_ref=location_ref,
            restoration_sla=restoration_sla,
            bandwidth_product=bandwidth_product,
            customer=customer,
            end_user=end_user,
            services=services,
            deletion=deletion,
        )


        product_result.additional_properties = d
        return product_result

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
