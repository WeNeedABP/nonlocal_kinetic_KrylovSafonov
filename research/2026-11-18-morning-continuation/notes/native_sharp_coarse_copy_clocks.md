# Sharp copy dependence for the full two-oblique Shannon current

**SCC29 v1, 18 November 2026.** This is a sharpness theorem for the
universal instantaneous bound OPS29. It constructs actual kinetic
laws with one smooth scalar row and nonvanishing coarse Shannon
entropy. It does not produce the fixed positive-duration native
near-bit history or an example violating the classical Hölder target.

## Statement

Fix $d\ge1$, $0<\sigma<2$, $0<\lambda<\Lambda$, and one
$0<b<1/2$. Use FRA's two-oblique stable observer with small leg $b$,
the fixed other leg, and the generator normalization of FRA. For
every sufficiently large $k$ there are two finitely supported
initial probability measures, a **single** smooth increment-independent
scalar row in $[\lambda,\Lambda]$, and $k$ independent paths
conditional on one balanced immutable initial bit such that
$$
 S_k(0,1)\ge c,\qquad
 \left.\frac{d}{dt}S_k(t,1-t)\right|_{t=0+}
     \le-c\,M_\sigma(k),
 \quad
 M_\sigma(k)=
 \begin{cases}
 k^{1/(1+\sigma)} & \sigma<1,\\
 \sqrt{k\log k} & \sigma=1,\\
 \sqrt k & \sigma>1 .
 \end{cases}                                                        \tag{1}
$$
The positive constants can depend on the fixed parameters, including
the fixed small leg. The inequality concerns the **complete** current
after subtracting the auxiliary derivative, including the positive
oblique row in OPS29 (1). Both marked original populations obey the
same smooth coefficient and keep all stable jumps. Only the
initial-time pairing, equivalently the stated right derivative, is
asserted. In particular the logarithm at the Cauchy order in OPS29
cannot be removed from a bound on this general coarse experiment.

## 1. Fixed-kernel tubes

Write $K=K_1$, $D_c w=(-cw,w)$ at the unit floor, $c_0=\lambda/2$ and
$c_b=(\lambda/4)(1-b)$. Let $S_{D,r}$ be the measure of an isotropic
stable jump at parameter $r$ injected in direction $D$; $S_{D,0}$ is
the point mass at zero. For $r,t\ge0$ put
$$
 p_{r,t}=K*S_{D_0,r}*S_{D_b,c_b t},\qquad
 E_R=\{(x,v): |x|<A,\ R<|v|<2R\},
$$
where $A>1$ is fixed. For $0\le t\le t_*$, $0\le r\le \Lambda t$,
and all dyadic $R\ge R_0$, there are fixed positive constants such that
$$
 p_{r,t}(E_R)\le C(R^{-1-\sigma}+t R^{-\sigma}),\qquad
 \int_{E_R} L_{D_0}p_{r,t}\,dy\ge c R^{-\sigma}.                   \tag{2}
$$

