# Paired pores exceed the FCC first-peak bound

**Yusuke Saito · 3 December 2026 · Research note (unrefereed)**

[日本語解説](README.ja.md) · [Paper (PDF)](paper/main.pdf) · [Verification](verify.py)

Two unit spherical pores placed close together give a counterexample to equation (23) in Jiao, Stillinger and Torquato (2007). At the same pore fraction, the first positive peak of the paired medium's radial two-point probability is **8.40348 times** the first peak for pores on a face-centered cubic lattice (FCC). Both media are statistically homogeneous and isotropic. [Original conjecture, Section III.B](https://doi.org/10.1103/PhysRevE.76.031110)

## What is being compared?

$S_2(r)$ is the probability that two specified points a distance $r$ apart both lie in a pore. Dividing by the pore volume fraction $\phi$ gives the probability that the second point is in a pore given that the first one is. The origin is a peak in both media because the two points coincide. We compare the first positive local maximum **after** the initial decay, at the respective peak location of each medium.

| Unit-radius pores | Nearest partner(s) | Peak distance, in pore radii | Peak conditional probability $S_2/\phi$ |
| --- | --- | ---: | ---: |
| Paired array | One at distance 5 | 4.91374342 | 0.80679891% |
| FCC array | Twelve at distance 50 | 49.99195076 | 0.09600771% |

![First positive peaks of the conditional pore probability on a common vertical axis. Paired pores peak at 0.807 percent and FCC pores at 0.096 percent.](figures/first-peaks.svg)

## Geometry and exact comparison

Put one pair per simple cubic cell of side $50\,2^{1/6}$. The centers of a pair are separated by 5. Place the FCC pores at nearest-neighbor separation 50. Both arrangements have pore fraction $\phi=(4\pi/3)\sqrt{2}/50^3$, about 0.004739%. A uniform random shift modulo each period cell followed by an independent uniform rotation gives stationary isotropic laws. All pores are disjoint and closed.

For two unit balls at separation $t\le2$ the fraction of one ball covered by the other is $f(t)=1-3t/4+t^3/16$. A neighbor at distance $s$ contributes $\int_{|r-s|}^2 t f(t)\,dt/(2rs)$ to $S_2(r)/\phi$ within its shell. One close partner contributes at least $1/125$ at the first peak. All twelve FCC neighbors combined contribute less than $1/1000$ throughout the interior of their first shell. The proof checks that each shell has a unique maximum. This establishes a strict factor greater than eight without a floating-point calculation. At increasing FCC spacing and matched, decreasing pore fractions, the factor becomes arbitrarily large. [Derivation and bounds](paper/main.pdf)

The same violation occurs in a disordered medium with independence beyond 39 pore radii. The planar version of the conjecture also fails for paired disks compared with a triangular lattice. The results concern the geometry of a pore phase and do not estimate elastic strength or permeability. [Finite-range random construction](MIXING.md) · [Planar counterexample](PLANAR.md) · [Literature and scope](SOURCES.md)

## How high can the first peak be at a fixed porosity?

Allowing bounded pores of different sizes and shapes, the sharp supremum of the first peak is $\phi$ in dimensions two and three. Equivalently, the conditional height $S_2/\phi$ can approach one at any prescribed porosity strictly between zero and one. Take large, widely separated cubic pores and a second sparse pattern of small paired pores. The large pores keep the short-distance probability high, while the small pairs create a genuine local maximum after the initial decline. The pore fraction is matched exactly at each stage. In one three-dimensional example at 22.7% porosity, the conditional height of the first peak exceeds 99.965%. The equal-sphere example in the table uses a different geometry and porosity. [Fixed-porosity theorem and example](FIXED_POROSITY.md)

## Reproducibility

Run the following command from the repository root with Python 3. It uses only the standard library.

~~~sh
python3 -B verify.py
~~~

The checker enumerates the first two FCC shells, isolates each peak with rational intervals, and independently bounds the angular integral. To redraw the figure, run the Python script in the figures directory with Matplotlib installed. [Figure source](figures/plot_peaks.py) · [LaTeX manuscript](paper/main.tex) · [Citation](CITATION.cff) · [Code license](LICENSE) · [Text and figure license](LICENSE-docs)
