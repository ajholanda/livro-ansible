"""
This file defines an Ansible filter that shortens hostnames.
"""
import re
class FilterModule:
    """Filter class"""
    def filters(self):
        """Map filter names to functions."""
        return {
            'hostname_short': self.hostname_short
        }

    def hostname_short(self, fqdn):
        """Return the first part of the
        fully qualified domain name (fqdn).
        """
        if not isinstance(fqdn, str):
            raise ValueError("fqdn must be a string")

        name = fqdn.removesuffix(".")
        labels = name.split(".")

        if len(labels) < 2 or len(name) > 253:
            raise ValueError("fqdn must have at least two labels and at most 253 characters")

        for label in labels:
            if not 1 <= len(label) <= 63:
                raise ValueError(f"invalid label length: {label!r}")
            if not re.fullmatch(r"[A-Za-z0-9-]+", label):
                raise ValueError(f"invalid character in label: {label!r}")
            if label.startswith("-") or label.endswith("-"):
                raise ValueError(f"label cannot start or end with a hyphen: {label!r}")

        return labels[0]
