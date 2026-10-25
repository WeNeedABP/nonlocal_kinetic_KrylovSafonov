# A localized Bony functional normalized by secant density

Written 2026-10-25 by `compactness_rigidity`. This note gives a concrete
mass-coordinate identity for the open normalized-density route. The author
of NDP independently tested the linear-velocity secant weight; the present
note treats the high-pass reciprocal and its endpoint, outer flux, and
collision cancellation. No Lq closure is claimed.

## SBN1 — Setting and endpoint scaling

For the exact differential identities first assume a smooth mass-conserving
kinetic probability density f(t,x,dv), with strictly positive spatial mass
m, finite first velocity moment, and sufficient decay to justify the
displayed integrations. The identities can also be localized before taking
limits, but an extension through arbitrary boundary killing is not asserted.
There is no killing term in this note. Full stable laws above sigma one
are the intended finite-first-moment class; below that order extra moment
or truncation/source work would be needed for this formulation.

The velocity kernel may be the source-conditioned spatially averaged kernel
from NDP1. In that case denote its smoothing radius by `delta_s`; this is
distinct from the interval cutoff h used below. Collisions preserve m.
Put

\[
 F(t,x)=\int_{-\infty}^x m(t,y)dy,\quad
 X(t,a)=F(t,\cdot)^{-1}(a),\quad 0<a<1,
\]

and let `pi_a` be the conditional velocity probability at `X(t,a)`.
Write `m_a=m(t,X(t,a))` and `u_a=int v pi_a(dv)`. Then

\[
 X_a=1/m_a,\qquad X_t=u_a,
 \qquad
 \partial_t\pi_a+\partial_a\{m_a(v-u_a)\pi_a\}=L_a^*\pi_a.
 \tag{SBN1.1}
\]

The last equation follows directly by writing f=m pi in the conservative
kinetic equation; it is not an assumption that individual physical paths
keep their mass labels fixed.

Fix `1<q<2`, `gamma=2-q in(0,1)`, and a smooth nonincreasing cutoff kappa
on `[0,infinity)`, equal to one near zero and zero on `[1,infinity)`.
Let `chi` be the even high-pass velocity cutoff and
`g_r(A)=chi(A/r)/A`, smoothly zero near zero. For `a<c`, set

\[
 s=c-a,\quad \ell=X(t,c)-X(t,a),\quad
 \omega=(\ell/s)^\gamma.
\]

Define

\[
 \mathcal B_{h,r,q}
 =\int_{a<c}\kappa(\ell/h)\omega
       \iint g_r(v-w)\pi_a(dv)\pi_c(dw)\,da\,dc. \tag{SBN1.2}
\]

Its endpoint is controlled independently of the density:

\[
 |\mathcal B_{h,r,q}|
 \le {C\over r}h^\gamma
       \int_{0<a<c<1}(c-a)^{-\gamma}da\,dc
 = {C h^{2-q}\over r(1-\gamma)(2-\gamma)}. \tag{SBN1.3}
\]

Thus at `h=Lr^(1+sigma)` the endpoint exponent is
`sigma-(1+sigma)(q-1)`, positive in exactly the NDP range
`1<q<1+sigma/(1+sigma)`.

The localization is essential to this scaling. Multiplying an unlocalized
Bony functional by r^sigma would improve its endpoint but also multiply
its diagonal source by r^sigma; that does not pay NDP's unweighted far-pair
source. No such payment is used here.

## SBN2 — Exact transport identity

Let `A=v-w` and `c_a(v)=m_a(v-u_a)`. The material operator acting on
the interval parameters is

\[
 \mathcal D_{v,w}=\partial_t+c_a(v)\partial_a+c_c(w)\partial_c.
\]

Using SBN1.1 gives the exact formulas

\[
 \mathcal D_{v,w}\ell=-A,
 \qquad
 {\mathcal D_{v,w}\omega\over\omega}
 =\gamma\left[-{A\over\ell}
          +{c_a(v)-c_c(w)\over s}\right]. \tag{SBN2.1}
\]

Integration by parts in the triangular mass domain gives

\[
 \frac d{dt}\mathcal B_{h,r,q}
       =-\mathcal D_{r,q}+\mathcal O_{h,r,q}
                       +\mathcal R_{h,r,q}+\mathcal C_{h,r,q},
 \tag{SBN2.2}
\]

where the diagonal source is

\[
 \mathcal D_{r,q}
 =\int m(x)^q E_{\pi_x\otimes\pi_x}\chi((V-W)/r)\,dx, \tag{SBN2.3}
\]

the nonnegative outer cutoff flux is

