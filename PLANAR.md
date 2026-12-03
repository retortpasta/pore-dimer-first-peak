# A counterexample for disks in two dimensions

**Yusuke Saito**

Equation (22) of Jiao, Stillinger and Torquato compares the first positive off-origin peak of the pore-phase two-point probability $S_2(r)$ to the corresponding peak for disks on a triangular lattice at the same area fraction $\phi$. The following example gives a dimer peak greater than $\phi/160$ and a triangular-lattice peak at most $\phi/200$. A peak here means a positive local maximum following the initial decrease, as in the paper's Figure 1. [Original paper, Section III.B](https://doi.org/10.1103/PhysRevE.76.031110)

## Two media with the same pore area

All pores are disjoint disks of radius one. In the reference medium their centers form a triangular lattice of nearest-neighbor distance $D=1200$. Its number density is $2/(\sqrt3 D^2)$. In the counterexample the midpoints of pairs form a square lattice of spacing $L=3^{1/4}D$. Put one disk center two units to each side of every midpoint, along a common axis. There are two disks per area $L^2$, so the number densities and $\phi=2\pi/(\sqrt3D^2)$ agree. In each medium first translate uniformly through a period cell, then apply an independent uniform rotation. This makes the law stationary and isotropic.

Let $f(s)$ be the area common to two unit disks at center separation $s$, divided by $\pi$. It decreases strictly from one to zero on $[0,2]$ and vanishes for $s\ge2$. For example,

$$
f(s)=\frac{2}{\pi}\left(\arccos(s/2)-\frac{s}{2}\sqrt{1-s^2/4}\right),
\qquad f'(s)=-\frac{2}{\pi}\sqrt{1-s^2/4}\quad(0<s<2).
$$

Relative to a typical disk, a neighbor at distance $a$ contributes the following term to $S_2(r)/\phi$ after rotation averaging:

$$
A_a(r)=\frac{1}{2\pi}\int_{-\pi}^{\pi}
 f\!\left(\sqrt{a^2+r^2-2ar\cos\theta}\right)\,d\theta .
$$

This follows by integrating the indicator of one disk against the translated indicator of the other. Different neighbors add because the disks are disjoint. The disk itself contributes $f(r)$.

## A lower bound on the first dimer peak

The unique partner of a disk is at $a=4$. Every disk from another pair has center distance at least $L-4>8$. Up to $r=6$ the entire normalized probability is therefore $f(r)+A_4(r)$. Its self term decreases on $(0,2)$, and its neighbor term vanishes there. The neighbor term is positive on $(2,6)$ and vanishes at both endpoints.

Write $s=\sqrt{a^2+r^2-2ar\cos\theta}$. For $2<r\le\sqrt{12}$, an angle with $s<2$ satisfies

$$
\cos\theta>\frac{a^2+r^2-4}{2ar}\ge \frac{r}{a}.
$$

Thus $\partial s/\partial r=(r-a\cos\theta)/s<0$ wherever the overlap is positive, and $A_4$ increases strictly up to $\sqrt{12}$. For $4<r<6$ the distance increases at every active angle and $A_4$ decreases strictly. These derivative signs may be integrated because $f$ is Lipschitz, the distance is 1-Lipschitz in $r$, and the angles at $s=2$ have measure zero. Every positive peak of this first lobe consequently lies in $[\sqrt{12},4]$. In particular no numerical maximization or uniqueness assumption is needed for the height estimate.

Throughout this interval and for $|\theta|\le1/10$ radians, the triangle inequality and the chord bound $2\sin(|\theta|/2)\le|\theta|$ give

$$
s\le 4-r+4|\theta|\le 4-\sqrt{12}+\frac{2}{5}<1 .
$$

Two unit disks at separation at most one contain a common disk of radius $1/2$ about the midpoint of their centers. Hence $f(s)\ge1/4$ on an arc occupying fraction $1/(10\pi)$ of all directions, giving

$$
\frac{S_{2,\mathrm{pair}}(r_{\rm peak})}{\phi}
\ge\frac{1}{40\pi}>\frac{1}{160}.
$$

## An upper bound on the triangular-lattice peak

The first positive off-origin lobe of the reference medium occupies $D-2<r<D+2$. It contains exactly the six neighbors of the first shell, since the next shell is at $\sqrt3D>D+4$. For each neighbor the ray in direction $\theta$ must meet a disk of radius two centered on that neighbor for any overlap to occur. Its angular half-width is $\arcsin(2/D)$. As $0\le f\le1$, the contribution is bounded by the fraction of directions in this aperture. Convexity of $\arcsin x$ on $[0,1]$ gives $\arcsin x\le\pi x/2$. Therefore at every point of the lobe

$$
\frac{S_{2,\mathrm{tri}}(r)}{\phi}\le
6\frac{\arcsin(2/D)}{\pi}\le\frac{6}{D}=\frac{1}{200}.
$$

The lower bound for every possible first dimer peak exceeds the upper bound for the entire first triangular shell. This disproves the planar inequality at the stated area fraction. The sample in the original paper's Figure 1 used a different area fraction.
