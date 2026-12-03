"""Exact certificates for the first positive post-origin peaks of two pore arrays.

Run with Python 3, without third-party packages. The computed quantity is S2/phi.
All checks use integer or rational arithmetic, including the printed enclosures.
"""

from fractions import Fraction as F
from itertools import product
from math import isqrt


def require(condition, statement):
    if not condition:
        raise AssertionError(statement)


def overlap(u):
    """Common volume of two unit balls, divided by the volume of one."""
    if u >= 2:
        return F(0)
    return (4 + u) * (2 - u) ** 2 / 16


def tail(u):
    """Integral of t * overlap(t) from u to 2, for 0 <= u <= 2."""
    return F(2, 5) - u**2 / 2 + u**3 / 4 - u**5 / 80


def rising_sign(s, u):
    """Sign polynomial of the shell derivative at r=s-u, 0 <= u < 2."""
    return -4 * u**3 + (5 * s - 16) * u**2 + (20 * s - 8) * u - 8


def check_algebra(s):
    # The signed numerator of the derivative on the rising side is
    # (s-u) u overlap(u) - tail(u). This and the expression below are
    # polynomials of degree at most 5; six distinct rational points suffice.
    for k in range(6):
        u = F(2 * k, 5)
        direct = (s - u) * u * overlap(u) - tail(u)
        factored = (2 - u)**2 * rising_sign(s, u) / 80
        require(direct == factored, "incorrect derivative factorization")
        require(80 * tail(u) == (2 - u)**3 * (u**2 + 6*u + 4),
                "incorrect integral factorization")
    require(5*s - 16 >= 0 and (20*s - 8) - 12*2**2 > 0,
            "derivative of sign polynomial must be positive on [0,2]")
    require(rising_sign(s, 0) < 0 < rising_sign(s, 2),
            "the unique interior peak must lie on the rising side")
    # For r>=s within the lobe, q=r-s. The derivative numerator is
    # -r*q*overlap(q)-tail(q)<0 because tail(q)>0 for q<2.


def peak_enclosure(s, z):
    """Isolate the root at offset u=s-r, then enclose z*tail(u)/(2*r*s)."""
    check_algebra(s)
    lo, hi = F(0), F(2)
    for _ in range(64):
        mid = (lo + hi) / 2
        if rising_sign(s, mid) < 0:
            lo = mid
        else:
            hi = mid
    require(rising_sign(s, lo) <= 0 <= rising_sign(s, hi), "lost root")
    r_lo, r_hi = s - hi, s - lo
    # Both the numerator and the positive denominator vary on this interval.
    # Bound them separately, using that tail decreases as u increases.
    height_lo = z * tail(hi) / (2 * s * r_hi)
    height_hi = z * tail(lo) / (2 * s * r_lo)
    require(0 < height_lo <= height_hi < 1, "invalid peak interval")
    return (r_lo, r_hi), (height_lo, height_hi)


