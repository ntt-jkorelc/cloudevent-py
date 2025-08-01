from pydantic import (
    BaseModel,
    Field,
)


from cloudevents.types import *


def to_alias(name: str, prefix: str = "") -> str:
    return name.replace("_", "").rstrip("_")


class CloudEvent(BaseModel):
    id: String
    source: URIReference
    spec_version: String
    type_: String
    data_content_type: String | None = None # TODO: validate RFC 2046
    data_schema: URI
    subject: String | None = None
    time: Timestamp | None = None           # TODO: RFC 3339

    def to_json(self, mode: str = "binary"):
        prefix: str = "ce_" if mode.casefold() == "binary" else ""
        
        spec = {
            to_alias(key, prefix): value
            for (key, value) in self.model_dump_json()
        }
        
        return spec