from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_order_create_end_user_type_type_1 import check_data_order_create_end_user_type_type_1
from ..models.data_order_create_end_user_type_type_1 import DataOrderCreateEndUserTypeType1
from ..models.data_order_create_end_user_type_type_2_type_1 import check_data_order_create_end_user_type_type_2_type_1
from ..models.data_order_create_end_user_type_type_2_type_1 import DataOrderCreateEndUserTypeType2Type1
from ..models.data_order_create_end_user_type_type_3_type_1 import check_data_order_create_end_user_type_type_3_type_1
from ..models.data_order_create_end_user_type_type_3_type_1 import DataOrderCreateEndUserTypeType3Type1
from ..models.data_order_create_install import check_data_order_create_install
from ..models.data_order_create_install import DataOrderCreateInstall
from ..models.data_order_create_ipv_4_type_type_1 import check_data_order_create_ipv_4_type_type_1
from ..models.data_order_create_ipv_4_type_type_1 import DataOrderCreateIpv4TypeType1
from ..models.data_order_create_ipv_4_type_type_2_type_1 import check_data_order_create_ipv_4_type_type_2_type_1
from ..models.data_order_create_ipv_4_type_type_2_type_1 import DataOrderCreateIpv4TypeType2Type1
from ..models.data_order_create_ipv_4_type_type_3_type_1 import check_data_order_create_ipv_4_type_type_3_type_1
from ..models.data_order_create_ipv_4_type_type_3_type_1 import DataOrderCreateIpv4TypeType3Type1
from ..models.data_order_create_ntd_type_type_1 import check_data_order_create_ntd_type_type_1
from ..models.data_order_create_ntd_type_type_1 import DataOrderCreateNtdTypeType1
from ..models.data_order_create_ntd_type_type_2_type_1 import check_data_order_create_ntd_type_type_2_type_1
from ..models.data_order_create_ntd_type_type_2_type_1 import DataOrderCreateNtdTypeType2Type1
from ..models.data_order_create_ntd_type_type_3_type_1 import check_data_order_create_ntd_type_type_3_type_1
from ..models.data_order_create_ntd_type_type_3_type_1 import DataOrderCreateNtdTypeType3Type1
from ..models.data_order_create_routed_prefixes_item import check_data_order_create_routed_prefixes_item
from ..models.data_order_create_routed_prefixes_item import DataOrderCreateRoutedPrefixesItem
from ..models.data_order_create_transfer_type_type_1 import check_data_order_create_transfer_type_type_1
from ..models.data_order_create_transfer_type_type_1 import DataOrderCreateTransferTypeType1
from ..models.data_order_create_transfer_type_type_2_type_1 import check_data_order_create_transfer_type_type_2_type_1
from ..models.data_order_create_transfer_type_type_2_type_1 import DataOrderCreateTransferTypeType2Type1
from ..models.data_order_create_transfer_type_type_3_type_1 import check_data_order_create_transfer_type_type_3_type_1
from ..models.data_order_create_transfer_type_type_3_type_1 import DataOrderCreateTransferTypeType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.data_order_create_addons_type_0_item import DataOrderCreateAddonsType0Item
  from ..models.data_order_create_new_end_user import DataOrderCreateNewEndUser
  from ..models.metadata import Metadata
  from ..models.transfer_authority import TransferAuthority





T = TypeVar("T", bound="DataOrderCreate")



