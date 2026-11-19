# A sheared Bessel observation: exact transport cancellation and the remaining flux mismatch

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: exact identities, a source estimate inherited through a linear
change of variables, and a reconstructed carrier obstruction. Independent
audit requested. No coercive inequality for the full collision is claimed.

The point is to move the observation relative to the original law. Merely
shearing the entire law and all labels would leave its entropy unchanged
and would not remove the principal transport difficulty.

## 1. Three densities and the sheared kernel

Keep `0<b<1`, `m>0`, and the probability Bessel kernel Psi_m fixed, with
multiplier `(1+|eta|^2/(2m))^(-b)`. For a real parameter l, define

    J_l f(x,v)=integral Psi_m(w) f(x+l w,v-w)dw.             (T1)

The added observation noise is `(-l W,W)`. Every J_l is a positive,
mass-preserving, self-adjoint phase convolution; self-adjointness follows
from evenness of Psi_m. A direct differentiation gives

    partial_l J_l f=[T,J_l]f,
    T=partial_t+v.grad_x.                                  (T2)

Indeed both sides of (T2) are `integral Psi_m(w) w.grad_x
f(x+l w,v-w)dw`. The derivative is interpreted on smooth tests first.

Let `S_h=G_(Q_p(h))*`, p>=1, be the Gaussian covariance in the fixed-pair
ledger, and fix kappa>0. At each h put

    u_h=S_h mu,
    g_h=J_0 u_h,
    z_h=J_(kappa h) u_h,
    A_h g_h=S_h(A J_0 mu),
    e_h=S_h S.                                             (T3)

The original positive-matrix representation is

    T mu=c_m D_v D_v:(A J_0 mu)+S.

Thus A_h remains a bounded elliptic passive label relative to g_h.
It is not, merely by its definition, a bounded label relative to z_h.

Write B_h=Q_p'(h)/2 and retain the Gaussian physical commutator

    C_h=h^(p+1)Delta_x-h^p D_x.D_v
       =div(Cmat_h grad),
    Cmat_h=[[h^(p+1) I,-h^p I/2],[-h^p I/2,0]].              (T4)

The exact physical equations are

    T u_h=c_m D_v D_v:(A_h g_h)+C_h u_h+e_h,
    T z_h=c_m D_v D_v:J_(kappa h)(A_h g_h)+C_h z_h
                         +partial_l J_l u_h|_(l=kappa h)
                         +J_(kappa h)e_h.                 (T5)

The auxiliary equations at fixed physical time are

    partial_h u_h=div(B_h grad u_h),
    partial_h z_h=div(B_h grad z_h)
                  +kappa partial_l J_l u_h|_(l=kappa h).  (T6)

All phase convolutions commute with the constant-coefficient derivatives
in these formulas. The same moving-observation term occurs in (T5) and
(T6), with the displayed factor kappa. This is the useful cancellation.

## 2. Exact entropy rectangle before estimating the matrix flux

Use `eta(z)=(1+z)log(1+z)-z`, q>1, and any positive C1 weight w(h).
Set

    r=u_h/z_h,
    Phi_h=integral [eta(z_h)+w(h)u_h^q z_h^(1-q)],
    P_q(h)=integral z_h r^q,
    F_u=wq r^(q-1),
    F_z=log(1+z_h)-w(q-1)r^q,
    U_h=F_u+J_(kappa h)F_z.                                (T7)

The common Hessian tensor is

    M_h=grad z_h tensor grad z_h/(1+z_h)
               +wq(q-1)z_h r^(q-2)grad r tensor grad r.    (T8)

As in the fixed-pair ledger, the following identities are asserted first
for smooth data with enough decay for the physical integrations by parts.
All arbitrary-prior assertions below concern the separate auxiliary
comparisons and source bounds, not an automatic weak physical chain rule.

Put `R_h=integral F_z partial_l J_l u_h|_(l=kappa h)`. Then

    partial_t Phi_h
       =c_m integral A_h g_h:D_v D_v U_h
            -integral Cmat_h:M_h+R_h+<e_h,U_h>,             (T9)
    partial_h Phi_h
       =-integral B_h:M_h+w'(h)P_q(h)+kappa R_h.            (T10)

