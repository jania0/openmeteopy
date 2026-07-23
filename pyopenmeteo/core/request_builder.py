class RequestBuilder:
    """
    Converts keyword arguments into the flat dict that
    requests will serialise as URL query parameters.

    Rules:
        - None values are dropped entirely
        - Lists/tuples are joined by commas     -> ["a", "b"] becomes "a,b"
        - Booleans become lowercase strings     -> True becomes "true"
        - Everything else is left as is
    """

    def __init__(self, **kwargs):
        self._kwargs = kwargs

    def build(self) -> dict:
        out = {}

        for key, value in self._kwargs.items():
            if value is None:
                continue
            if isinstance(value, (list, tuple)):
                # Filter any Nones that snuck in
                cleaned = [str(v) for v in value if v is not None]
                if cleaned:
                    out[key] = ",".join(cleaned)
            elif isinstance(value, bool):
                out[key] = str(value).lower()
            else:
                out[key] = value

        return out

