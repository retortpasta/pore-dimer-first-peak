# The sharp supremum of first-peak heights at fixed porosity

**Yusuke Saito**

Fix the pore volume fraction $\phi$ in $(0,1)$ and the dimension $d=2$ or $3$. Among statistically homogeneous and isotropic two-phase media with bounded pore components and a positive first local maximum of $S_2(r)$ away from the origin, the supremum of that maximum is **$\phi$**. In particular this holds at the area fraction $0.227$ used in Figure 1 of Jiao, Stillinger and Torquato. The construction below uses pores of two sizes. The equal-radius examples in the main proof and the [planar calculation](PLANAR.md) give simpler explicit numerical certificates at dilute fractions. [Original paper, Section III.B](https://doi.org/10.1103/PhysRevE.76.031110)

Here $S_Y(r)$ denotes the probability that two locations at distance $r$ both belong to phase $Y$. Every such probability satisfies $S_Y(r)\le \mathbb P(0\in Y)$. We prove that for each $\eta>0$ an actual first peak has height greater than $\phi-\eta$. Taking $r$ close to zero alone would not establish this assertion.

## Two independently positioned pore patterns

1. Choose $0<\epsilon<\min(\phi,1/2,\eta/2)$ sufficiently small. In a cubic lattice of period $T$, place one dimer of unit balls per cell, with center-to-center separation four within a pair. Here a ball means a disk in $d=2$. The two centers are displaced by $\pm2e_1$ from their common midpoint. Set $T^d=2v_d/\epsilon$, where $v_d$ is the volume of one unit ball. Take $\epsilon$ small enough that $T>12$. Uniformly shift through a period and rotate uniformly to obtain a stationary, isotropic pore phase $B$ of fraction $\epsilon$. Different dimers have all center distances at least $T-4>8$.
2. Put one axis-aligned cube of side $\ell=M p^{1/d}$ in each cubic cell of period $M$, where $p=(\phi-\epsilon)/(1-\epsilon)$. Uniformly shift and rotate this pattern, independently of $B$, to obtain $A_M$. We take $M$ large enough that $\min(\ell,M-\ell)>6$. The coarse pore fraction is $p$.
3. Let $X=A_M\cup B$. Independence gives $\mathbb P(0\in X)=p+\epsilon-p\epsilon=\phi$. The union is stationary and isotropic. Distinct coarse cubes have gaps exceeding six, so no fine ball of diameter two can touch two coarse cubes. Distinct fine balls are themselves separated by positive gaps. The family of cubes and balls is locally finite. Each connected pore component therefore consists of a single ball or one coarse cube with the balls attached to it. All are bounded.

The fractions above use the ensemble convention of the conjecture. They also give the spatial porosity in almost every realization. With independent continuous rotations in dimension at least two, the reciprocal lattices of the two patterns almost surely share no nonzero vector: there are countably many pairs of reciprocal vectors, and exact alignment of each pair has probability zero. Spatial averaging of two characters from the two period cells therefore gives zero unless both characters are constant. Approximation by trigonometric polynomials gives the product of the two cell means for the joint occupancy. Equivalently, translation samples the product of the two period tori uniformly. The indicators are Riemann integrable there since the boundaries have zero volume.

## A short-range approximation with an explicit error bound

On $0\le r\le6$, no different coarse cube contributes because its minimal separation from the first exceeds six. With $U$ uniform on the unit sphere, the coarse correlation is exactly the polynomial

$$
S_{A_M}(r)=M^{-d}\,\mathbb E\prod_{j=1}^{d}(\ell-r|U_j|).
$$

It has strictly negative derivative there, and

$$
0\le p-S_{A_M}(r)\le \delta_M,\qquad
\delta_M=\frac{6dp}{\ell}.
$$

Indeed the relative loss of the product is at most the sum of the relative losses of its factors. Thus $S_{A_M^c}(r)=1-2p+S_{A_M}(r)$ converges uniformly to $1-p$ on this interval and is positive for sufficiently large $M$.

Because $X^c=A_M^c\cap B^c$ and the patterns are independent,

$$
S_X(r)=2\phi-1+S_{A_M^c}(r)\,[1-2\epsilon+S_B(r)].
$$

The bracket is a probability in $[0,1]$ and is at least $1-2\epsilon>0$. Replacing the coarse factor by $1-p$ changes the expression by at most $\delta_M$, always downward when passing from the limiting expression to $S_X$. Since $S_B(r)\ge0$, it follows that

$$
S_X(r)\ge \phi-(1-p)\epsilon-\delta_M
\qquad(0\le r\le6).
$$

## Why a first peak really occurs

For $0\le r\le6$, only a fine ball itself or its unique partner can contribute to $S_B$. Write $f_d(s)$ for the normalized intersection volume of two unit balls at separation $s$ (zero for $s\ge2$), and put

$$
A_4(r)=\mathbb E_U f_d(|re_1-4U|),\qquad
S_B(r)=\epsilon[f_d(r)+A_4(r)].
$$

In particular $S_B(2)=0$ and $S_B(4)=\epsilon A_4(4)>0$. Choose $M$ so large that

$$
\delta_M<\min\{\eta/2,\ (1-p)/2,\ (1-p)\epsilon A_4(4)/2\}.
$$

The exact product formula and its one-sided error now give $S_X(4)>S_X(2)$. Meanwhile $S_X$ strictly decreases on $(0,2)$, since $A_4=0$ there and both complement factors are positive and strictly decreasing.

At $r=2$ the coarse factor still has negative derivative. The fine factor has zero derivative: $f_d'(2)=0$ and the contributing angle set for the partner shrinks to zero measure. At $r=4$ the fine factor has strictly negative derivative. Indeed the derivative of the separation $s=|re_1-4U|$ is $(r-4U_1)/s$, positive at $r=4$ for almost every direction; the overlap is strictly decreasing in $s$ on a set of positive measure. Both derivative statements follow by dominated convergence because $f_d$ is Lipschitz, the separation is 1-Lipschitz in $r$, and exceptional directions have zero measure. The directional integrals have continuous derivatives at both endpoints, so $S_X'$ is negative just to the right of 2 and just to the left of 4. The strict increase in value between 2 and 4 forces $S_X'$ to be positive somewhere between these neighborhoods.

For completeness, $S_X$ is real analytic on $(2,4)$, which rules out an accumulation of stationary points in its interior. In three dimensions this follows directly from the shell integral

$$
A_4(r)=\frac{1}{8r}\int_{4-r}^{2} s(1-3s/4+s^3/16)\,ds .
$$

In two dimensions use the angular integral in [the planar proof](PLANAR.md). On $0\le\theta\le\theta_{\max}$ substitute $\sin(\theta/2)=c(r)u$, with $c(r)^2=[4-(4-r)^2]/(16r)$ and $0\le u\le1$. Then

$$
s^2=(4-r)^2+[4-(4-r)^2]u^2,\qquad
2-s=\frac{[4-(4-r)^2](1-u^2)}{2+s}.
$$

The disk overlap has the form $f_2(s)=(2-s)^{3/2}h(s)$ with $h$ analytic near every closed subinterval of $(0,2]$. This follows by integrating $-f_2'(s)=\sqrt{4-s^2}/\pi$. After the substitution, the integrand is $(1-u^2)^{3/2}$ times an analytic factor including the Jacobian $2c(r)/\sqrt{1-c(r)^2u^2}$. On a compact $r$-interval inside $(2,4)$ all square-root arguments and denominators in the remaining factor stay uniformly away from zero. Its power series in $r$ thus converges locally uniformly for $0\le u\le1$ and can be integrated term by term. This proves the asserted analyticity.

The derivative has finitely many zeros away from the endpoint neighborhoods and changes from positive to negative at least once. The earliest resulting strict local maximum is the first peak, occurs before $r=4$, and has height above $\phi-\eta$ by the uniform lower bound. Since $\eta$ was arbitrary, this proves the supremum.

## A numerical choice at 22.7 percent porosity in three dimensions

Take $\phi=227/1000$, $\epsilon=1/10000$, and $M=10^{10}$ in the preceding construction. Then $p=2269/9999$. Both the coarse pore side and its gap exceed 6. On $[0,6]$ the uniform error is at most $18/M$ because $p/\ell=p^{2/3}/M\le1/M$. At the fine-pair spacing, $A_4(4)=1/80$ in three dimensions. Thus $(1-p)\epsilon/80>18/M$, which gives $S_X(4)>S_X(2)$ and ensures a genuine first peak as above. Its conditional height is at least $(p-18/M)/\phi>0.99965$. This example uses a large scale separation and a mixture of pore shapes. The figure in the original article is two-dimensional.

## Comparison with the crystal benchmark

For triangular disks or face-centered-cubic spheres at a positive fraction within the nonoverlapping packing range, $S_{\rm crystal}(r)<\phi$ for every fixed $r>0$. To see this, first fix a translation vector. Equality of the cell-averaged overlap with the phase fraction requires the translated pore union to agree almost everywhere with itself, hence everywhere for the closed union of balls, which is the closure of its interior. A translational symmetry permutes the balls and their centers and is therefore a lattice vector. Even when adjacent balls touch, the individual open balls remain the connected components of the interior. Among directions on a sphere of radius $r>0$, the lattice-vector directions have measure zero. Averaging over orientation gives the strict inequality.

At any such fixed $\phi$ where the benchmark has a positive first off-origin peak, its height therefore leaves a positive gap below $\phi$. Choosing $\eta$ smaller than that gap gives a medium with a higher first peak at the **same** fraction. This applies in particular to the planar example at $\phi=0.227$ from Figure 1. Here $D=\sqrt{2\pi/(\sqrt3\,\phi)}$ lies between 3.9 and 4.1. Near $r=D$ only the six nearest neighbors contribute because $\sqrt3 D-2>D$. Their radial contribution increases on the nonempty interval $\max(2,D-2)<r<\sqrt{D^2-4}$ by the angular derivative test in the planar proof and has negative derivative at $r=D$. Thus the reference has a positive peak. This conclusion concerns the proposed crystal bound; the particular target correlation function simulated in the original paper is a separate realizability question.