Subtracting exactly cancels the potential transport term:

    partial_t Phi_h-(1/kappa)partial_h Phi_h
       =c_m integral A_h g_h:D_v D_v U_h
         +integral [(1/kappa)B_h-Cmat_h]:M_h
         -(w'(h)/kappa)P_q(h)+<e_h,U_h>.                   (T11)

For an increasing weight, its reaction has a FAVORABLE sign in (T11).
It has not been estimated separately by a nonintegrable absolute clock.
The fine auxiliary face of a rectangle for the operator
`partial_t-(1/kappa)partial_h` has the useful entropy sign.

## 3. The explicit Schur target

For kappa>p+2, define

    a0=1-(p+2)/kappa>0,
    b0=[1-(p+1)/kappa]/2,
    c0=p/(2kappa).

The matrix `Cmat_h-B_h/kappa` has blocks

    [[a0 h^(p+1) I,-b0 h^p I],
     [-b0 h^p I,-c0 h^(p-1) I]].                           (T12)

Consequently, for any number a satisfying

    a>c0+b0^2/a0,                                         (T13)

the matrix

    Cmat_h-B_h/kappa+a h^(p-1)P_v

is positive definite and controls
`h^(p+1)|xi|^2+h^(p-1)|eta|^2`, with constants depending only on p,
kappa, and the strict margin in (T13). This is direct completion of
the square in the x block.

Therefore an estimate of the ACTUAL signed collision term of the form

    c_m integral A_h g_h:D_v D_v U_h
       <=-a h^(p-1) integral (M_h)_(vv)+paid errors         (T14)

would give a coercive rectangle through (T11), together with the favorable
weight reaction. Equation (T14) is a precise unproved obligation, not a
consequence of ellipticity alone. One may multiply the Gaussian covariance
by a fixed small positive amplitude; B_h and Cmat_h then acquire that
same amplitude, reducing the required constant in (T13). The physical
coercivity and all auxiliary comparison constants must then be tracked
with that amplitude. No amplitude limit is taken here.

The obstruction is not the old principal Bessel commutator: it has been
cancelled exactly in (T11). It is the different physical flux carrier g_h,
the forecast entropy carrier z_h, and the nonlocal form of U_h.

## 4. The sharp comparison and common signed source still work

The shear observation acts on the d-dimensional subspace with direction
`E_l w=(-l w,w)`. Direct inversion of Q_p gives, at l=kappa h,

    E_l^T Q_p(h)^(-1) E_l
      =a_kappa h^(-p) I,
    a_kappa=kappa^2-2kappa+2>0.                            (T15)

After an invertible linear change of phase coordinates which makes this
the velocity subspace, disintegration of the Gaussian leaves conditional
covariance `epsilon_h^2 I` along it, where

    epsilon_h=h^(p/2)/sqrt(a_kappa).                        (T16)

The reciprocal-kernel theorem in `root_bessel_reciprocal_source_bound.md`,
blob `16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`, therefore applies fiberwise
in those coordinates. Let

    M_m(epsilon)=integral_(|w|<=epsilon)Psi_m(w)dw.

Uniformly over every finite nonzero original prior,

    r<=C/M_m(epsilon_h),
    ||J_(kappa h)r||_infinity<=C[1+|log h|].               (T17)

Choose the SHARP critical weight

    w(h)=M_m(epsilon_h)^(q-1).                             (T18)

Then `wP_q<=C M`, where M is the original mass. Moreover the exact
common original-source test in (T7) obeys

    ||S_h^*U_h||_infinity<=C[1+|log h|]                    (T19)

for bounded M, just as in the unsheared theorem: retain one ratio in
`J_l r^q<=||r||_infinity^(q-1)J_l r`, and use the Gaussian supremum
bound for the eta derivative. This pays finite signed original sources
after h integration with no source moment assumption.

The small-ball weight in (T18) should not be replaced in every dimension
by the coarser `h^(pb(q-1))`. With alpha=2b,

    M_m(epsilon) is comparable, as epsilon tends to zero, to
       epsilon^alpha,                   alpha<d;
       epsilon^d[1+log(1/epsilon)],      alpha=d;
       epsilon^d,                       alpha>d,             (T20)

with fixed m factors in the constants. The root identified this sharp
normalization in the current run. It retains a nontrivial perspective
on thin original velocity priors also when `2b>=d`.

The observation converges weakly to J_0 mu as h tends to zero: its noise
`(-kappa h W,W)` converges to `(0,W)` and Q_p(h) tends to zero. Thus a
uniform fine-face eta estimate would concern a fixed velocity potential
and the original spatial projection, not an unblurred full-phase density.

## 5. Exponential failure of a pointwise carrier comparison

The parent noted that the remaining carrier transfer should be tested
before any Young inequality. Here is an explicit reconstruction.
Take the unit point prior at (0,0), and a unit velocity vector e. At
the point `(x,v)=(0,e)`,

    g_h(0,e)=integral Psi_m(w)G_(Q_p(h))(0,e-w)dw,
    z_h(0,e)=integral Psi_m(w)G_(Q_p(h))(kappa h w,e-w)dw.

Since Psi_m has a strictly positive continuous lower bound near e,
integration over `|w-e|<=h^(p/2)` gives

    g_h(0,e)>=c h^(-d(p+1)+pd/2).                          (T21)

For the second Gaussian its exponent is one half h^(-p) times

    kappa^2|w|^2+2kappa w.(e-w)+2|e-w|^2.

The minimum over w equals `kappa^2/a_kappa`. Bounding the remaining
Psi integral by its total mass therefore gives

    z_h(0,e)<=C h^(-d(p+1))
                    exp[-kappa^2/(2a_kappa h^p)].          (T22)

Consequently

    g_h(0,e)/z_h(0,e)
       >=c h^(pd/2) exp[kappa^2/(2a_kappa h^p)].            (T23)

No polynomial ratio bound repairs this all-prior carrier mismatch.

## 6. The corresponding entropy transfer costs exactly h^(-p)

Retain the latent point and Bessel noise W when comparing the two
observations. The only difference is a Gaussian translation by
`(-kappa h W,0)`. The Gaussian translation entropy and data processing
give BOTH orientations of the upper bound

    D(g_h||z_h), D(z_h||g_h)
       <=M db kappa^2/(2m h^p).                            (T24)

This argument was independently communicated by `/root/kinetic_mollification`.
It uses `(Q_p^(-1))_(xx)=h^(-p-2)I`; no prior moment is required.

For the point prior the order in (T24) is sharp. Project to
`Y=x+kappa h v`. Under z_h the Bessel noise cancels, so Y is Gaussian
with covariance `a_kappa h^(p+2) I`. Under g_h it is the same Gaussian
plus independent `kappa h W`. Put

    rho_h=[b kappa^2/(m a_kappa)]h^(-p).

The Gaussian maximum-entropy inequality, applied to the latter law's
known covariance, gives

    D(g_h||z_h)
       >=(d/2)[rho_h-log(1+rho_h)].                         (T25)

Indeed data processing first reduces to the Y marginal; its quadratic
cross-entropy against the first Gaussian is explicit, and replacing its
own differential entropy by the Gaussian entropy with the same covariance
gives (T25). Thus this orientation is bounded below by c h^(-p) at small h.
All moments and differential entropies used here are finite for this
explicit Gaussian--Bessel mixture. It does not assert a moment condition
for the original general-prior estimate.

The sharp perspective and source estimates do not automatically pay
(T24)--(T25). They show why a direct reverse-relative-entropy transfer
between the two observed carriers is not a small auxiliary error.

## 7. Prior attempts that constrain a short-scale repair

Truncating the potential at variance of order h^p makes the shear comparable
to the Gaussian scale, but the omitted original jump region then has rate
of order h^(-p sigma/2), namely 1/h at `p=2/sigma`. That contribution cannot
be placed into a uniformly finite-total-variation source and forgotten.

The prior SMR note `research/2026-10-30-second-window/
flux_small_mark_matrix_entropy_reduction.md`, blob
`7ff14ed2226a827b81cd874b761d5b66d2e3f97a`, already gives a finite positive
small-mark matrix, an absorbable fourth-order observed error, and the
retained full tail and Stein transport. PCE, `root_small_power_collision_
and_age_damping.md` in that same directory, blob
`9049a156642f66b28d3d985ee4168bdec4721153`, bounds a different-row power
collision by O(q-1)/h and absorbs it using an actual recent-cohort age
damping. That age mechanism is not present for an arbitrary prior by fiat.

GSP27, `research/2026-11-17-morning-continuation/notes/
alternative_gaussian_small_mark_power_remainder_and_scale_potential.md`,
blob `094d26f47151a5b4b26024487a78dfb04cc01000`, with independent audit
`01056ac67d5b66551148c054f3e310df07190ad6`, supplies a Gaussian O(q-1)
small-mark remainder and an exact future covariance. Its shell example
also proves that the varying normalized small-mark coefficient potential
need not have a finite one-edge dr/r telescope, even for a fixed bounded
finite prior. A dynamic-potential proof must retain that changing-label
cost and use additional physical collision information to control it.

The current run's negative sharp-perspective collision calculation on a
point prior is a possible new ingredient. Extending its sign/coercivity
to the actual general prior in (T11), with the full signed tail and all
moving-label terms, is the next analytic obligation. None is bypassed by
the exact transport cancellation proved here.
