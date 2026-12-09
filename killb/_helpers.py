import os
from pathlib import Path
from typing import Any, Mapping, Optional, Tuple, Union
from urllib.parse import quote, urlencode

FileInput = Union[str, Path, bytes, bytearray, Any]

DEFAULT_FILENAME = "document"


def encode_id(value: str) -> str:
    """URL-encodes a path parameter."""
    return quote(str(value), safe="")


def with_query(endpoint: str, query: Optional[Mapping[str, Any]] = None) -> str:
    """Appends the query parameters that have a value; returns the endpoint unchanged when none do."""
    if not query:
        return endpoint
    params = {key: value for key, value in query.items() if value is not None}
    if not params:
        return endpoint
    return f"{endpoint}?{urlencode(params)}"


def idempotency_headers(idempotency_key: Optional[str]) -> dict:
    """Returns the Idempotency-Key header when a key is given, and no header otherwise."""
    return {"headers": {"Idempotency-Key": idempotency_key}} if idempotency_key else {}


def read_file(file: FileInput, filename: Optional[str] = None) -> Tuple[str, bytes]:
    """
        Reads an upload input into a (filename, content) pair before any request is sent.

        Parameters:
        ----------
        file : str | Path | bytes | binary file
            A path, the content as bytes, or a file opened in binary mode.
        filename : str, optional
            The name sent with the file. Defaults to the path's base name, the open file's name or "document".

        Raises:
        ------
        FileNotFoundError
            When the path does not exist.
        TypeError
            When the input is of another type, or the file is opened in text mode.
    """
    if isinstance(file, (str, Path)):
        path = Path(file)
        if not path.is_file():
            raise FileNotFoundError(f"File not found: {path.name}")
        return filename or path.name, path.read_bytes()
    if isinstance(file, (bytes, bytearray)):
        return filename or DEFAULT_FILENAME, bytes(file)
    if hasattr(file, "read"):
        content = file.read()
        if not isinstance(content, (bytes, bytearray)):
            raise TypeError("Open the file in binary mode ('rb')")
        name = getattr(file, "name", None)
        default = os.path.basename(name) if isinstance(name, str) and name else DEFAULT_FILENAME
        return filename or default, bytes(content)
    raise TypeError("Unsupported file input: use a path, bytes or a file opened in binary mode")
