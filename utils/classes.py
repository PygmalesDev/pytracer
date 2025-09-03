from utils.functions import clamp

class _Vector2Interface:
    def __init__(self, x: int, y: int) -> None:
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
    def __init__(self, x: int, y: int, z: int) -> None:
        self._x = x 
        self._y = y 
        self._z = z 
          
    def __str__(self):
        return f'Vector3[{self._x}, {self._y}, {self._z}]'

    def copy(self):
        return self.__class__(self._x, self._y, self._z)


class Vector3(_Vector3Interface):
    def x(self): return self._x
    def y(self): return self._y 
    def z(self): return self._z
    

    def __iadd__(self, other: _Vector3Interface):
        self._x += other._x
        self._y += other._y 
        self._z += other._z

    def __isub__(self, other: _Vector3Interface):
        self._x -= other._x
        self._y -= other._y 
        self._z -= other._z
    
    def __imul__(self, value):
        if not type(value) in [int, float, bool]:
            raise ValueError(f"Cannot multply Vector3 and {type(value)}")

        self._x *= value
        self._y *= value
        self._z *= value

    def __mul__(self, value):
        vec = self.copy()
        vec.__imul__(value)
        return vec

    def __add__(self, other: _Vector3Interface):
        vec = self.copy()
        vec += other
        return vec

    def __sub__(self, other: _Vector3Interface):
        vec = self.copy()
        vec -= other 
        return vec
    
    def __getitem__(self, index):
        match index:
            case 0 | 'x': return self._x 
            case 1 | 'y': return self._y 
            case 2 | 'z': return self._z
            case _: raise ValueError("Incorrect value provided")


class Point3(_Vector3Interface):
    """
    Alias for Vector3.
    """
    pass 


class Color(_Vector3Interface):
    def __init__(self, r: int, g: int, b: int) -> None:
        super().__init__(r, g, b) 

        for color in ['_x', '_y', '_z']:
            self.__setattr__(color, clamp(getattr(self, color), 0, 255))

    def r(self): return self._x
    def g(self): return self._y 
    def b(self): return self._z

    def as_ansii(self):
        return f'\x1b[38;2;{self._x};{self._y};{self._z}m'

    def __getitem__(self, index):
        match index:
            case 0 | 'r': return self._x 
            case 1 | 'g': return self._y 
            case 2 | 'b': return self._z
            case _: raise ValueError("Incorrect value provided")

