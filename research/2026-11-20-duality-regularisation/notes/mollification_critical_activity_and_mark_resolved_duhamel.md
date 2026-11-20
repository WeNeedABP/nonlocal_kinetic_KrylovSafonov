# Critical activity and a mark-resolved kinetic Duhamel estimate

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **CAD34**, version 1.
Status: complete auxiliary estimate; author reconstruction, independent review requested.

The exact target is still open. This theorem weakens yesterday's finite total
activity premise and records an exact compactness criterion. It does not claim
that arbitrary stable-comparable rows satisfy that criterion.

## 1. Actual coefficient source and signed-source version

Fix `0<sigma<2`, `0<H<=1`, and a constant reference intensity u>0. On one
original conservative kinetic law with total mass M, let q(t,omega,w) be its
bounded predictable increment-even row. Use `nu(dw)=|w|^(-d-sigma)dw`.
For `0<=delta<=sigma`, put

    A_delta=E integral_0^H integral
                min(|w|^delta,1)|q-u| nu(dw)dt,                    (A1)

with weight one when delta=0. Constants may depend on the structural bounds,
d, sigma, u, delta and any displayed exponent, but not row regularity.

More generally define the actual signed source measure

    R(dt,dz,dw)=E[(q-u)delta_(Z_(t-))(dz)]nu(dw)dt.                 (A2)

It is sigma-finite; its weighted variation can be strictly smaller than the
right side of (A1) when histories cancel after conditioning on their actual
source state. Every result below holds with

    N_delta(R)=integral min(|w|^delta,1)d|R|                       (A3)

in place of A_delta for any signed mark source R in the exact forward
equation. This keeps a genuine signed source cancellation before taking
variation. It is not permission to replace the current source by an
independently selected or differently conditioned row.

Write Theta_tau and p_tau for the constant-u kinetic shift and kernel as in
SCT34, `mollification_source_paid_carre_current_transfer.md`. The original
coefficient source has the centred Duhamel image

    D_R(t,y)=(1/2) integral_(r<t) integral
       delta^2_( (t-r)w,w ) p_(t-r)(y-Theta_(t-r)z) R(dr,dz,dw),   (A4)

where `delta^2_e p=p(.+e)+p(.-e)-2p`. All source and receiving centres are
retained. Initially interpret (A4) on finite mark annuli; the estimates below
justify the asserted norm limits.

The actual occupation measure satisfies

    mu_t=S_t^*mu_0+D_R(t,.)                                     (A5)

in spacetime distributions, whenever the right side is defined as below.
One may first use a positive terminal-age buffer in the original martingale
identity, then remove it using the proved L1 domination. The compensated
small-mark convention and evenness give exactly the factor one half in
(A4). A finite signed true-exit, birth or killing source may be added with
its literal total variation; no artificial stopped-point mass is substituted.

## 2. Exact age integration at the critical mark power

Let `Q=d(1+2/sigma)`. Scaling and two derivatives of the constant kernel give

    ||delta^2_(tau w,w) p_tau||_p
       <= C_p tau^(-Q(1-1/p)) min(1,|w|^2tau^(-2/sigma)).         (A6)

The mixed spatial-difference bound has the additional factor
`min(1,|h|tau^(-1-1/sigma))`. These follow from the same conditional-Gaussian
derivative proof recorded in SCT34 Section 2.

In particular, integrating (A6) at p=1 and splitting at tau=|w|^sigma,

    integral_0^H ||delta^2_(tau w,w)p_tau||_1 dtau
          <= C min(H,|w|^sigma).                                (A7)

The tail integral is finite because `2/sigma>1`. Replacing the exact minimum
by `|w|^sigma/tau` would introduce a false logarithmic divergence here.

Consequently `N_sigma(R)<infinity` suffices for the existence of D_R as an
L1 spacetime density, with

    ||D_R||_L1 <= C N_sigma(R).                                 (A8)

For the actual source (A2), (A5) therefore proves absolute continuity of the
phase-time occupation under A_sigma<infinity. This does not assert density
at every prescribed terminal time, nor a uniform-in-kernel power norm from
the critical bound alone.

## 3. Strong subcritical endpoint from exact mark scaling

For `0<delta<sigma`, set

    p_delta(Q)=(Q+1)/(Q+delta/sigma),                             (A9)

so `1<p_delta<1+1/Q`. For a fixed mark w of size r<=1, substitute
`tau=r^sigma a` in the p-th power of (A6). The time integral from zero
to infinity is finite when `p<1+1/Q`: at zero one needs
`Q(p-1)<1`, and at infinity the extra second difference gives
`Q(p-1)+2p/sigma>1`. Thus

    ||1_(0<tau<H)delta^2_(tau w,w)p_tau||_(Lp(dtau dy))
          <= C_p r^[sigma(1-Q(p-1))/p].                          (A10)

At p=p_delta the exponent is exactly delta. For |w|>1 use the bounded
time horizon and the ordinary kernel estimate. Minkowski over the actual
signed source, with its ballistic shear of Jacobian one, proves

    ||D_R||_(Lp_delta((0,H) times phase)) <= C_delta N_delta(R). (A11)

