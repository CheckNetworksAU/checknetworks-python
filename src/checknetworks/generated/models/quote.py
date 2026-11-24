from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quote_category import check_quote_category
from ..models.quote_category import QuoteCategory
from ..models.quote_region import check_quote_region
from ..models.quote_region import QuoteRegion
from ..models.quote_slr import check_quote_slr
from ..models.quote_slr import QuoteSlr
from ..models.quote_status import check_quote_status
from ..models.quote_status import QuoteStatus
from ..models.quote_sub_status import check_quote_sub_status
from ..models.quote_sub_status import QuoteSubStatus
from ..models.quote_zone import check_quote_zone
from ..models.quote_zone import QuoteZone
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.date_period import DatePeriod
  from ..models.event_note_reference import EventNoteReference
  from ..models.place_reference import PlaceReference
  from ..models.product_offering_reference import ProductOfferingReference
  from ..models.quote_approval import QuoteApproval
  from ..models.quote_item_reference import QuoteItemReference
  from ..models.quote_specification_reference import QuoteSpecificationReference





T = TypeVar("T", bound="Quote")



@_attrs_define
class Quote:
    """ 
        Attributes:
            id (str | Unset): A unique identifier for quote
            external_id (str | Unset): Reference provided by the RSP
            category (QuoteCategory | Unset): Type of quote being requested. Example: Connect.
            description (str | Unset): A description of the requested quote
            quote_date (datetime.datetime | Unset): Date on which quote was requested.
            poi_name (str | Unset): The name of the nbn POI for this connection: its code, then its name, as the carrier
                writes it. The carrier's own capitalisation is kept, so the name may arrive in capitals ("4TNS - TOWNSVILLE");
                compare the code. Example: 2ALB - Albury.
            zone (QuoteZone | Unset): The nbn EE Zone for the Address in this Quote Example: CBD.
            region (QuoteRegion | Unset): The nbn EE Region for the Address in this Quote Example: Region 1.
            slr (QuoteSlr | Unset): nbn Service Level Region (SLR) for issue response times Example: Isolated.
            estimated_delivery_time (str | Unset): Number of days (after order acceptance) when service will be activated
            status (QuoteStatus | Unset): Status of the Quote being requested. `Complete` is the one priced status.
                `Rejected`, `Cancelled`, `Closed` and `Expired` end the quote without a price, and a new quote can be requested
                for the location. A status the carrier sends outside this list is published as `InProgress`. Example:
                Acknowledged.
            sub_status (QuoteSubStatus | Unset): Present only while an `InProgress` quote is held waiting on you ("Action
                Required"): the carrier's reason is in `eventNote`. Contact support to give the carrier what it needs. The
                `quote.actionRequired` webhook is sent when it is set. Example: Pending.
            product_offering (ProductOfferingReference | Unset):
            place (PlaceReference | Unset):
            address (str | Unset): Ours, not the carrier's: the premises address for `place.id`, as the portal shows it.
                Absent when we hold no address for the location. Example: Lot 708 16 De Vecchi Cl, Edmonton, QLD.
            fibre_build_category (str | Unset): Ours: the fibre build category the carrier gave for the premises, as the
                portal shows it. Absent until the carrier gives one. Example: A.
            valid_for (DatePeriod | Unset):
            quote_specification (QuoteSpecificationReference | Unset):
            quote_item (list[QuoteItemReference] | Unset):
            quote_service_item (list[QuoteItemReference] | Unset):
            quote_resource_item (list[QuoteItemReference] | Unset):
            event_note (EventNoteReference | Unset):
            quote_approval (QuoteApproval | Unset):
     """

    id: str | Unset = UNSET
    external_id: str | Unset = UNSET
    category: QuoteCategory | Unset = UNSET
    description: str | Unset = UNSET
    quote_date: datetime.datetime | Unset = UNSET
    poi_name: str | Unset = UNSET
    zone: QuoteZone | Unset = UNSET
    region: QuoteRegion | Unset = UNSET
    slr: QuoteSlr | Unset = UNSET
    estimated_delivery_time: str | Unset = UNSET
    status: QuoteStatus | Unset = UNSET
    sub_status: QuoteSubStatus | Unset = UNSET
    product_offering: ProductOfferingReference | Unset = UNSET
    place: PlaceReference | Unset = UNSET
    address: str | Unset = UNSET
    fibre_build_category: str | Unset = UNSET
    valid_for: DatePeriod | Unset = UNSET
    quote_specification: QuoteSpecificationReference | Unset = UNSET
    quote_item: list[QuoteItemReference] | Unset = UNSET
    quote_service_item: list[QuoteItemReference] | Unset = UNSET
    quote_resource_item: list[QuoteItemReference] | Unset = UNSET
    event_note: EventNoteReference | Unset = UNSET
    quote_approval: QuoteApproval | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.date_period import DatePeriod # noqa: PLC0415
        from ..models.event_note_reference import EventNoteReference # noqa: PLC0415
        from ..models.place_reference import PlaceReference # noqa: PLC0415
        from ..models.product_offering_reference import ProductOfferingReference # noqa: PLC0415
        from ..models.quote_approval import QuoteApproval # noqa: PLC0415
        from ..models.quote_item_reference import QuoteItemReference # noqa: PLC0415
        from ..models.quote_specification_reference import QuoteSpecificationReference # noqa: PLC0415
        id = self.id

        external_id = self.external_id

        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category


        description = self.description

        quote_date: str | Unset = UNSET
        if not isinstance(self.quote_date, Unset):
            quote_date = self.quote_date.isoformat()

        poi_name = self.poi_name

        zone: str | Unset = UNSET
        if not isinstance(self.zone, Unset):
            zone = self.zone


        region: str | Unset = UNSET
        if not isinstance(self.region, Unset):
            region = self.region


        slr: str | Unset = UNSET
        if not isinstance(self.slr, Unset):
            slr = self.slr


        estimated_delivery_time = self.estimated_delivery_time

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        sub_status: str | Unset = UNSET
        if not isinstance(self.sub_status, Unset):
            sub_status = self.sub_status


        product_offering: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_offering, Unset):
            product_offering = self.product_offering.to_dict()

        place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.place, Unset):
            place = self.place.to_dict()

        address = self.address

        fibre_build_category = self.fibre_build_category

        valid_for: dict[str, Any] | Unset = UNSET
        if not isinstance(self.valid_for, Unset):
            valid_for = self.valid_for.to_dict()

        quote_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quote_specification, Unset):
            quote_specification = self.quote_specification.to_dict()

        quote_item: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quote_item, Unset):
            quote_item = []
            for quote_item_item_data in self.quote_item:
                quote_item_item = quote_item_item_data.to_dict()
                quote_item.append(quote_item_item)



        quote_service_item: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quote_service_item, Unset):
            quote_service_item = []
            for quote_service_item_item_data in self.quote_service_item:
                quote_service_item_item = quote_service_item_item_data.to_dict()
                quote_service_item.append(quote_service_item_item)



        quote_resource_item: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quote_resource_item, Unset):
            quote_resource_item = []
            for quote_resource_item_item_data in self.quote_resource_item:
                quote_resource_item_item = quote_resource_item_item_data.to_dict()
                quote_resource_item.append(quote_resource_item_item)



        event_note: dict[str, Any] | Unset = UNSET
        if not isinstance(self.event_note, Unset):
            event_note = self.event_note.to_dict()

        quote_approval: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quote_approval, Unset):
            quote_approval = self.quote_approval.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if category is not UNSET:
            field_dict["category"] = category
        if description is not UNSET:
            field_dict["description"] = description
        if quote_date is not UNSET:
            field_dict["quoteDate"] = quote_date
        if poi_name is not UNSET:
            field_dict["poiName"] = poi_name
        if zone is not UNSET:
            field_dict["zone"] = zone
        if region is not UNSET:
            field_dict["region"] = region
        if slr is not UNSET:
            field_dict["slr"] = slr
        if estimated_delivery_time is not UNSET:
            field_dict["estimatedDeliveryTime"] = estimated_delivery_time
        if status is not UNSET:
            field_dict["status"] = status
        if sub_status is not UNSET:
            field_dict["subStatus"] = sub_status
        if product_offering is not UNSET:
            field_dict["productOffering"] = product_offering
        if place is not UNSET:
            field_dict["place"] = place
        if address is not UNSET:
            field_dict["address"] = address
        if fibre_build_category is not UNSET:
            field_dict["fibreBuildCategory"] = fibre_build_category
        if valid_for is not UNSET:
            field_dict["validFor"] = valid_for
        if quote_specification is not UNSET:
            field_dict["quoteSpecification"] = quote_specification
        if quote_item is not UNSET:
            field_dict["quoteItem"] = quote_item
        if quote_service_item is not UNSET:
            field_dict["quoteServiceItem"] = quote_service_item
        if quote_resource_item is not UNSET:
            field_dict["quoteResourceItem"] = quote_resource_item
        if event_note is not UNSET:
            field_dict["eventNote"] = event_note
        if quote_approval is not UNSET:
            field_dict["quoteApproval"] = quote_approval

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.date_period import DatePeriod # noqa: PLC0415
        from ..models.event_note_reference import EventNoteReference # noqa: PLC0415
        from ..models.place_reference import PlaceReference # noqa: PLC0415
        from ..models.product_offering_reference import ProductOfferingReference # noqa: PLC0415
        from ..models.quote_approval import QuoteApproval # noqa: PLC0415
        from ..models.quote_item_reference import QuoteItemReference # noqa: PLC0415
        from ..models.quote_specification_reference import QuoteSpecificationReference # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        external_id = d.pop("externalId", UNSET)

        _category = d.pop("category", UNSET)
        category: QuoteCategory | Unset
        if isinstance(_category,  Unset):
            category = UNSET
        else:
            category = check_quote_category(_category)




        description = d.pop("description", UNSET)

        _quote_date = d.pop("quoteDate", UNSET)
        quote_date: datetime.datetime | Unset
        if isinstance(_quote_date,  Unset):
            quote_date = UNSET
        else:
            quote_date = datetime.datetime.fromisoformat(_quote_date)




        poi_name = d.pop("poiName", UNSET)

        _zone = d.pop("zone", UNSET)
        zone: QuoteZone | Unset
        if isinstance(_zone,  Unset):
            zone = UNSET
        else:
            zone = check_quote_zone(_zone)




        _region = d.pop("region", UNSET)
        region: QuoteRegion | Unset
        if isinstance(_region,  Unset):
            region = UNSET
        else:
            region = check_quote_region(_region)




        _slr = d.pop("slr", UNSET)
        slr: QuoteSlr | Unset
        if isinstance(_slr,  Unset):
            slr = UNSET
        else:
            slr = check_quote_slr(_slr)




        estimated_delivery_time = d.pop("estimatedDeliveryTime", UNSET)

        _status = d.pop("status", UNSET)
        status: QuoteStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_quote_status(_status)




        _sub_status = d.pop("subStatus", UNSET)
        sub_status: QuoteSubStatus | Unset
        if isinstance(_sub_status,  Unset):
            sub_status = UNSET
        else:
            sub_status = check_quote_sub_status(_sub_status)




        _product_offering = d.pop("productOffering", UNSET)
        product_offering: ProductOfferingReference | Unset
        if isinstance(_product_offering,  Unset):
            product_offering = UNSET
        else:
            product_offering = ProductOfferingReference.from_dict(_product_offering)




        _place = d.pop("place", UNSET)
        place: PlaceReference | Unset
        if isinstance(_place,  Unset):
            place = UNSET
        else:
            place = PlaceReference.from_dict(_place)




        address = d.pop("address", UNSET)

        fibre_build_category = d.pop("fibreBuildCategory", UNSET)

        _valid_for = d.pop("validFor", UNSET)
        valid_for: DatePeriod | Unset
        if isinstance(_valid_for,  Unset):
            valid_for = UNSET
        else:
            valid_for = DatePeriod.from_dict(_valid_for)




        _quote_specification = d.pop("quoteSpecification", UNSET)
        quote_specification: QuoteSpecificationReference | Unset
        if isinstance(_quote_specification,  Unset):
            quote_specification = UNSET
        else:
            quote_specification = QuoteSpecificationReference.from_dict(_quote_specification)




        _quote_item = d.pop("quoteItem", UNSET)
        quote_item: list[QuoteItemReference] | Unset = UNSET
        if _quote_item is not UNSET:
            quote_item = []
            for quote_item_item_data in _quote_item:
                quote_item_item = QuoteItemReference.from_dict(quote_item_item_data)



                quote_item.append(quote_item_item)


        _quote_service_item = d.pop("quoteServiceItem", UNSET)
        quote_service_item: list[QuoteItemReference] | Unset = UNSET
        if _quote_service_item is not UNSET:
            quote_service_item = []
            for quote_service_item_item_data in _quote_service_item:
                quote_service_item_item = QuoteItemReference.from_dict(quote_service_item_item_data)



                quote_service_item.append(quote_service_item_item)


        _quote_resource_item = d.pop("quoteResourceItem", UNSET)
        quote_resource_item: list[QuoteItemReference] | Unset = UNSET
        if _quote_resource_item is not UNSET:
            quote_resource_item = []
            for quote_resource_item_item_data in _quote_resource_item:
                quote_resource_item_item = QuoteItemReference.from_dict(quote_resource_item_item_data)



                quote_resource_item.append(quote_resource_item_item)


        _event_note = d.pop("eventNote", UNSET)
        event_note: EventNoteReference | Unset
        if isinstance(_event_note,  Unset):
            event_note = UNSET
        else:
            event_note = EventNoteReference.from_dict(_event_note)




        _quote_approval = d.pop("quoteApproval", UNSET)
        quote_approval: QuoteApproval | Unset
        if isinstance(_quote_approval,  Unset):
            quote_approval = UNSET
        else:
            quote_approval = QuoteApproval.from_dict(_quote_approval)




        quote = cls(
            id=id,
            external_id=external_id,
            category=category,
            description=description,
            quote_date=quote_date,
            poi_name=poi_name,
            zone=zone,
            region=region,
            slr=slr,
            estimated_delivery_time=estimated_delivery_time,
            status=status,
            sub_status=sub_status,
            product_offering=product_offering,
            place=place,
            address=address,
            fibre_build_category=fibre_build_category,
            valid_for=valid_for,
            quote_specification=quote_specification,
            quote_item=quote_item,
            quote_service_item=quote_service_item,
            quote_resource_item=quote_resource_item,
            event_note=event_note,
            quote_approval=quote_approval,
        )


        quote.additional_properties = d
        return quote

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
