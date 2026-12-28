import math
import random

class Vec3:
    def __init__(self, e0=0.0, e1=0.0, e2=0.0):
        self.e = [float(e0), float(e1), float(e2)]

    def x(self): return self.e[0]
    def y(self): return self.e[1]
    def z(self): return self.e[2]

    # Indexing: allows v[0], v[1], v[2]
    def __getitem__(self, i):
        return self.e[i]
    
    # : allows v[0], v[1], v[2]
    def __setitem__(self, i, value):
        self.e[i] = float(value) 

    # Negation: -v
    def __neg__(self):
        return Vec3(-self.e[0], -self.e[1], -self.e[2])
    
    # Addition: u + v
    def __add__(self, v):
        return Vec3(self.e[0] + v.e[0], self.e[1] + v.e[1], self.e[2] + v.e[2])

    # Subtraction: u - v
    def __sub__(self, v):
        return Vec3(self.e[0] - v.e[0], self.e[1] - v.e[1], self.e[2] - v.e[2])

    # Multiplication: u * v (element-wise) OR v * t (scalar)
    def __mul__(self, other):
        if isinstance(other, Vec3):
            return Vec3(self.e[0] * other.e[0], self.e[1] * other.e[1], self.e[2] * other.e[2])
        return Vec3(self.e[0] * other, self.e[1] * other, self.e[2] * other)

    # Reverse multiplication: t * v
    def __rmul__(self, t):
        return self * t

    # Division: v / t
    def __truediv__(self, t):
        return (1/t) * self

    # In place operators: (+=, *=, /=)
    def __iadd__(self, v):
        self.e[0] += v.e[0]
        self.e[1] += v.e[1]
        self.e[2] += v.e[2]
        return self

    def __imul__(self, t):
        self.e[0] *= t
        self.e[1] *= t
        self.e[2] *= t
        return self

    def __itruediv__(self, t):
        return self.__imul__(1 / t)

    def length(self):
        return math.sqrt(self.length_squared())

    def length_squared(self):
        return self.e[0]**2 + self.e[1]**2 + self.e[2]**2

    def near_zero(self):
        # Return true if the vector is close to zero in all dimensions.
        s = 1e-8
        return (abs(self.e[0]) < s) and (abs(self.e[1]) < s) and (abs(self.e[2]) < s)

    @staticmethod
    def random(min_val=None, max_val=None):
        if min_val is None or max_val is None:
            return Vec3(random.random(), random.random(), random.random())
        return Vec3(
            random.uniform(min_val, max_val),
            random.uniform(min_val, max_val),
            random.uniform(min_val, max_val)
        )

    def __str__(self):
        return f"{self.e[0]} {self.e[1]} {self.e[2]}"

    def __repr__(self):
        return f"Vec3({self.e[0]}, {self.e[1]}, {self.e[2]})"

# Alias
Point3 = Vec3

def dot(u, v):
    return u.e[0] * v.e[0] + u.e[1] * v.e[1] + u.e[2] * v.e[2]
    
def cross(u, v):
    return Vec3(
        u.e[1] * v.e[2] - u.e[2] * v.e[1],
        u.e[2] * v.e[0] - u.e[0] * v.e[2],
        u.e[0] * v.e[1] - u.e[1] * v.e[0]
    )

def unit_vector(v: Vec3) -> Vec3:
    return v / v.length()

def random_in_unit_disk() -> Vec3:
    while True:
        p = Vec3(random.uniform(-1, 1), random.uniform(-1, 1), 0)
        if p.length_squared() < 1:
            return p

def random_unit_vector() -> Vec3:
    while True:
        p = Vec3.random(-1, 1)
        lensq = p.length_squared()
        if 1e-160 < lensq <= 1:
            return p / math.sqrt(lensq)

def random_on_hemisphere(normal: Vec3) -> Vec3:
    # Point P on sphere
    on_unit_sphere = random_unit_vector()
    if dot(on_unit_sphere, normal) > 0.0: # In the same direction as normal
        return on_unit_sphere
    else:
        return -on_unit_sphere

def reflect(v, n):
    # v + 2b where b is -dot(v, normal) * n
    return v - 2 * dot(v, n) * n

def refract(uv, n, etai_over_etat):
    # uv must be a unit vector
    cos_theta = min(dot(-uv, n), 1.0)
    r_out_perp = etai_over_etat * (uv + cos_theta * n)
    r_out_parallel = -math.sqrt(abs(1.0 - r_out_perp.length_squared())) * n
    return r_out_perp + r_out_parallel