Unlike a crude age-power interpolation, the mark-resolved calculation gives
the **strong endpoint** p_delta when delta>0. Its constant may diverge as
delta decreases to zero. At delta=0 the known weak endpoint
`1+1/Q` from the finite-activity theorem remains the correct stated scope.

The initial population separately satisfies

    ||S_t^*mu_0||_(Lp((0,H) times phase))
        <= C_p M H^([1-Q(p-1)]/p),    1<=p<1+1/Q.                (A12)

Combining (A11)--(A12) gives the full occupation estimate. The source term's
H dependence has not been silently replaced by a normalized probability
activity; A_delta is the actual integral over the given horizon.

## 4. An exact spatial translation modulus

Put `b_h=|h|^(sigma/(1+sigma))`. The product of the two difference bounds is

    ||Delta_h^x delta^2_(tau w,w)p_tau||_1
       <= C min(1,(b_h/tau)^(1+1/sigma))
               min(1,(|w|^sigma/tau)^(2/sigma)).                 (A13)

Both powers exceed one. Integrating in tau is therefore bounded by
`C min(H,b_h,|w|^sigma)`: use whichever of the two factors has the smaller
transition age and integrate its tail. Hence

    ||Delta_h^x D_R||_(L1((0,H) times phase))
       <= C integral min(H,b_h,|w|^sigma)d|R|.                   (A14)

For the actual occupation,

    ||Delta_h^x rho||_L1
       <= C M min(H,b_h)
          + C integral min(H,b_h,|w|^sigma)d|R|.                 (A15)

This is a same-source, mark-resolved modulus; it can be more informative
than a single scalar activity bound. Interpolating the minimum gives, for
`0<=delta<sigma`,

    ||Delta_h^x D_R||_L1
       <= C N_delta(R) |h|^[(sigma-delta)/(1+sigma)]             (A16)

for |h|<=1. At delta=sigma, dominated convergence in (A14) still proves a
qualitative translation modulus for each finite critical-activity source.

For a family R_n, a sufficient **uniform** compactness hypothesis is

    sup_n N_sigma(R_n)<infinity,
    lim_(epsilon down 0) sup_n integral_(|w|<=epsilon)
                                      |w|^sigma d|R_n|=0.      (A17)

Indeed small marks are paid by the second line, and on |w|>epsilon the
second term of (A15) is at most
`C b_h epsilon^(-sigma) sup_n N_sigma(R_n)` for epsilon<=1. Large receiving
marks remain included. Translation control alone is local compactness;
global L1 compactness additionally requires the actual time/space tightness.
No such tightness is asserted solely from (A17).

## 5. Stronger spatial projection

Integrate (A4) in output velocity. Its kernel is

    delta^2_((t-r)w) k_(t-r)(x-x_r-(t-r)v_r),                    (A18)

where k_tau is the isotropic stable spatial kernel with scale
`tau^(1+1/sigma)`. The original receiving and sending velocities appear
inside the common ballistic shift; they are not replaced by independent
velocity data.

All conclusions (A7)--(A17) hold for this spatial projection, replacing

    Q by Q_X=d(1+1/sigma)

in the Lp exponents. In particular

    p_delta^X=(Q_X+1)/(Q_X+delta/sigma)

is the strong spatial spacetime exponent under N_delta<infinity,
0<delta<sigma. The critical compactness modulus is still (A15).

## 6. Native use and its exact remaining obligation

Yesterday's source-paid finite-activity theorem, blob
`8496f62ba3df9bcec168bef774eea1199727b2ae`, and projected corollary,
blob `70ad0bc556b6cc7a1e25472488fcf9438e8fa359`, prove the case delta=0
with a same-history source payment. They were read completely. CAD34 keeps
their actual source and full receiving centres, but adds critical weighted
activity, the strong intermediate endpoints, and the exact modulus (A14).

For a bounded arbitrary row difference, the raw critical integral is

    integral_(|w|<1) |w|^sigma nu(dw)
       = |S^(d-1)| integral_0^1 dr/r = infinity.                 (A19)

Thus ellipticity alone does not supply A_sigma, and bounded N_sigma alone
does not supply the uniform tail condition in (A17). Individual-row source
budgets refuted in prior SFI/VHC diagnostics must not be reinstated under
this weaker notation.

The signed-source version (A3) can exploit actual cancellation already
present in a row/field current before variation. For the coloured mild
identity in SCT34, its unpaid source is precisely
`E[g(q-u)delta_Z]nu dt`; its variation is not controlled by the feature
carré energy. The separate source-paid current `q delta g delta phi`
has the unconditional positive regularity proved in SCT34, but cannot
replace this coloured row term. A concrete next test is to establish
(A17), or an explicitly weaker signed shell estimate sufficient for
(A14), for the **complete** native coloured residual after its favorable
source and posterior terms are retained. No such estimate is claimed here.
