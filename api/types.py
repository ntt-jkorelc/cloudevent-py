"""
REFERENCE
https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md#type-system
"""

from typing import (
    Annotated,
    TypeAlias,
)


from pydantic.networks import (
    _BaseUrl,
    UrlConstraints,
)


__all__ = [
    "Binary",
    "Boolean",
    "Integer",
    "String",
    "URI",
    "URIReference",
    "Timestamp",
]


class AbsoluteUri(_BaseUrl):
    # Proper URI-Reference per RFC 3986 Section 4.3.
    ...


class ReferenceUri(_BaseUrl):
    # Proper URI-Reference per RFC 3986 Section 4.1.
    ...

    _constraints = UrlConstraints(allowed_schemes=["/", ""])


def valid_rfc3986_absolute_uri(uri: str) -> bool:
    # Require presence of URI Scheme and URI Authority (host)
    if not uri.scheme or not uri.host:
        raise ValueError(f"Absolute URI must have both scheme and authority: {uri}")
    return uri


def valid_rfc3986_reference_uri(uri: str) -> bool:
    if uri.scheme or uri.host:
        raise ValueError(f"Reference URI must be relative: {uri}")


Binary: TypeAlias = bytes       # TODO: proper Binary (RFC 4648)
Boolean: TypeAlias = bool
Integer: TypeAlias = int
String: TypeAlias = str         # TODO: proper character ranges
Uri: TypeAlias = Annotated[AbsoluteUri, valid_rfc3986_absolute_uri]
UriReference: TypeAlias = Annotated[ReferenceUri, valid_rfc3986_reference_uri]
Timestamp: TypeAlias = str      # TODO: proper Timestamp (RFC 3339)