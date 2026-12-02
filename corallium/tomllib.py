"""Re-export the standard library tomllib."""

import tomllib

TOMLDecodeError = tomllib.TOMLDecodeError

__all__ = ('TOMLDecodeError', 'tomllib')