Here is the primary input for the first term. Hou and Zhang,
*Heat kernel estimates for nonlocal kinetic operators*, arXiv:2410.18614v2,
Theorem 1.1(ii), (1.12) and (1.14), at zero derivative order, gives
the unit-time autonomous isotropic kinetic density bound
$\sup_x p(x,v)\le C(1+|v|)^{-d-\sigma-1}$. The angular-distance
factor in their profile is at most one since $d+\sigma>1$. Each of
the two independent families in $K$ is exactly such a law, after the
fixed spatial reflection/scaling and its fixed stable amplitude.
This follows directly from the symbol
$a_j\int_0^1|\eta-b_j s\xi|^\sigma ds$ by reflection and scaling of
the spatial coordinate of the time-integrated isotropic stable process.
Constants for the first family are allowed to depend on $b>0$.
This uses no inhomogeneous physical-kernel bound.
[Primary theorem and formulas](https://arxiv.org/html/2410.18614v2#S1.Thm1).

Either of the two additional stable jumps has probability at most
$Ct R^{-\sigma}$ of a velocity exceeding $R/4$ after fixed factors
in the cutoff. For completeness, for an isotropic stable increment
of time $u$ exclude jumps above $R/8$ at probability $CuR^{-\sigma}$;
the remaining symmetric truncated martingale has second moment
$CuR^{2-\sigma}$, so Chebyshev gives the same bound. On the complement,
membership in $E_R$ forces one of the two original velocity components
in $K$ to exceed $R/4$ (equalities have no effect). For that component
condition on the other three independent summands. Integrate its density
on a translate of $E_R$ intersected with $|v|>R/4$. The sup bound times
the volume $C_A R^d$ gives $CR^{-1-\sigma}$. A union over the two original
components proves the first part of (2).

The small-mark part of $L_{D_0}p_{r,t}$ is pointwise bounded below by
$-Cp_{r,t}$, by SKR's relative second derivative and bounded-segment
translation bound on $K$, preserved by both extra convolutions. The
outer outgoing term is also bounded below by $-Cp_{r,t}$. The genuine
positive incoming term integrated on $E_R$ is at least $cR^{-\sigma}$
times the mass of $|x|<A/2,\ |v|<A/2$ under $p_{r,t}$: for every point
in that compact core a fixed radial subannulus of $R<|w|<2R$ leads
into $E_R$ when $R$ is sufficiently large. The core mass is uniformly
positive by positivity of $K$ and convergence of the two small-time
stable increments to zero in probability. The first bound in (2) now
absorbs $Cp_{r,t}(E_R)$ by first choosing $R_0$ large, then $t_*$ small.
This proves the second bound.

The map $r\mapsto p_{r,t}$ is differentiable in $L^1$ with derivative
$L_{D_0}p_{r,t}$, with a right derivative at zero. One direct
justification is $K\in W^{2,1}$ by its relative derivatives. Smooth
compact approximations in $W^{2,1}$ converge in the stable generator
graph norm since small pairs cost their second-derivative norm and
large pairs their $L^1$ norm. Integrating the elementary semigroup
formula for such approximations and taking the limit proves the
asserted derivative after the independent convolutions.

## 2. A lower bound on the statistical separation

Choose two fixed numbers $\lambda\le a_0<a_1\le\Lambda$ and define
$$
 p_i(t)=p_{(a_i-c_0)t,t}.
$$
For these auxiliary curves of initial observations, both conditional
densities start at the same $K$. By integrating (2) in $r$, for each
dyadic $R\ge R_0$,
$$
 p_1(t)(E_R)-p_0(t)(E_R)\ge c(a_1-a_0)t R^{-\sigma}.                \tag{3}
$$
The disjoint dyadic tubes support simultaneous Hellinger tests. Write
$F(t)=\int\sqrt{p_0(t)p_1(t)}$. Cauchy--Schwarz on each $E_R$ gives
$$
 2(1-F(t))\ge\sum_R
   \bigl(\sqrt{p_1(t)(E_R)}-\sqrt{p_0(t)(E_R)}\bigr)^2 .
$$
For $R\le t^{-1}$ the denominator in each squared difference is
$\le C R^{-1-\sigma}$ by (2), and its squared numerator is bounded
below by (3) squared. Consequently, for sufficiently small $t$,
$$
 1-F(t)\ge c t^2\sum_{R_0\le R\le1/t\ {\rm dyadic}}R^{1-\sigma}
 \ge c'
 \begin{cases}
 t^{1+\sigma}&\sigma<1,\\
 t^2\log(1/t)&\sigma=1,\\
 t^2&\sigma>1 .
 \end{cases}                                                       \tag{4}
$$
This step retains the full logarithm at $\sigma=1$.

For $k$ blocks, the affinity of the two conditional product outputs
is $F(t)^k$. At $t_k=1/M_\sigma(k)$, (4) implies $F(t_k)^k\le1-c$.
The total variation distance is at least $1-F(t_k)^k$. For balanced
priors, the mutual information is at least one half the squared total
variation of the two output probabilities: apply Pinsker to each
conditional density against their equal mixture. The Shannon entropy
$S^{\rm aux}_k$ therefore drops from $\log2$ at zero to at most
$\log2-c'$ at $t_k$. Its continuous curve must reach
$\log2-c'/2$ by that time. Before its first such crossing there is
some $0<\tau_k<t_k$ with $S^{\rm aux}_k(\tau_k)\ge\log2-c'/2$ and
derivative $\le-c'/(4t_k)$. The derivatives used here are legitimate:
$L_DK$ is in $L^1$, all extra convolutions commute, and the full
conditional scores are the constant-row cases of OPS29 (2) at $h=1$.
The posterior logarithmic losses have uniform exponential moment under
the colored mixture, so truncation gives the usual Shannon first
variation integrated on every compact parameter interval. Alternatively
apply the smoothed entropy chain rule on compact phase balls and use the
same uniform-integrability estimates as below for the differentiated
terms. For fixed $k$ the resulting derivative is continuous by that
argument. This parameter is used to find a *snapshot*; it is not the
physical path time in the final example.

At the selected $\tau_k$, the two conditional auxiliary score
numerators are exactly
$$
 G_i=(a_i-c_0)L_{D_0}p_i+c_b L_{D_b}p_i,                            \tag{5}
$$
because those are the derivatives of the two small-time noise
parameters. Thus the negative current already includes the common
oblique component required by FRA.

## 3. One smooth physical row realizes the snapshot to any precision

Fix $k$ and its selected $\tau_k$. The two latent source laws in the
last construction are
$\nu_i=S_{D_0,(a_i-c_0)\tau_k}*S_{D_b,c_b\tau_k}$. Approximate each
weakly by a finitely supported probability $\nu_i^n$, using truncation
and increasingly fine meshes. The two finite supports can be made
disjoint by arbitrarily small deterministic perturbations. There is a
smooth scalar function $q_n$ in $[a_0,a_1]$ taking the value $a_i$
at every atom of $\nu_i^n$, constant off a compact set. Use this
**one** function $q_n(z)$ as the physical row for both initial laws.
When evaluated on their actual starting support its marked initial
measure is identically $a_i\nu_i^n$ for each conditional color.
Thus (1) of OPS29 gives exactly (5) at the approximating initial
snapshot, with densities $K*\nu_i^n$. Derivatives of $q_n$ may grow
along the approximation and are not present in that formula.

Here is why the complete untruncated entropy current converges. The
kernels $K,L_{D_0}K,L_{D_b}K$ are bounded and uniformly continuous.
This follows from SKR's fixed derivatives and a small-mark second-
difference estimate; their spatial derivatives are bounded by applying
the same argument to the fixed third derivatives. Weak convergence of
the tight measures gives uniform convergence of these three convolutions
on compact sets. Positive limiting densities make the posterior logs
and normalized scores continuous there. The full output laws are tight
and the tails of the product integrand are uniformly integrable:
OPS29 supplies any $1<p<\min(2,1+\sigma)$ score moment, uniformly in
$n$, and the posterior loss has an exponential moment on the colored
experiment. Apply Hölder to these two factors and the indicator of
the complement of a large compact, with three finite exponents
whose reciprocals sum to one. The number of blocks $k$ is fixed
during this passage. This proves convergence of both the coarse
entropy and the whole initial current. Choose one $n=n(k)$ with
the required strict margins in (1).

For actual kinetic laws, start the process at $\nu_i^n$, use the
smooth bounded scaling $q_n^{1/\sigma}$ of a symmetric isotropic
stable noise in velocity, and integrate velocity in position.
The coefficient is globally Lipschitz and bounded away from zero
for this fixed $n$. Existence follows, for example, by truncating
large jumps and using Picard iteration with finite second moments
for the compensated small-jump integral on each bounded interval,
then interlacing the finitely many larger jumps. The homogeneous
stable scaling gives exactly the full compensator $q_n(z)\nu(dw)dt$,
with zero symmetric-truncation drift. A positive moment below
$\min(1,\sigma)$ holds on fixed time strips by the stable bound.
At physical time $s\downarrow0$ the marginals converge weakly to
their true initial laws, and the $q_n$-weighted measures also
converge weakly since this row is bounded and continuous. On
$h=1-s$ the fixed positive-floor kernel and generator convolutions
converge locally uniformly as above, using the continuous scaled
directions. Tightness, (2) of OPS29 and the exponential loss moment
give the same tail passage. The BRC/FRA identity integrated in
time (or first on neighboring characteristics with continuity) now
identifies its initial pairing with the actual right derivative
in (1).

The source is a full common scalar row in an already restricted
Hölder class. This underlines the scope of the sharpness result:
it prices a derivative of the particular coarse entropy observation.
Any enhancement for the target must use additional native structure,
signed integration, or a different quantity.

**Inputs.** OPS29 v1, Git blob
`53242a36cc8cf336b341b725b19e46f8c4b34c29`; BRC28 v1
`ea7e5c9007b96aa5216c747a94e20e286222abe1`; SKR28 v2
`d6d1362764f835a282ded962c6af64925e17fe31`; FRA3.1--3.4
`2f510031b18ab0f23d485fe1b806a6c45185c454`.
