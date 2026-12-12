"""Preserve published seller media model names when the API reuses shapes for bulk writes."""

import json
from pathlib import Path
import sys


def shape(value):
    if isinstance(value, dict):
        return {
            key: shape(item) for key, item in value.items()
            if key not in {"description", "example", "title"}
        }
    if isinstance(value, list):
        return [shape(item) for item in value]
    return value


def preserve_seller_media_names(contract):
    schemas = contract.get("components", {}).get("schemas", {})
    if "SellerMediaEdit" not in schemas:
        return

    prefix = "#/components/schemas/"
    edit = schemas["SellerMediaEdit"]
    create = schemas["CreateSellerMediaRequest"]["properties"]
    bulk = schemas["BulkSellerMediaUpdateItem"]["properties"]
    post = schemas["SellerMedia"]["properties"]["postOffer"]["properties"]

    def reuse(schema_name, *sites):
        source, key = sites[0]
        original = source[key]
        for parent, key in sites[1:]:
            if shape(parent[key]) != shape(original):
                raise ValueError(f"{schema_name} no longer describes every seller media use")
        schemas[schema_name] = original
        for parent, key in sites:
            parent[key] = {"$ref": prefix + schema_name}

    request_properties = [create, edit["properties"], bulk]
    link_offers = [fields["linkAdditionOffer"] for fields in request_properties]
    reuse(
        "UpdateSellerMediaRequestLinkAdditionOfferPricingOptionsInner",
        *((offer["properties"]["pricingOptions"], "items") for offer in link_offers),
    )
    reuse(
        "UpdateSellerMediaRequestLinkAdditionOffer",
        *((fields, "linkAdditionOffer") for fields in request_properties),
    )
    reuse(
        "UpdateSellerMediaRequestExtraServicesInner",
        *((fields["extraServices"], "items") for fields in [*request_properties, post]),
    )
    reuse(
        "UpdateSellerMediaRequestPostOfferPricingOptionsInner",
        *((fields["postOffer"]["properties"]["pricingOptions"], "items") for fields in request_properties),
    )
    reuse("UpdateSellerMediaRequestPostOffer", (edit["properties"], "postOffer"), (bulk, "postOffer"))

    # PATCH is the existing consumer of this named API component.
    patch = contract["paths"]["/api/v1/seller/medias/{id}"]["patch"]
    patch["requestBody"]["content"]["application/json"]["schema"]["$ref"] = prefix + "UpdateSellerMediaRequest"
    schemas["UpdateSellerMediaRequest"] = schemas.pop("SellerMediaEdit")


if __name__ == "__main__":
    source, target = map(Path, sys.argv[1:])
    document = json.loads(source.read_text(encoding="utf-8"))
    preserve_seller_media_names(document)
    target.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
