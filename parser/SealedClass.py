#from lexer.Token import *
#from .Parser import *

from abc import ABC

class Sealed(ABC):
    __permits__ = ()

    def __init_subclass__(cls):
        super().__init_subclass__()
        for base in cls.__bases__:
            permitted = getattr(base, "__permits__", ())
            if permitted and cls.__name__ not in permitted:
                raise TypeError(f"{cls.__name__} darf {base.__name__} nicht erweitern.")