"""Exact checks of examples and endpoint algebra, not of the geometric proof."""
from fractions import Fraction as F


def examples():
    # Four unit disks at (+/-a,0), (0,+/-a). Work with a^2.
    for a2, expected in [(F(4, 3), F(5, 3)), (F(121, 100), F(71, 50))]:
        cross_squared = 2 * a2
        same_squared = 4 * a2
        assert cross_squared < 4 < same_squared
        assert (same_squared - 2) / 2 == expected
        print("cross distance squared", cross_squared, "maximum I", expected)


def poly(w):
    return 8 + 3*w - 8*w**2 - 10*w**3 - 4*w**4 - w**5


def endpoints():
    bound = F(11, 15)
    assert (1+bound)**2 > 3
    assert poly(0) == 8 and poly(bound) == F(444364, 759375)
    # Seven distinct evaluations certify this polynomial identity of degree <= 6.
    for j in range(7):
        w = F(j, 6)
        z = 1+w
        left = 6*z**3 - (z*z+2)*(1+z*z)*(1+w*w)
        assert left == w*poly(w)
    assert 4/(1+F(1, 2)) + 1 - 5*F(1, 2) > 0
    print("Endpoint arithmetic and degree-six identity verified.")


if __name__ == "__main__":
    examples()
    endpoints()
