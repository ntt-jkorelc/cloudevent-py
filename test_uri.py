from pydantic import ValidationError

from api.types import (
    Uri,
    UriReference,
)


uri = Uri(url="https://www.example.com/path/to/resource")
print(uri)

try:
    uri = Uri(url="/path/to/resource")
    print(uri)
except ValidationError as error:
    print(error)


uri = UriReference(url="/path/to/resource")
print(uri)