def angular_check(r, s, z):
    """Bracket the original angular average without integrating the tail formula.

    If x=1-cos(theta), a random direction has uniform density 1/2 on [0,2].
    By the law of cosines the squared distance of the two ball centers after
    translation is (r-s)^2+2*r*s*x. The overlap decreases throughout the cap.
    """
    bins, scale = 1024, 2**42
    initial_sq = (r - s)**2
    cap = (4 - initial_sq) / (2*r*s)
    require(0 < cap < 2, "quadrature requires a proper spherical cap")
    left_sum, right_sum = F(0), F(0)
    for j in range(bins + 1):
        squared = initial_sq + (4 - initial_sq) * j / bins
        scaled = isqrt((squared.numerator * scale**2) // squared.denominator)
        low, high = F(scaled, scale), F(scaled + 1, scale)
        if j < bins:
            left_sum += overlap(low)
        if j > 0:
            right_sum += overlap(high)
    measure = z * cap / (2*bins)
    lower, upper = right_sum * measure, left_sum * measure
    exact = z * tail(abs(r - s)) / (2*r*s)
    require(lower <= exact <= upper and upper - lower < exact/100,
            "polar-angle sums disagree with the shell integral")


def check_geometry(a, d):
    # FCC = (d/sqrt(2)) * {(i,j,k): i+j+k is even}. A vector with any
    # |coordinate|>2 has integer squared norm >=9, above both first shells.
    vectors = [v for v in product(range(-2, 3), repeat=3)
               if v != (0, 0, 0) and sum(v) % 2 == 0]
    counts = {}
    for v in vectors:
        n2 = sum(x*x for x in v)
        counts[n2] = counts.get(n2, 0) + 1
    first_two = sorted(counts)[:2]
    require(first_two == [2, 4] and counts[2] == 12 and counts[4] == 6,
            "unexpected first or second FCC shell")
    # Dimer cell side L=d*2^(1/6)>d. Across different cells the centers
    # are at distance at least L-a>d-a; in its home cell each has one mate.
    require(a - 2 > 2 and d - a - 2 > a + 2, "dimer shells are not isolated")
    require(d - 2 > 2 and 2*d*d > (d + 4)**2, "FCC shells are not isolated")
    # The squared cell volumes are rational multiples of d^6. FCC's
    # conventional cubic cell has side sqrt(2)*d and four centers.
    require(F(2**2, 2) == F(4**2, 8), "the squared number densities differ")


def decimal_bounds(interval, places=12):
    """Round the lower endpoint down and the upper endpoint up."""
    scale = 10**places
    low, high = interval
    lower = (low.numerator * scale) // low.denominator
    upper = -((-high.numerator * scale) // high.denominator)

    def format_integer(value):
        whole, digits = divmod(value, scale)
        return f"{whole}.{digits:0{places}d}"

    return f"[{format_integer(lower)}, {format_integer(upper)}]"


def main():
    # 3D two-scale example from FIXED_POROSITY.md, using dimers of separation 4.
    phi, epsilon, period = F(227, 1000), F(1, 10000), 10**10
    coarse_fraction = (phi-epsilon)/(1-epsilon)
    loss = F(18, period)
    require(F(1, 8) < coarse_fraction < F(27, 64), "coarse pore and gap size")
    require((1-coarse_fraction)*epsilon/80 > loss, "fine-scale peak condition")
    require((coarse_fraction-loss)/phi > F(99965, 100000), "fixed-porosity bound")
    print("Fixed-porosity example: first conditional peak exceeds 99.965% at phi=0.227.")
    a, d = F(5), F(50)
    check_geometry(a, d)
    r_dimer, h_dimer = peak_enclosure(a, 1)
    r_fcc, h_fcc = peak_enclosure(d, 12)
    for s, z, r_bounds in [(a, 1, r_dimer), (d, 12, r_fcc)]:
        angular_check(sum(r_bounds) / 2, s, z)
    # One dimer mate gives this value already at r=a. For FCC, use
    # tail(u)<=tail(0) and r>=d-2 throughout the entire first shell.
    floor = tail(F(0)) / (2*a*a)
    ceiling = 12 * tail(F(0)) / (2*d*(d-2))
    require(floor == F(1, 125) and ceiling == F(1, 1000),
            "simple comparison bounds do not match the claimed constants")
    require(floor / ceiling == 8 and h_dimer[0] > floor and h_fcc[1] < ceiling,
            "first-peak separation not certified")
    ratio = (h_dimer[0] / h_fcc[1], h_dimer[1] / h_fcc[0])
    print("FCC neighbor counts: 12 in first shell, 6 in second.")
    print("Original angular integral cross-checked by rational polar-angle sums.")
    print("Dimer first-peak radius:", decimal_bounds(r_dimer))
    print("FCC first-peak radius:  ", decimal_bounds(r_fcc))
    print("Dimer peak S2/phi:", decimal_bounds(h_dimer))
    print("FCC peak S2/phi:  ", decimal_bounds(h_fcc))
    print("Peak-height ratio:", decimal_bounds(ratio))
    print("Direct bounds: dimer >= 1/125, FCC <= 1/1000, ratio >= 8.")


if __name__ == "__main__":
    main()