\[
 \mathcal O_{h,r,q}
 =\int_{a<c}{-\kappa'(\ell/h)\over h}\omega
                  E_{\pi_a\otimes\pi_c}\chi((V-W)/r)\,da\,dc\ge0,
 \tag{SBN2.4}
\]

and the interior secant flux is

\[
 \mathcal R_{h,r,q}
 =\gamma\int_{a<c}\kappa(\ell/h)\omega
 E\left[g_r(V-W)\left\{-{V-W\over\ell}
       +{m_a(V-u_a)-m_c(W-u_c)\over s}\right\}\right]da\,dc.
 \tag{SBN2.5}
\]

The collision term is the same weighted pair integral of the actual
two-copy velocity generator applied to g_r. It differentiates neither
omega nor kappa because collisions preserve the spatial mass and F.

For the diagonal sign, the outward boundary contributions of the two mass
fluxes are `c_c(w)-c_a(v)=m(w-v)`. The limiting weight is `m^(-gamma)`.
Since `da=m dx`, the contribution is
`-int m^(2-gamma) A g_r(A) pi pi dx`, namely (SBN2.3).
The outer-cutoff sign follows from
`mathcal D kappa=-A kappa'/h` and `A g_r(A)=chi(A/r)>=0`.

The two apparent terms inside the braces in (SBN2.5) must not be estimated
separately at the diagonal: each can have a logarithmic divergence. Put
`mbar=s/ell`. Their combined expression can instead be written as

\[
 {u_c-u_a\over\ell}
 +{(m_a-\bar m)(V-u_a)-(m_c-\bar m)(W-u_c)\over s}. \tag{SBN2.6}
\]

This is finite in the smooth setting and vanishes identically when the
spatial mass and mean velocity are locally constant. Formula SBN2.2 can
be obtained first on `c-a>epsilon`, retaining that diagonal boundary,
and then sending epsilon to zero with the combined expression intact.

## SBN3 — The outer flux is a coarse density quantity

Assume, as one may, that the support of `-kappa'` lies in `[1/2,1]`.
Let `{I_k}` be the partition of the spatial line into intervals of length h,
and let `K_k` be a fixed enlargement of I_k of length at most `4h` containing
all y with `x in I_k` and `0<y-x<h`. Put `M_k=int_(K_k)m`.
Since `E chi<=1`, `ell<=h`, and `|kappa'|<=C`,

\[
 \mathcal O_{h,r,q}
 \le C h^{\gamma-1}\sum_k
       \int_{a<c\;\mathrm{in}\;F(K_k)}(c-a)^{-\gamma}da\,dc
 \le C_q h^{1-q}\sum_k M_k^q. \tag{SBN3.1}
\]

The last equality uses that the mass interval `F(K_k)` has length M_k,
so the double integral is exactly
`M_k^(2-gamma)/[(1-gamma)(2-gamma)]`. The enlarged spatial intervals
have bounded overlap. Thus the right side is a fixed-grid coarse Lq
quantity, comparable to the Lq norm of local cell averages at scale h.
It contains no pointwise upper density assumption.

This does not give a free favorable sign. For locally constant m and a
locally constant velocity posterior, the outer cutoff flux cancels the
diagonal source in the interior of that region, while (SBN2.6) vanishes.
A density-drop or good-lambda argument would have to retain the coarse
term in (SBN3.1), rather than discard it.

## SBN4 — Odd collision cancellation and the remaining critical cost

At identical spatial bases, the posterior pair law and the two-copy kernel
are invariant under exchanging the copies. The reciprocal test g_r is odd,
so its averaged collision contribution is exactly zero. This remains true
when the kernel depends arbitrarily on the source velocity.

More explicitly, writing J_x for the source-intensity measure in velocity
and increment and f_x for the phase measure, the physical pair collision
has the antisymmetric form

\[
 \mathfrak C_r(x,y)
       =\mathfrak B_r(J_x,f_y)-\mathfrak B_r(J_y,f_x), \tag{SBN4.1}
\]

where B_r uses the centered increment of g_r. Thus it vanishes on x=y.
For a spatially smoothed source, both measures satisfy the relative
derivative bounds

\[
 |\partial_x f_x|\le C\delta_s^{-1}f_x,
 \qquad |\partial_x J_x|\le C\delta_s^{-1}J_x.
\]

The second follows directly by differentiating the positive convolution
before its source-conditioned RN disintegration. Comparing the two bases
in (SBN4.1) consequently gains a factor
`O(|x-y|/delta_s)` when `|x-y|<=c delta_s`, relative to the absolute
two-copy jump bound. This comparison is at the level of source measures;
it does not differentiate a rough coefficient pointwise in velocity.

At one scale the unweighted absolute generator of g_r is bounded by
`Cr^(-1-sigma)`. A critical dyadic reciprocal sum weighted by r^sigma
has velocity homogeneity sigma-1 above order one and its absolute
generator is of order `|V-W|^(-1)`. The available uniform inverse-velocity
occupation exponents are strictly below one. Therefore replacing the
signed collision expression by that absolute critical cost is not a
valid closure. A small spatial comparison factor does not by itself
turn an infinite inverse moment into a finite one; the finite scales and
their localization must be retained.

## Status and next exact obligation

SBN1--SBN3 are author-checked identities and endpoint/outer-flux bounds in
the stated smooth, mass-conserving finite-moment scope. SBN4 records a
source-level symmetry and the exact limitation of an absolute estimate.
No passage through boundary-loss measures or singular reference-law
normalization is asserted.

The outstanding task is to combine the fine density source in SBN2.3,
the coarse source in SBN3.1, and the signed secant/collision fluxes using
actual density-drop intervals or another justified localization. Both the
outer flux and the combined interior flux are material. This note does
not pay NDP4, prove a uniform density-power bound, or resolve the target.
