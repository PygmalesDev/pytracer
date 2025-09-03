from __future__ import annotations
from utils.functions import clamp

class _Vector2Interface:
    def __init__(self, x: int | float, y: int | float) -> None:
        self._x = x 
        self._y = y 

class Vector2(_Vector2Interface): 
    def x(self): return self._x
    def y(self): return self._y

    def __getitem__(self, index):
        match index:
            case 0 | 'x': return self._x 
            case 1 | 'y': return self._y 
            case _: raise ValueError("Incorrect value provided")

class Pair(Vector2):
    """
    Alias for Vector2.
    """
    pass

class _Vector3Interface:
    def __init__(self, x: int | float, y: int | float, z: int | float) -> None:
        self._x = x 
        self._y = y 
        self._z = z 
          
    def __str__(self):
        return f'Vector3[{self._x}, {self._y}, {self._z}]'

    def copy(self):
        return self.__class__(self._x, self._y, self._z)
    
    def __iadd__(self, other: _Vector3Interface):
        self._x += other._x
        self._y += other._y 
        self._z += other._z
        return self

    def __isub__(self, other: _Vector3Interface):
        self._x -= other._x
        self._y -= other._y 
        self._z -= other._z
        return self

    def __imul__(self, value: int | float):
        self._x *= value
        self._y *= value
        self._z *= value
        return self
    
    def __itruediv__(self, value: int | float):
        self._x /= value
        self._y /= value
        self._z /= value
        return self

    def __mul__(self, value: int | float):
        vec = self.copy()
        vec.__imul__(value)
        return vec
    
    def __rmul__(self, value: int | float):
        return self * value

    def __truediv__(self, value: int | float):
        vec = self.copy()
        vec.__itruediv__(value)
        return vec

    def __add__(self, other: _Vector3Interface):
        vec = self.copy()
        vec += other
        return vec

    def __sub__(self, other: _Vector3Interface):
        vec = self.copy()
        vec -= other 
        return vec

class Vector3(_Vector3Interface):
    def x(self): return self._x
    def y(self): return self._y 
    def z(self): return self._z
     
    def __getitem__(self, index):
        match index:
            case 0 | 'x': return self._x 
            case 1 | 'y': return self._y 
            case 2 | 'z': return self._z
            case _: raise ValueError("Incorrect value provided")
    
    def lenght(self):
        return (self._x**2 + self._y**2 + self._z**2)**0.5
   
    def normalized(self) -> Vector3:
        vec = self.copy()
        return vec / vec.lenght()

    def normalize(self) -> None: 
        self = self.normalized() 

class Point3(Vector3):
    """
    Alias for Vector3.
    """
    pass 

class Color(_Vector3Interface):
    def __init__(self, r: int | float, g: int | float, b: int | float) -> None:
        x = clamp(r, 0, 255) if isinstance(r, int) else int(255 * clamp(r, 0, 1))
        y = clamp(g, 0, 255) if isinstance(g, int) else int(255 * clamp(g, 0, 1))
        z = clamp(b, 0, 255) if isinstance(b, int) else int(255 * clamp(b, 0, 1))
        super().__init__(x, y, z) 
        
    def r(self): return self._x
    def g(self): return self._y 
    def b(self): return self._z
    
    def _clamp_values(self):
        self._x = int(clamp(self._x, 0, 255))
        self._y = int(clamp(self._y, 0, 255))
        self._z = int(clamp(self._z, 0, 255))
        
    def __mul__(self, value: int | float):
        vec = super().__mul__(value)
        vec._clamp_values()
        return vec
            
    def __add__(self, other: _Vector3Interface):
        vec = super().__add__(other)
        vec._clamp_values()
        return vec

    def __str__(self):
        return f'{self._x} {self._y} {self._z}'

    def as_ansii(self):
        return f'\x1b[38;2;{self._x};{self._y};{self._z}m'

    def __getitem__(self, index):
        match index:
            case 0 | 'r': return self._x 
            case 1 | 'g': return self._y 
            case 2 | 'b': return self._z
            case _: raise ValueError("Incorrect value provided")

class Ray3:
    def __init__(self, origin: Point3, direction: Vector3):
        self._origin = origin
        self._direction = direction
    
    def origin(self): return self._origin
    def direction(self): return self._direction

    def at(self, t: int | float):
        return self._origin + self._direction * t
