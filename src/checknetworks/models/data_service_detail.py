from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_network import check_data_service_network
from ..models.data_service_network import DataServiceNetwork
from ..models.data_service_status import check_data_service_status
from ..models.data_service_status import DataServiceStatus
from ..models.suspension_takes_effect_type_1 import check_suspension_takes_effect_type_1
from ..models.suspension_takes_effect_type_1 import SuspensionTakesEffectType1
from ..models.suspension_takes_effect_type_2_type_1 import check_suspension_takes_effect_type_2_type_1
from ..models.suspension_takes_effect_type_2_type_1 import SuspensionTakesEffectType2Type1
from ..models.suspension_takes_effect_type_3_type_1 import check_suspension_takes_effect_type_3_type_1
from ..models.suspension_takes_effect_type_3_type_1 import SuspensionTakesEffectType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.booked_change_ref_type_0 import BookedChangeRefType0
  from ..models.data_service_detail_contract_type_0 import DataServiceDetailContractType0
  from ..models.data_service_detail_session_type_0 import DataServiceDetailSessionType0
  from ..models.data_service_end_user_detail_type_0 import DataServiceEndUserDetailType0
  from ..models.data_service_plan_type_0 import DataServicePlanType0
  from ..models.data_service_poi_type_0 import DataServicePoiType0
  from ..models.data_service_speed import DataServiceSpeed
  from ..models.data_service_suspension import DataServiceSuspension
  from ..models.metadata import Metadata





T = TypeVar("T", bound="DataServiceDetail")