@_attrs_define
class DataOrderCreate:
    """ A Connect order for any data network. Take each value from the Service Qualification for the location, from `GET
    /data/sq/{locId}`.

        Attributes:
            loc_id (str): The premises. It is an NBN Location ID (LOC…) or an Opticomm Property ID (OPC…). The location
                decides which network and product the order is placed as. Example: LOC000079427928.
            bandwidth_product_sku (str): One of the `availablePlans` SKUs from the Service Qualification. Example: NBN-BW-
                TC4-L3-100_20-FTP.
            order_reference (str): Your own reference for the order. Sending the same reference again returns the order it
                already placed rather than placing a second one. Example: ACME-1042.
            informed_consent (bool): Confirms the End User has given Informed Consent for the order.
            tags (list[str] | Unset): Your own tags on the order. They carry over to the service the order builds. See `PUT
                /data/services/{ref}/tags`. We trim each tag. A tag can be at most 255 characters, and tags match ignoring case.
                You can send at most 20. We check them before anything is sent to the carrier. A retry under the same
                `orderReference` keeps the tags the order was placed with. Example: ['Site 12'].
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
            resource_id (str | Unset): Optional. One of the `resources` from the Service Qualification. It is the NTD or OTD
                port, or the copper pair, the service runs on.
                Leave it out and we choose. We take the next free port on an installed NTD. On copper we take the one spare
                pair, or a new line where there is none. Where no NTD is installed, the order waits for an appointment
                (`order.appointmentRequired`). Where every port is in use, the order waits for you to choose a new NTD or a port
                to take over (`order.ntdFull`). We never order a second NTD unasked. Required on copper with more than one spare
                pair. Example: 1-UNI-D2.
            appointment_id (str | Unset): Optional. An appointment you reserved for this location, for an order that needs a
                technician. Without one, such an order waits for it (see `order.appointmentRequired`). Example: APT000000000000.
            preferred_appointment_date (datetime.date | Unset): Optional. The first day you would like a technician, if the
                order needs one. It is today or later, in your account's time zone, or the one you sent in `CN-Time-Zone`. The
                order's timeslots read (`GET /data/orders/{orderId}/timeslots`) starts here. Example: 2026-11-09.
            pots_interconnect (str | Unset): Copper only. The Full National Number (FNN) or Unconditioned Local Loop (ULL)
                of the phone service being transitioned. Required for an Active Service Class 12 pair. Do not send it otherwise.
                Example: 0755512345.
            priority_assist (bool | Unset): Optional. We send it to the carrier as its priority assist flag. We accept
                `true` only for an `endUser` on our Priority Assistance register. With no `endUser`, we accept it for your own
                account or your own end user, which we make when you register yourself, and never for another end user's.
                Otherwise we refuse the order with a 422 on `priorityAssist` before anything is drafted. A `newEndUser` is never
                on the register. Default: False.
            end_user (None | str | Unset): Optional. The end user the service is for, by its public number. The service, its
                charges and its usage are then theirs, as for an order placed in the portal for them. It must be one of your end
                users and not archived. Any other number is a 422 and we place no order. Example: 100042.
            occupancy_document_id (UUID | Unset): Required for an NBN Connect Outstanding, and for nothing else: the `id` of
                a proof of occupancy you uploaded with `POST /data/occupancy-documents`. An order without one is a 422, unless
                it retries an `orderReference` that already keeps its document. Send it instead of the old service's id. It is
                evidence that the end user occupies the premises. We keep it with the order, and one order uses each document. A
                retry with the same `orderReference` may name it again. A retry after a call that stopped before the order was
                sent keeps it with the order before sending the order, unless the order already keeps one. Do not send it with
                `serviceRef`. Another account's document, or one another order used, is a 422. So is an order that would connect
                before the document's `occupancyDate`: we take the day from `preferredAppointmentDate`, else your booked
                appointment, else today.
            occupancy_confirmed (bool | Unset): Required with `occupancyDocumentId`, and must be true: you confirm that the
                name and address on the document match this order.
            bundle_id (UUID | Unset): Optional. An open bundle to add the order to. The order goes in as a draft, and we
                place it when the bundle is submitted. A bundle that has been submitted, or is not yours, is a 422. A bundle
                already holds 200 draft orders at most. Past that it is a 422 with code `bundle_draft_limit`, and we make no
                draft.
            new_end_user (DataOrderCreateNewEndUser | Unset): Optional. A new end user to make and order for in this one
                call. Send it instead of `endUser`, never both. It takes the same fields and rules as creating an end user. We
                check both parts before we make anything. If we refuse the order, we do not keep the end user, and the answer is
                the order's 422. The end user's welcome email goes only once we accept the order. A retry with the same
                Idempotency-Key returns the same end user and order. The response's `endUser` is the new end user's number.
            end_user_type (DataOrderCreateEndUserTypeType1 | DataOrderCreateEndUserTypeType2Type1 |
                DataOrderCreateEndUserTypeType3Type1 | None | Unset): Optional. What we tell the carrier the premises is. Left
                out, it is taken from the end user's own type, as the portal does.
            addons (list[DataOrderCreateAddonsType0Item] | None | Unset): Optional. The add-on products to sell with the
                service, each with a quantity. You can send only the add-ons the portal offers for the chosen plan. Any other is
                a 422. Left out, the order carries the plan's default add-ons, as the portal ticks them. An empty list carries
                none. Each starts billing when the carrier accepts the order.
            restoration_sla_sku (None | str | Unset): Optional, NBN only. The restoration SLA. It must be one the chosen
                plan allows at this location. The standard SLA applies when you leave it out. We refuse it on an Opticomm order.
                Example: NBN-RSLA-STANDARD.
            static_ip (bool | Unset): Optional. A static IPv4 address. A monthly charge applies. The same as `ipv4Type:
                static`. Default: False.
            ipv_4_type (DataOrderCreateIpv4TypeType1 | DataOrderCreateIpv4TypeType2Type1 | DataOrderCreateIpv4TypeType3Type1
                | None | Unset): Optional. The IPv4 address type on our network. `cgnat` is a shared address behind carrier-
                grade NAT, so nothing can connect in. It is free, and what you get when you send neither this nor `staticIp`.
                `dynamic` is a public address of its own that can change when the session reconnects. It is free, but we approve
                it first: the service is built on CGNAT and changes once we do. `static` is a public address that stays, with a
                monthly charge. With `staticIp`, the two must agree. Example: cgnat.
            routed_prefixes (list[DataOrderCreateRoutedPrefixesItem] | Unset): Optional. Routed IPv4 blocks, by prefix
                length: `32` for a single address, or `30`, `29`, `28` or `27`. They are routed to the static address, so send
                `staticIp: true` with them. They are added once the service is live, and a monthly charge applies to each from
                then. Up to 64 addresses in all, counting every address in each block (refused with
                `routed_prefix_limit_reached`). 16 or more need `routedPrefixJustification` (refused with
                `routed_prefix_justification_required`) and wait for our approval once the service is live. Refused with
                `routed_prefix_not_offered` where the carrier holds the address. Example: [29].
            routed_prefix_justification (None | str | Unset): What the routed IPv4 is for. Needed where `routedPrefixes`
                comes to 16 or more addresses.
            ipv6 (bool | Unset): Optional. IPv6, with a framed /64 and a delegated prefix. It is free, and on unless you
                turn it off. Default: True.
            install (DataOrderCreateInstall | Unset): Optional. How the service reaches the premises.

                - `existing` is a port or pair already there. Name it in `resourceId`, or we choose.
                - `new` is a new NTD, OTD or copper pair, where the Service Qualification offers a new install.
                - `additional` is another NTD, OTD or pair beside the ones in use, where the Service Qualification offers an
                additional install.
                - `fibreUplift` is NBN only. It is a Fibre Uplift, where the Service Qualification says `upliftAvailable`. nbn
                replaces the premises' copper access (FTTN, FTTB or FTTC) with fibre, on a new NTD. A 12-month term applies.

                A `new` or `additional` install takes no `resourceId`. It needs a
                technician appointment, on NBN and Opticomm alike. Without an
                `appointmentId` the order waits for one (`order.appointmentRequired`).
                It is a 422 where the location does not offer it.

                A `fibreUplift` takes no `resourceId`, `transferType` or `serviceRef`.
                You order it on an uplift plan, which is a `bandwidthProductSku` ending
                `-UPL`. Any other plan is a 422. An uplift plan on any other order is
                a 422 too. We read nbn's own uplift qualification
                (`GET /nbn/service_qualification/fibre_uplift`) again before we draft
                the order. A location it no longer offers is a 422. A technician
                installs the NTD. Without an `appointmentId` the order waits for one
                (`order.appointmentRequired`). The timeslots from
                `GET /data/orders/{orderId}/timeslots` are the uplift's own. Reserve
                one with `alternativeTechnology` `Fibre` on
                `POST /nbn/appointments/reserve`.
                 Default: 'existing'.
            ntd_type (DataOrderCreateNtdTypeType1 | DataOrderCreateNtdTypeType2Type1 | DataOrderCreateNtdTypeType3Type1 |
                None | Unset): Optional. NBN fibre only. The type of the new NTD nbn installs, with `install` `new`,
                `additional` or `fibreUplift`. Leave it out for nbn's default. Anywhere else it is a 422. A 4-port NTD adds a
                once-off charge when the order completes, unless the premises' existing NTDs already carry two or more services.
                Example: 4_PORT.
            transfer_type (DataOrderCreateTransferTypeType1 | DataOrderCreateTransferTypeType2Type1 |
                DataOrderCreateTransferTypeType3Type1 | None | Unset): Optional. Takes over a service another provider has at
                the premises, in this one call. On NBN, send it as the NBN order routes take it, with `serviceRef` and
                `customerAuthorityDate`. On Opticomm, send `Service Transfer` or `Service Transfer Reversal` with
                `customerAuthorityDate` and no `serviceRef`. Every one needs `transferInformationGiven` and `transferAuthority`.
                A `Service Transfer Reversal` is sent only for a transfer whose dispute is `invalid`; `POST /data/transfer-
                disputes/{disputeId}/reversal` places one for you, and needs `transferAuthority` alone.
            service_ref (None | str | Unset): The AVC of the service being taken over. For an NBN transfer only. Example:
                AVC000012345678.
            customer_authority_date (datetime.date | None | Unset): The day the end user authorised the transfer. Required
                with `transferType`. It is today or earlier, in your account's time zone, or the one you sent in `CN-Time-Zone`.
                Example: 2026-11-20.
            transfer_information_given (bool | None | Unset): Must be `true` with `transferType`: you have given the end
                customer the information about the transfer that the industry codes require. On every network: the request is
                checked first; their service may be interrupted or change; their current provider may charge them; what happens
                when the last occupant's service is still at the address, and the proofs of occupancy accepted; how long it
                takes, and how they will know it is done; and who to contact. On NBN also: their service continues until it
                moves; a phone service on it is cancelled, and its numbers may be quarantined; open faults are closed; whether
                anyone needs access to the premises; no battery backup is offered; and not to have an older service disconnected
                until the NBN service works. We keep our wording of it with the order. Example: True.
            transfer_authority (TransferAuthority | Unset): Who authorised a transfer, and how you checked them. The
                Telecommunications Consumer Protections Code has this record kept for at least two years, so we keep it with the
                order. It is never sent to the carrier. Do not send ID document numbers.
     """

    loc_id: str
    bandwidth_product_sku: str
    order_reference: str
    informed_consent: bool
    tags: list[str] | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    resource_id: str | Unset = UNSET
    appointment_id: str | Unset = UNSET
    preferred_appointment_date: datetime.date | Unset = UNSET
    pots_interconnect: str | Unset = UNSET
    priority_assist: bool | Unset = False
    end_user: None | str | Unset = UNSET
    occupancy_document_id: UUID | Unset = UNSET
    occupancy_confirmed: bool | Unset = UNSET
    bundle_id: UUID | Unset = UNSET
    new_end_user: DataOrderCreateNewEndUser | Unset = UNSET
    end_user_type: DataOrderCreateEndUserTypeType1 | DataOrderCreateEndUserTypeType2Type1 | DataOrderCreateEndUserTypeType3Type1 | None | Unset = UNSET
    addons: list[DataOrderCreateAddonsType0Item] | None | Unset = UNSET
    restoration_sla_sku: None | str | Unset = UNSET
    static_ip: bool | Unset = False
    ipv_4_type: DataOrderCreateIpv4TypeType1 | DataOrderCreateIpv4TypeType2Type1 | DataOrderCreateIpv4TypeType3Type1 | None | Unset = UNSET
    routed_prefixes: list[DataOrderCreateRoutedPrefixesItem] | Unset = UNSET
    routed_prefix_justification: None | str | Unset = UNSET
    ipv6: bool | Unset = True
    install: DataOrderCreateInstall | Unset = 'existing'
    ntd_type: DataOrderCreateNtdTypeType1 | DataOrderCreateNtdTypeType2Type1 | DataOrderCreateNtdTypeType3Type1 | None | Unset = UNSET
    transfer_type: DataOrderCreateTransferTypeType1 | DataOrderCreateTransferTypeType2Type1 | DataOrderCreateTransferTypeType3Type1 | None | Unset = UNSET
    service_ref: None | str | Unset = UNSET
    customer_authority_date: datetime.date | None | Unset = UNSET
    transfer_information_given: bool | None | Unset = UNSET
    transfer_authority: TransferAuthority | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_order_create_addons_type_0_item import DataOrderCreateAddonsType0Item # noqa: PLC0415
        from ..models.data_order_create_new_end_user import DataOrderCreateNewEndUser # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        loc_id = self.loc_id

        bandwidth_product_sku = self.bandwidth_product_sku

        order_reference = self.order_reference

        informed_consent = self.informed_consent

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags



        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        resource_id = self.resource_id

        appointment_id = self.appointment_id

        preferred_appointment_date: str | Unset = UNSET
        if not isinstance(self.preferred_appointment_date, Unset):
            preferred_appointment_date = self.preferred_appointment_date.isoformat()

        pots_interconnect = self.pots_interconnect

        priority_assist = self.priority_assist

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        occupancy_document_id: str | Unset = UNSET
        if not isinstance(self.occupancy_document_id, Unset):
            occupancy_document_id = str(self.occupancy_document_id)

        occupancy_confirmed = self.occupancy_confirmed

        bundle_id: str | Unset = UNSET
        if not isinstance(self.bundle_id, Unset):
            bundle_id = str(self.bundle_id)

        new_end_user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.new_end_user, Unset):
            new_end_user = self.new_end_user.to_dict()

        end_user_type: None | str | Unset
        if isinstance(self.end_user_type, Unset):
            end_user_type = UNSET
        elif isinstance(self.end_user_type, str):
            end_user_type = self.end_user_type
        elif isinstance(self.end_user_type, str):
            end_user_type = self.end_user_type
        elif isinstance(self.end_user_type, str):
            end_user_type = self.end_user_type
        else:
            end_user_type = self.end_user_type

        addons: list[dict[str, Any]] | None | Unset
        if isinstance(self.addons, Unset):
            addons = UNSET
        elif isinstance(self.addons, list):
            addons = []
            for addons_type_0_item_data in self.addons:
                addons_type_0_item = addons_type_0_item_data.to_dict()
                addons.append(addons_type_0_item)


        else:
            addons = self.addons

        restoration_sla_sku: None | str | Unset
        if isinstance(self.restoration_sla_sku, Unset):
            restoration_sla_sku = UNSET
        else:
            restoration_sla_sku = self.restoration_sla_sku

        static_ip = self.static_ip

        ipv_4_type: None | str | Unset
        if isinstance(self.ipv_4_type, Unset):
            ipv_4_type = UNSET
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        else:
            ipv_4_type = self.ipv_4_type

        routed_prefixes: list[int] | Unset = UNSET
        if not isinstance(self.routed_prefixes, Unset):
            routed_prefixes = []
            for routed_prefixes_item_data in self.routed_prefixes:
                routed_prefixes_item: int = routed_prefixes_item_data
                routed_prefixes.append(routed_prefixes_item)



        routed_prefix_justification: None | str | Unset
        if isinstance(self.routed_prefix_justification, Unset):
            routed_prefix_justification = UNSET
        else:
            routed_prefix_justification = self.routed_prefix_justification

        ipv6 = self.ipv6

        install: str | Unset = UNSET
        if not isinstance(self.install, Unset):
            install = self.install


        ntd_type: None | str | Unset
        if isinstance(self.ntd_type, Unset):
            ntd_type = UNSET
        elif isinstance(self.ntd_type, str):
            ntd_type = self.ntd_type
        elif isinstance(self.ntd_type, str):
            ntd_type = self.ntd_type
        elif isinstance(self.ntd_type, str):
            ntd_type = self.ntd_type
        else:
            ntd_type = self.ntd_type

        transfer_type: None | str | Unset
        if isinstance(self.transfer_type, Unset):
            transfer_type = UNSET
        elif isinstance(self.transfer_type, str):
            transfer_type = self.transfer_type
        elif isinstance(self.transfer_type, str):
            transfer_type = self.transfer_type
        elif isinstance(self.transfer_type, str):
            transfer_type = self.transfer_type
        else:
            transfer_type = self.transfer_type

        service_ref: None | str | Unset
        if isinstance(self.service_ref, Unset):
            service_ref = UNSET
        else:
            service_ref = self.service_ref

        customer_authority_date: None | str | Unset
        if isinstance(self.customer_authority_date, Unset):
            customer_authority_date = UNSET
        elif isinstance(self.customer_authority_date, datetime.date):
            customer_authority_date = self.customer_authority_date.isoformat()
        else:
            customer_authority_date = self.customer_authority_date

        transfer_information_given: bool | None | Unset
        if isinstance(self.transfer_information_given, Unset):
            transfer_information_given = UNSET
        else:
            transfer_information_given = self.transfer_information_given

        transfer_authority: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer_authority, Unset):
            transfer_authority = self.transfer_authority.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locId": loc_id,
            "bandwidthProductSku": bandwidth_product_sku,
            "orderReference": order_reference,
            "informedConsent": informed_consent,
        })
        if tags is not UNSET:
            field_dict["tags"] = tags
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if resource_id is not UNSET:
            field_dict["resourceId"] = resource_id
        if appointment_id is not UNSET:
            field_dict["appointmentId"] = appointment_id
        if preferred_appointment_date is not UNSET:
            field_dict["preferredAppointmentDate"] = preferred_appointment_date
        if pots_interconnect is not UNSET:
            field_dict["potsInterconnect"] = pots_interconnect
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if occupancy_document_id is not UNSET:
            field_dict["occupancyDocumentId"] = occupancy_document_id
        if occupancy_confirmed is not UNSET:
            field_dict["occupancyConfirmed"] = occupancy_confirmed
        if bundle_id is not UNSET:
            field_dict["bundleId"] = bundle_id
        if new_end_user is not UNSET:
            field_dict["newEndUser"] = new_end_user
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if addons is not UNSET:
            field_dict["addons"] = addons
        if restoration_sla_sku is not UNSET:
            field_dict["restorationSlaSku"] = restoration_sla_sku
        if static_ip is not UNSET:
            field_dict["staticIp"] = static_ip
        if ipv_4_type is not UNSET:
            field_dict["ipv4Type"] = ipv_4_type
        if routed_prefixes is not UNSET:
            field_dict["routedPrefixes"] = routed_prefixes
        if routed_prefix_justification is not UNSET:
            field_dict["routedPrefixJustification"] = routed_prefix_justification
        if ipv6 is not UNSET:
            field_dict["ipv6"] = ipv6
        if install is not UNSET:
            field_dict["install"] = install
        if ntd_type is not UNSET:
            field_dict["ntdType"] = ntd_type
        if transfer_type is not UNSET:
            field_dict["transferType"] = transfer_type
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if customer_authority_date is not UNSET:
            field_dict["customerAuthorityDate"] = customer_authority_date
        if transfer_information_given is not UNSET:
            field_dict["transferInformationGiven"] = transfer_information_given
        if transfer_authority is not UNSET:
            field_dict["transferAuthority"] = transfer_authority

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_order_create_addons_type_0_item import DataOrderCreateAddonsType0Item # noqa: PLC0415
        from ..models.data_order_create_new_end_user import DataOrderCreateNewEndUser # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        d = dict(src_dict)
        loc_id = d.pop("locId")

        bandwidth_product_sku = d.pop("bandwidthProductSku")

        order_reference = d.pop("orderReference")

        informed_consent = d.pop("informedConsent")

        tags = cast(list[str], d.pop("tags", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        resource_id = d.pop("resourceId", UNSET)

        appointment_id = d.pop("appointmentId", UNSET)

        _preferred_appointment_date = d.pop("preferredAppointmentDate", UNSET)
        preferred_appointment_date: datetime.date | Unset
        if isinstance(_preferred_appointment_date,  Unset):
            preferred_appointment_date = UNSET
        else:
            preferred_appointment_date = datetime.date.fromisoformat(_preferred_appointment_date)




        pots_interconnect = d.pop("potsInterconnect", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        _occupancy_document_id = d.pop("occupancyDocumentId", UNSET)
        occupancy_document_id: UUID | Unset
        if isinstance(_occupancy_document_id,  Unset):
            occupancy_document_id = UNSET
        else:
            occupancy_document_id = UUID(_occupancy_document_id)




        occupancy_confirmed = d.pop("occupancyConfirmed", UNSET)

        _bundle_id = d.pop("bundleId", UNSET)
        bundle_id: UUID | Unset
        if isinstance(_bundle_id,  Unset):
            bundle_id = UNSET
        else:
            bundle_id = UUID(_bundle_id)




        _new_end_user = d.pop("newEndUser", UNSET)
        new_end_user: DataOrderCreateNewEndUser | Unset
        if isinstance(_new_end_user,  Unset):
            new_end_user = UNSET
        else:
            new_end_user = DataOrderCreateNewEndUser.from_dict(_new_end_user)




        def _parse_end_user_type(data: object) -> DataOrderCreateEndUserTypeType1 | DataOrderCreateEndUserTypeType2Type1 | DataOrderCreateEndUserTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_user_type_type_1 = check_data_order_create_end_user_type_type_1(data)



                return end_user_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_user_type_type_2_type_1 = check_data_order_create_end_user_type_type_2_type_1(data)



                return end_user_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_user_type_type_3_type_1 = check_data_order_create_end_user_type_type_3_type_1(data)



                return end_user_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderCreateEndUserTypeType1 | DataOrderCreateEndUserTypeType2Type1 | DataOrderCreateEndUserTypeType3Type1 | None | Unset, data)

        end_user_type = _parse_end_user_type(d.pop("endUserType", UNSET))


        def _parse_addons(data: object) -> list[DataOrderCreateAddonsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                addons_type_0 = []
                _addons_type_0 = data
                for addons_type_0_item_data in (_addons_type_0):
                    addons_type_0_item = DataOrderCreateAddonsType0Item.from_dict(addons_type_0_item_data)



                    addons_type_0.append(addons_type_0_item)

                return addons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DataOrderCreateAddonsType0Item] | None | Unset, data)

        addons = _parse_addons(d.pop("addons", UNSET))


        def _parse_restoration_sla_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        restoration_sla_sku = _parse_restoration_sla_sku(d.pop("restorationSlaSku", UNSET))


        static_ip = d.pop("staticIp", UNSET)

        def _parse_ipv_4_type(data: object) -> DataOrderCreateIpv4TypeType1 | DataOrderCreateIpv4TypeType2Type1 | DataOrderCreateIpv4TypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_1 = check_data_order_create_ipv_4_type_type_1(data)



                return ipv_4_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_2_type_1 = check_data_order_create_ipv_4_type_type_2_type_1(data)



                return ipv_4_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_3_type_1 = check_data_order_create_ipv_4_type_type_3_type_1(data)



                return ipv_4_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderCreateIpv4TypeType1 | DataOrderCreateIpv4TypeType2Type1 | DataOrderCreateIpv4TypeType3Type1 | None | Unset, data)

        ipv_4_type = _parse_ipv_4_type(d.pop("ipv4Type", UNSET))


        _routed_prefixes = d.pop("routedPrefixes", UNSET)
        routed_prefixes: list[DataOrderCreateRoutedPrefixesItem] | Unset = UNSET
        if _routed_prefixes is not UNSET:
            routed_prefixes = []
            for routed_prefixes_item_data in _routed_prefixes:
                routed_prefixes_item = check_data_order_create_routed_prefixes_item(routed_prefixes_item_data)



                routed_prefixes.append(routed_prefixes_item)


        def _parse_routed_prefix_justification(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        routed_prefix_justification = _parse_routed_prefix_justification(d.pop("routedPrefixJustification", UNSET))


        ipv6 = d.pop("ipv6", UNSET)

        _install = d.pop("install", UNSET)
        install: DataOrderCreateInstall | Unset
        if isinstance(_install,  Unset):
            install = UNSET
        else:
            install = check_data_order_create_install(_install)




        def _parse_ntd_type(data: object) -> DataOrderCreateNtdTypeType1 | DataOrderCreateNtdTypeType2Type1 | DataOrderCreateNtdTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ntd_type_type_1 = check_data_order_create_ntd_type_type_1(data)



                return ntd_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ntd_type_type_2_type_1 = check_data_order_create_ntd_type_type_2_type_1(data)



                return ntd_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ntd_type_type_3_type_1 = check_data_order_create_ntd_type_type_3_type_1(data)



                return ntd_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderCreateNtdTypeType1 | DataOrderCreateNtdTypeType2Type1 | DataOrderCreateNtdTypeType3Type1 | None | Unset, data)

        ntd_type = _parse_ntd_type(d.pop("ntdType", UNSET))


        def _parse_transfer_type(data: object) -> DataOrderCreateTransferTypeType1 | DataOrderCreateTransferTypeType2Type1 | DataOrderCreateTransferTypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transfer_type_type_1 = check_data_order_create_transfer_type_type_1(data)



                return transfer_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transfer_type_type_2_type_1 = check_data_order_create_transfer_type_type_2_type_1(data)



                return transfer_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                transfer_type_type_3_type_1 = check_data_order_create_transfer_type_type_3_type_1(data)



                return transfer_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataOrderCreateTransferTypeType1 | DataOrderCreateTransferTypeType2Type1 | DataOrderCreateTransferTypeType3Type1 | None | Unset, data)

        transfer_type = _parse_transfer_type(d.pop("transferType", UNSET))


        def _parse_service_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_ref = _parse_service_ref(d.pop("serviceRef", UNSET))


        def _parse_customer_authority_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_authority_date_type_0 = datetime.date.fromisoformat(data)



                return customer_authority_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        customer_authority_date = _parse_customer_authority_date(d.pop("customerAuthorityDate", UNSET))


        def _parse_transfer_information_given(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        transfer_information_given = _parse_transfer_information_given(d.pop("transferInformationGiven", UNSET))


        _transfer_authority = d.pop("transferAuthority", UNSET)
        transfer_authority: TransferAuthority | Unset
        if isinstance(_transfer_authority,  Unset):
            transfer_authority = UNSET
        else:
            transfer_authority = TransferAuthority.from_dict(_transfer_authority)




        data_order_create = cls(
            loc_id=loc_id,
            bandwidth_product_sku=bandwidth_product_sku,
            order_reference=order_reference,
            informed_consent=informed_consent,
            tags=tags,
            external_ref=external_ref,
            metadata=metadata,
            resource_id=resource_id,
            appointment_id=appointment_id,
            preferred_appointment_date=preferred_appointment_date,
            pots_interconnect=pots_interconnect,
            priority_assist=priority_assist,
            end_user=end_user,
            occupancy_document_id=occupancy_document_id,
            occupancy_confirmed=occupancy_confirmed,
            bundle_id=bundle_id,
            new_end_user=new_end_user,
            end_user_type=end_user_type,
            addons=addons,
            restoration_sla_sku=restoration_sla_sku,
            static_ip=static_ip,
            ipv_4_type=ipv_4_type,
            routed_prefixes=routed_prefixes,
            routed_prefix_justification=routed_prefix_justification,
            ipv6=ipv6,
            install=install,
            ntd_type=ntd_type,
            transfer_type=transfer_type,
            service_ref=service_ref,
            customer_authority_date=customer_authority_date,
            transfer_information_given=transfer_information_given,
            transfer_authority=transfer_authority,
        )


        data_order_create.additional_properties = d
        return data_order_create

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
