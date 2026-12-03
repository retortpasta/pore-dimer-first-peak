# A finite-range dependent pore medium

The first-peak violation also occurs for an isotropic, translation-ergodic pore medium. Its indicator fields on sets more than 39 units apart are independent. Each pore is a unit ball, and the comparison FCC array has nearest-neighbor distance 50. Its pore-center intensity is $\rho=\sqrt{2}/50^3$ and its porosity is $\phi=4\pi\rho/3$.

## Construction

Take a homogeneous Poisson process in $\mathbb R^3$ of intensity $1/V$, where $V=4\pi 16^3/3$. Retain a parent point only when no other Poisson point lies within distance 16 of it. This is Matérn type I thinning. A typical parent sees no further point in that ball with probability $e^{-1}$, so the retained intensity is $1/(eV)$. Independently keep each retained parent with probability

$$
t=\frac{eV\sqrt2}{2\cdot 50^3}=0.2638\ldots .
$$

The final intensity of dimer midpoints is $\rho/2$. Independently mark each midpoint $c$ with a direction $U$ uniform on the unit sphere. Place pore centers at $c+(5/2)U$ and $c-(5/2)U$. This gives intensity $\rho$ for pore centers. Pores within a dimer have center separation 5. Centers belonging to different dimers are at distance greater than $16-5=11$. All pore interiors are disjoint, so their volume fraction is exactly $\phi$. [Matérn type I, thinning and intensity](https://data.math.au.dk/publications/csgb/2015/math-csgb-2015-07.pdf)

All marking and selection rules commute in distribution with translations and rotations. The pore indicator on a set $A$ is determined by the input marked Poisson process in the $16+5/2+1=19.5$ neighborhood of $A$. Indeed, every potential dimer midpoint influencing $A$ is within $5/2+1$, and its thinning decision needs only the Poisson points within another 16. Disjoint regions of the marked Poisson process are independent. Thus the pore medium is 39-dependent, and in particular mixing and ergodic under translations. Its two-point probability equals $\phi^2$ at distances greater than 39.

## The first lobe is preserved

Let $v(s)=\pi(4+s)(2-s)^2/12$ for $0\le s\le2$, and $v(s)=0$ for $s>2$. This is the overlap volume of two unit balls at distance $s$. For a center pair with separation $b>2$, spherical averaging at displacement length $r>0$ gives the kernel

$$
G_b(r)=\frac{1}{2br}\int_{|r-b|}^{2}s\,v(s)\,ds
\quad\text{for }|r-b|<2 ,
$$

with zero outside this interval. The integration range follows from the uniform cosine of the angle between a fixed displacement and the isotropic pair direction. Every pore center has precisely one partner at distance 5. A pair of centers in distinct dimers cannot contribute below displacement 9, since overlap requires the displacement to be within 2 of their center separation. Consequently the pore-phase two-point probability on $0<r<9$ is exactly

$$
S_2(r)=\rho\,[v(r)+G_5(r)].
$$

The first positive interior peak after the self-overlap term is the maximum of $G_5$ on $3<r<7$. To verify uniqueness for any $b>4$, put $f(s)=s v(s)$ and $F(s)=\int_s^2 f(u)\,du$. On the rising side $b-2<r<b$, the sign of $G_b'(r)$ is the sign of $N=r f(b-r)-F(b-r)$, whose derivative is $-r f'(b-r)$. The derivative $f'(s)=\tfrac{\pi}{3}(s-2)(s^2+2s-2)$ changes sign once in $(0,2)$. As $r$ increases, $N$ first increases from zero and then strictly decreases to $-F(0)<0$. This gives exactly one interior peak. For $b\le r<b+2$, the numerator of $G_b$ decreases and its denominator increases.

Since $F(0)=8\pi/15$, evaluation at the dimer spacing yields $G_5(5)=4\pi/375$. For the FCC array the first lobe is $12\rho G_{50}$ on $48<r<52$. The next center shell has radius $50\sqrt2$, so it does not contribute there. On the first lobe $2\cdot 50r>2\cdot 50\cdot48$. Therefore

$$
S_{2,\mathrm{dimer}}^{\rm peak}\ \ge\ \rho\frac{4\pi}{375}
=8\,\rho\frac{\pi}{750}
\ >\ 8 S_{2,\mathrm{FCC}}^{\rm peak}.
$$

This violates equation (23) at matched porosity while allowing exact independence at large separations in the dimer medium. [Jiao, Stillinger and Torquato, Equation (23)](https://doi.org/10.1103/PhysRevE.76.031110)

More generally, replace 50 by any $D\ge50$ and use $t=eV\sqrt2/(2D^3)$. The dimer geometry and its dependence range stay fixed; the two media again have the same porosity at each $D$. The ratio of first-peak heights exceeds $D(D-2)/(12\cdot5^2)$ by the same integral estimate. Thus no universal constant multiplying the proposed FCC bound works across these porosities.