@_attrs_define
class DataServiceDetail:
    """ One of your data services, with its live status.

        Attributes:
            id (str): The product reference. It is an NBN PRI or an Opticomm product. Use it, or `serviceId`, to address the
                service. Example: PRI000123456789.
            href (str): Link to this service on the Check Networks API. Example:
                https://api.checknetworks.com.au/data/services/PRI000123456789.
            network (DataServiceNetwork): The network that delivers the service.
            status (DataServiceStatus): Where the service is up to. A connect still in flight is an order, not a service.
            speed (DataServiceSpeed): The speed of the service's plan, in Mbps.
            suspension (DataServiceSuspension): Whether you can suspend or resume the service, and the suspension on it now.
                You can suspend a service only where Check Networks runs its sign-in. On any other service `offered` is false
                and `notOfferedReason` says why.
            contract (DataServiceDetailContractType0 | None): The service's contract term, as the portal's Contract Term
                card shows it. It says when the term ends, and what disconnecting today would charge, with the plan's and every
                add-on's charge together. Null for a service with no term. For another cease date, use `GET
                /data/services/{ref}/disconnect-quote`.
            session (DataServiceDetailSessionType0 | None): Whether the service is connected right now. Null for a service
                that is not Live.
            service_id (None | str | Unset): The service reference on the network, such as an NBN AVC. Example:
                AVC000248080281.
            suspension_takes_effect (None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 |
                SuspensionTakesEffectType3Type1 | Unset): On a suspended data service, how soon the suspension takes effect. It
                is `within 15 minutes` for a service we cut, which includes a service handed to you at layer 2 on your
                interconnect. It is `within 1 business day` for an Opticomm L3 service, which the carrier suspends for us. Null
                while the service is not suspended. Example: within 15 minutes.
            technology (None | str | Unset): The access technology. Example: FTTP.
            address (None | str | Unset): The service address. Example: 1 Example Street, Brisbane QLD 4000.
            location_id (None | str | Unset): The premises the service is at, an NBN location id or an Opticomm one.
                Example: LOC000079427928.
            poi (DataServicePoiType0 | None | Unset): The NBN point of interconnect the service is carried through, where we
                hold it.
            plan (DataServicePlanType0 | None | Unset): The plan you are billed for, by our SKU and name. Before the service
                has a plan, this is the SKU it was ordered on, with `name` null.
            product_sku (None | str | Unset): The product you are billed for, the `sku` of `plan` once the service has one.
                Your price for it is the row with this `productSku` on `GET /account/pricing`. Null before the service has a
                plan. Example: NBN_ONNET_TC4_BUNDLE_100_40.
            customer_reference (None | str | Unset): Your own reference for the service. Example: CUST-0042.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks and residential lines count as one kind, so a trunk and a line cannot share one
                either. A port in takes one too, kept for the port. The list's `externalRef` filter matches it exactly. Set it
                on create or with PATCH, on create only for a port in, or on an SMS sender request when you ask for the sender.
                Send null to clear it. Null when none is set. Example: CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            tags (list[str] | Unset): Your own tags on the service, in the order you set them with `PUT
                /data/services/{ref}/tags`. A Connect's tags carry over to the service it builds. Example: ['Site 12'].
            radius_user (None | str | Unset): The service's RADIUS user reference, for the RADIUS endpoints such as `GET
                /data/radius/{ref}`. Example: USR123456789011.
            end_user (None | str | Unset): The retail customer you assigned the service to, by its public number, or null.
                Example: 100042.
            end_user_name (None | str | Unset): That end user's name, or null. Example: Acme Pty Ltd.
            end_user_detail (DataServiceEndUserDetailType0 | None | Unset): Present only with `expand=endUser`. It is the
                end user in full, or null when the service has none.
            requested_at (datetime.datetime | None | Unset): When the service was ordered. The list opens newest first on
                this.
            activated_at (datetime.datetime | None | Unset): When the service went live.
            cancelled_at (datetime.datetime | None | Unset): When the service was disconnected.
            booked_change (BookedChangeRefType0 | None | Unset): The change booked on this service or trunk for a later
                date, or null when there is none. `GET /account/booked-changes` lists it in full. `DELETE /account/booked-
                changes/{id}` cancels it.
            updated_at (datetime.datetime | None | Unset): When the service last changed.
     """

    id: str
    href: str
    network: DataServiceNetwork
    status: DataServiceStatus
    speed: DataServiceSpeed
    suspension: DataServiceSuspension
    contract: DataServiceDetailContractType0 | None
    session: DataServiceDetailSessionType0 | None
    service_id: None | str | Unset = UNSET
    suspension_takes_effect: None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 | SuspensionTakesEffectType3Type1 | Unset = UNSET
    technology: None | str | Unset = UNSET
    address: None | str | Unset = UNSET
    location_id: None | str | Unset = UNSET
    poi: DataServicePoiType0 | None | Unset = UNSET
    plan: DataServicePlanType0 | None | Unset = UNSET
    product_sku: None | str | Unset = UNSET
    customer_reference: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    tags: list[str] | Unset = UNSET
    radius_user: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    end_user_name: None | str | Unset = UNSET
    end_user_detail: DataServiceEndUserDetailType0 | None | Unset = UNSET
    requested_at: datetime.datetime | None | Unset = UNSET
    activated_at: datetime.datetime | None | Unset = UNSET
    cancelled_at: datetime.datetime | None | Unset = UNSET
    booked_change: BookedChangeRefType0 | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booked_change_ref_type_0 import BookedChangeRefType0 # noqa: PLC0415
        from ..models.data_service_detail_contract_type_0 import DataServiceDetailContractType0 # noqa: PLC0415
        from ..models.data_service_detail_session_type_0 import DataServiceDetailSessionType0 # noqa: PLC0415
        from ..models.data_service_end_user_detail_type_0 import DataServiceEndUserDetailType0 # noqa: PLC0415
        from ..models.data_service_plan_type_0 import DataServicePlanType0 # noqa: PLC0415
        from ..models.data_service_poi_type_0 import DataServicePoiType0 # noqa: PLC0415
        from ..models.data_service_speed import DataServiceSpeed # noqa: PLC0415
        from ..models.data_service_suspension import DataServiceSuspension # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        id = self.id

        href = self.href

        network: str = self.network

        status: str = self.status

        speed = self.speed.to_dict()

        suspension = self.suspension.to_dict()

        contract: dict[str, Any] | None
        if isinstance(self.contract, DataServiceDetailContractType0):
            contract = self.contract.to_dict()
        else:
            contract = self.contract

        session: dict[str, Any] | None
        if isinstance(self.session, DataServiceDetailSessionType0):
            session = self.session.to_dict()
        else:
            session = self.session

        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        suspension_takes_effect: None | str | Unset
        if isinstance(self.suspension_takes_effect, Unset):
            suspension_takes_effect = UNSET
        elif isinstance(self.suspension_takes_effect, str):
            suspension_takes_effect = self.suspension_takes_effect
        elif isinstance(self.suspension_takes_effect, str):
            suspension_takes_effect = self.suspension_takes_effect
        elif isinstance(self.suspension_takes_effect, str):
            suspension_takes_effect = self.suspension_takes_effect
        else:
            suspension_takes_effect = self.suspension_takes_effect

        technology: None | str | Unset
        if isinstance(self.technology, Unset):
            technology = UNSET
        else:
            technology = self.technology

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        location_id: None | str | Unset
        if isinstance(self.location_id, Unset):
            location_id = UNSET
        else:
            location_id = self.location_id

        poi: dict[str, Any] | None | Unset
        if isinstance(self.poi, Unset):
            poi = UNSET
        elif isinstance(self.poi, DataServicePoiType0):
            poi = self.poi.to_dict()
        else:
            poi = self.poi

        plan: dict[str, Any] | None | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        elif isinstance(self.plan, DataServicePlanType0):
            plan = self.plan.to_dict()
        else:
            plan = self.plan

        product_sku: None | str | Unset
        if isinstance(self.product_sku, Unset):
            product_sku = UNSET
        else:
            product_sku = self.product_sku

        customer_reference: None | str | Unset
        if isinstance(self.customer_reference, Unset):
            customer_reference = UNSET
        else:
            customer_reference = self.customer_reference

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags



        radius_user: None | str | Unset
        if isinstance(self.radius_user, Unset):
            radius_user = UNSET
        else:
            radius_user = self.radius_user

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        end_user_detail: dict[str, Any] | None | Unset
        if isinstance(self.end_user_detail, Unset):
            end_user_detail = UNSET
        elif isinstance(self.end_user_detail, DataServiceEndUserDetailType0):
            end_user_detail = self.end_user_detail.to_dict()
        else:
            end_user_detail = self.end_user_detail

        requested_at: None | str | Unset
        if isinstance(self.requested_at, Unset):
            requested_at = UNSET
        elif isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        activated_at: None | str | Unset
        if isinstance(self.activated_at, Unset):
            activated_at = UNSET
        elif isinstance(self.activated_at, datetime.datetime):
            activated_at = self.activated_at.isoformat()
        else:
            activated_at = self.activated_at

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        booked_change: dict[str, Any] | None | Unset
        if isinstance(self.booked_change, Unset):
            booked_change = UNSET
        elif isinstance(self.booked_change, BookedChangeRefType0):
            booked_change = self.booked_change.to_dict()
        else:
            booked_change = self.booked_change

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "href": href,
            "network": network,
            "status": status,
            "speed": speed,
            "suspension": suspension,
            "contract": contract,
            "session": session,
        })
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if suspension_takes_effect is not UNSET:
            field_dict["suspensionTakesEffect"] = suspension_takes_effect
        if technology is not UNSET:
            field_dict["technology"] = technology
        if address is not UNSET:
            field_dict["address"] = address
        if location_id is not UNSET:
            field_dict["locationId"] = location_id
        if poi is not UNSET:
            field_dict["poi"] = poi
        if plan is not UNSET:
            field_dict["plan"] = plan
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if customer_reference is not UNSET:
            field_dict["customerReference"] = customer_reference
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if tags is not UNSET:
            field_dict["tags"] = tags
        if radius_user is not UNSET:
            field_dict["radiusUser"] = radius_user
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if end_user_detail is not UNSET:
            field_dict["endUserDetail"] = end_user_detail
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if activated_at is not UNSET:
            field_dict["activatedAt"] = activated_at
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if booked_change is not UNSET:
            field_dict["bookedChange"] = booked_change
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booked_change_ref_type_0 import BookedChangeRefType0 # noqa: PLC0415
        from ..models.data_service_detail_contract_type_0 import DataServiceDetailContractType0 # noqa: PLC0415
        from ..models.data_service_detail_session_type_0 import DataServiceDetailSessionType0 # noqa: PLC0415
        from ..models.data_service_end_user_detail_type_0 import DataServiceEndUserDetailType0 # noqa: PLC0415
        from ..models.data_service_plan_type_0 import DataServicePlanType0 # noqa: PLC0415
        from ..models.data_service_poi_type_0 import DataServicePoiType0 # noqa: PLC0415
        from ..models.data_service_speed import DataServiceSpeed # noqa: PLC0415
        from ..models.data_service_suspension import DataServiceSuspension # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        href = d.pop("href")

        network = check_data_service_network(d.pop("network"))




        status = check_data_service_status(d.pop("status"))




        speed = DataServiceSpeed.from_dict(d.pop("speed"))




        suspension = DataServiceSuspension.from_dict(d.pop("suspension"))




        def _parse_contract(data: object) -> DataServiceDetailContractType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                contract_type_0 = DataServiceDetailContractType0.from_dict(data)



                return contract_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceDetailContractType0 | None, data)

        contract = _parse_contract(d.pop("contract"))


        def _parse_session(data: object) -> DataServiceDetailSessionType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                session_type_0 = DataServiceDetailSessionType0.from_dict(data)



                return session_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceDetailSessionType0 | None, data)

        session = _parse_session(d.pop("session"))


        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        def _parse_suspension_takes_effect(data: object) -> None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 | SuspensionTakesEffectType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_suspension_takes_effect_type_1 = check_suspension_takes_effect_type_1(data)



                return componentsschemas_suspension_takes_effect_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_suspension_takes_effect_type_2_type_1 = check_suspension_takes_effect_type_2_type_1(data)



                return componentsschemas_suspension_takes_effect_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_suspension_takes_effect_type_3_type_1 = check_suspension_takes_effect_type_3_type_1(data)



                return componentsschemas_suspension_takes_effect_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 | SuspensionTakesEffectType3Type1 | Unset, data)

        suspension_takes_effect = _parse_suspension_takes_effect(d.pop("suspensionTakesEffect", UNSET))


        def _parse_technology(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        technology = _parse_technology(d.pop("technology", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_id = _parse_location_id(d.pop("locationId", UNSET))


        def _parse_poi(data: object) -> DataServicePoiType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                poi_type_0 = DataServicePoiType0.from_dict(data)



                return poi_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServicePoiType0 | None | Unset, data)

        poi = _parse_poi(d.pop("poi", UNSET))


        def _parse_plan(data: object) -> DataServicePlanType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                plan_type_0 = DataServicePlanType0.from_dict(data)



                return plan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServicePlanType0 | None | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))


        def _parse_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_sku = _parse_product_sku(d.pop("productSku", UNSET))


        def _parse_customer_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_reference = _parse_customer_reference(d.pop("customerReference", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        tags = cast(list[str], d.pop("tags", UNSET))


        def _parse_radius_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        radius_user = _parse_radius_user(d.pop("radiusUser", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        def _parse_end_user_detail(data: object) -> DataServiceEndUserDetailType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                end_user_detail_type_0 = DataServiceEndUserDetailType0.from_dict(data)



                return end_user_detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceEndUserDetailType0 | None | Unset, data)

        end_user_detail = _parse_end_user_detail(d.pop("endUserDetail", UNSET))


        def _parse_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        requested_at = _parse_requested_at(d.pop("requestedAt", UNSET))


        def _parse_activated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activated_at_type_0 = datetime.datetime.fromisoformat(data)



                return activated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        activated_at = _parse_activated_at(d.pop("activatedAt", UNSET))


        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt", UNSET))


        def _parse_booked_change(data: object) -> BookedChangeRefType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_booked_change_ref_type_0 = BookedChangeRefType0.from_dict(data)



                return componentsschemas_booked_change_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BookedChangeRefType0 | None | Unset, data)

        booked_change = _parse_booked_change(d.pop("bookedChange", UNSET))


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


        data_service_detail = cls(
            id=id,
            href=href,
            network=network,
            status=status,
            speed=speed,
            suspension=suspension,
            contract=contract,
            session=session,
            service_id=service_id,
            suspension_takes_effect=suspension_takes_effect,
            technology=technology,
            address=address,
            location_id=location_id,
            poi=poi,
            plan=plan,
            product_sku=product_sku,
            customer_reference=customer_reference,
            external_ref=external_ref,
            metadata=metadata,
            tags=tags,
            radius_user=radius_user,
            end_user=end_user,
            end_user_name=end_user_name,
            end_user_detail=end_user_detail,
            requested_at=requested_at,
            activated_at=activated_at,
            cancelled_at=cancelled_at,
            booked_change=booked_change,
            updated_at=updated_at,
        )


        data_service_detail.additional_properties = d
        return data_service_detail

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
