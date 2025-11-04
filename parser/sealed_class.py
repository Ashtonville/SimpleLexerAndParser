from abc import ABC, abstractmethod


class Sealed(ABC):
    """Base class for sealed classes to restrict subclassing."""

    __permits__ = ()

    def __init_subclass__(cls):
        """Control subclassing of sealed classes."""
        super().__init_subclass__()
        for base in cls.__bases__:
            permits = getattr(base, "__permits__", None)
            # enforce only if the base explicitly lists permitted subclass names
            if permits:
                if cls.__name__ not in permits:
                    raise TypeError(
                        f"Cannot subclass {base.__name__} with {cls.__name__}"
                    )

    @abstractmethod
    def accept(self, visitor: object) -> object:
        """Accept a visitor (enforces subclass implementation)."""
        raise NotImplementedError
