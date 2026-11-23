# HPE35 — Higher posterior powers in the complete binary jump current

20 November 2026. Author: `/root/original_law`.
**Written auxiliary estimate; independent review requested.** The exact
unrestricted theorem remains open.

This is a full-mark extension of PBS29's rare-posterior square. For any fixed
q>=2, a symmetric concave binary entropy with curvature vanishing to order
q-2 at both pure faces has coefficient debit proportional to the q-th
posterior minority power. Its value still measures ordinary minority mass,
and its original-density slopes remain bounded by one. The existing SHS34
calibration has an O(alpha) exceptional-posterior term that this change of
entropy does not erase.

Complete exact predecessors read: PBS29,
`research/2026-11-18-morning-continuation/notes/native_positive_brier_square_and_prior_heat.md`,
`208b71a3c871059dfeadddb36c26dec525af736c`; TBC29 v2,
`research/2026-11-18-morning-continuation/notes/native_tilted_brier_and_censored_powers.md`,
`5c0f2fe296957d756381e9d19f37266c2c11f01a`; and the exact NMP34 statement of
SHS34's available calibration,
`duality_calibrated_native_majority_sender_purification.md`,
`75902ae8b2e1f86589aef94864a9748420ce5ddd`.
TBC's censored small powers are different entropy functions. The estimates
below are derived directly, with no unbounded endpoint gradients.

## 1. One observed original pair and the full marked row

Fix positive observed subdensities rho_0,rho_1 on full phase space. They are
convolutions of the actual original colour measures by ONE positive kernel
K_h, at a fixed observation age h>0. Put

    P=rho_0+rho_1,      p=rho_1/P,      U=p(1-p),
    nu(dw)=|w|^(-d-sigma)dw,             0<sigma<2.

Assume the physical source coefficients A_i(z,w) are conditional averages
of the actual original marked rows under this same observation. They are
even in w, are at least ell>0, and have contrast at most R at every fixed
mark. A deterministic common coefficient previously subtracted by the
physical/auxiliary commutator does not affect their difference. The source
labels before conditioning are bounded in a common interval of length R.

For the physical velocity mark direction D, assume exactly PBS's small
translation comparison

    exp(-L eta)<=K_h(z+Dw)/K_h(z)<=exp(L eta),
    eta=h^(-1/sigma)|w|<=1.                              (H1)

No large-mark likelihood-ratio bound is assumed. A constant kinetic change
of coordinates is allowed in D. The proof concerns the physical jump
current; any transport commutator, auxiliary-age face, true death, or
entrance term has to be added according to its actual equation.

## 2. An entropy with bounded slopes and higher-order pure-face flatness

For q>=2 let

    b_q=integral_0^1 [u(1-u)]^(q-2)du,
    w_q(u)=(2/b_q)[u(1-u)]^(q-2),
    H_q(p)=p-integral_0^p (p-u)w_q(u)du.                 (H2)

Then H_q is symmetric, nonnegative and concave on [0,1],

    H_q(0)=H_q(1)=0,     H_q'(0)=1,     H_q'(1)=-1,
    -H_q''=w_q.

For q=2 it is p(1-p), exactly binary Brier. Writing m=min(p,1-p),
concavity and the endpoint slopes give

    2H_q(1/2)m <= H_q(p) <= m.                           (H3)

In particular its mixing scale is still ordinary minority mass. The
homogeneous perspective T_q(rho_0,rho_1)=P H_q(p) has gradients

    f_0=H_q-p H_q',       f_1=H_q+(1-p)H_q'.              (H4)

Both lie in [0,1]. Indeed f_0'=p w_q>=0 and f_1'=-(1-p)w_q<=0,
with their respective endpoint values 0,1 and 1,0. A genuine removal of
mass therefore has debit at most that removed mass, also at atoms through
the finite secant. No exponentially growing original-coordinate slope is
introduced by this entropy.

Define the reverse Bregman gap

    D_q(p,r)=H_q(r)-H_q(p)+(p-r)H_q'(r)>=0.               (H5)

For r>p it equals integral_p^r (u-p)w_q(u)du; for r<p it equals
integral_r^p (p-u)w_q(u)du.

## 3. Exact directed and paired covariance identities

For one mark write a=(1-p)A_0+p A_1 and

    C=P U(A_1-A_0).

A prime means translation by Dw at the SAME physical time and mark.
With r=p', the directed outgoing contribution of the two original density
gradients is exactly

    sum_i rho_i A_i (f_i'-f_i)
          =P a D_q(p,p')+C[H_q'(p')-H_q'(p)].             (H6)

For example sum_i rho_i A_i f_i'
=P a[H_q(p')+(p-p')H_q'(p')]+C H_q'(p'), which verifies the identity
by subtracting the unshifted expression.

On a symmetric finite mark annulus, translation and mark reversal give the
complete integrated current

    J_q=integral integral {
          (1/2)[P a D_q(p,p')+P'a'D_q(p',p)]
                  -(1/2)(C'-C)[H_q'(p')-H_q'(p)] }nu(dw)dz.
                                                               (H7)

Only increment evenness and full-phase change of variables are used.
The common production is

    Dcommon_q=integral integral P a D_q(p,p')nu(dw)dz,     (H8)

which equals the integrated paired first term in H7. No incoming/source
symmetry is assumed.

## 4. Small marks: the retained common square pays the covariance

H1 passes to every positive convolution and to the posterior ratios. For
eta<=1 it gives

    P' comparable to P,      U' comparable to U,
    |p'-p|<=C_L eta U,
    |C'-C|<=C_L R eta P U.                              (H9)

The last statement follows exactly as in PBS29: subtract a common
deterministic infimum from the latent coefficient at this fixed mark.
Its conditional averages lie in [0,R]; the numerator and denominator
both satisfy H1, so their difference under the shift is at most C_L R eta.
The remaining P and U factors have the same relative change bound.

Every intermediate u between p and p' has u(1-u) comparable to U, with
constants depending only on L. Thus

    D_q(p,p') and D_q(p',p)
                         comparable to w_q(p)|p'-p|^2,
    |H_q'(p')-H_q'(p)|<=C_(L,q)w_q(p)|p'-p|.             (H10)

The paired common part in H7 is at least
c_(L,q) ell P w_q(p)|p'-p|^2. Use H9--10 and Young's inequality on
the covariance term, retaining half of that complete common part. Its
negative debit is at most

    C_(L,q) (R^2/ell) eta^2 P U^2 w_q(p)
                    <=C_(L,q,ell,R) eta^2 P U^q.         (H11)

This is the higher-order improvement. It uses a paired square and does
not bound an unpaired first-order mark integral absolutely.

## 5. Large marks: a one-variable inequality retains the same power

No posterior translation bound is needed for eta>1. At a directed source
put beta=U(A_1-A_0), so |beta|<=R U, and a>=ell. Then for EVERY r in [0,1],

    a D_q(p,r)+beta[H_q'(r)-H_q'(p)]
          >=(a/2)D_q(p,r)-C_(q,ell,R) U^q.               (H12)

Here the constant can be chosen proportional to

    (2/b_q)(R^2/ell)[1+2R/ell]^(q-2).

To prove H12, use the integral formulas in H5. On the segment between p
and r, any negative contribution after retaining half the Bregman term
is bounded in magnitude by

    [|beta|-(a/2)|u-p|]_+ w_q(u).

It is supported where |u-p|<=2|beta|/a. The function u(1-u) is
1-Lipschitz, so there

    u(1-u)<=U+2|beta|/a<=[1+2R/ell]U.

The length of the negative interval is at most 2|beta|/a. Its integral
is bounded by 2 beta^2 w_max/a, proving H12. This proof works at either
pure face, for either sign of beta, and for an arbitrary distant receiver.

Apply H12 to H6, then integrate in phase and over the large marks. The
tail mass is C h^(-1), so it contributes at most

    C_(q,ell,R) h^(-1) integral P U^q dz.                 (H13)

There is no far-receiver odds factor and no mark truncation in this price.

## 6. Complete full-mark current estimate

The radial small-mark integral of eta^2 is C/h, and the large-mark mass
is also C/h. Combining H11--13 proves

    J_q >= (1/2) Dcommon_q
                   -(C_q/h) integral P[p(1-p)]^q dz
        >= (ell/2) integral integral P D_q(p,p')nu(dw)dz
                   -(C_q/h) integral P[p(1-p)]^q dz.     (H14)

The constant depends on d,sigma,L,q,ell,R and vanishes when R=0.
Independent physical blocks add their corresponding productions and
debits. All original rows and receiving marks remain in H14.

At a positive observation floor the full-annulus passage is justified
directly. The small-mark paired common and covariance integrands are
bounded by C P eta^2, using H9--10 and bounded w_q. At large marks D_q
and H_q' are bounded, and their phase integrals are controlled by total
mass and the bounded coefficients. Thus the finite-annulus paired identity
has an absolutely integrable limit. This argument does not require the
unpaired first-order terms to be absolutely integrable when sigma>=1.

In the precise physical/auxiliary setting of PBS29, the unchanged common
oblique productions remain nonnegative for this concave homogeneous
perspective. Any statement replacing the actual physical derivative by a
particular time-minus-age derivative must retain that setting's exact
commutator and all time faces. H14 itself does not create a new physical
law or supply a same-time lower mixing gain.

## 7. What the existing calibrated posterior bound actually pays

The available SHS34 calibration, as stated exactly in NMP34, is

    integral P m=alpha d+O(alpha),
    integral P|m-theta|^2<=C alpha,
    theta=alpha d/T,       d=alpha^(-kappa), 1/2<kappa<1. (H15)

The integrals here include the declared physical-time measure. Since
0<=m<=1/2 and theta is small, for every fixed q>=2 it gives only

    integral P U^q <=C_q[T theta^q+alpha].                 (H16)

Indeed m^q<=C_q(theta^q+|m-theta|^q) and
|m-theta|^q<=|m-theta|^2. The higher power improves the calibrated
rare-minority portion, but the O(alpha) exceptional-posterior contribution
persists.

That latter term cannot be improved from H15 alone. On a unit-mass abstract
posterior space put mass alpha at one fixed a in (0,1/2), and the remaining
mass at b=(theta-alpha a)/(1-alpha). For small alpha and theta/alpha tending
to infinity, 0<b<1/2. Its minority mean is exactly theta, its variance is
O(alpha), and

    integral P U^q >=alpha[a(1-a)]^q.                    (H17)

This is a calibration-only example, not an actual native PDE or observer
counterexample. It shows why simply inserting q>2 cannot claim an
o(alpha) debit. At a native exponentially fine age, C_q alpha/h remains
large. A proposed rectangle argument would also have to establish its
calibration on that entire rectangle; H15 at one observer face does not
automatically provide it elsewhere.

## 8. Exact possible use and remaining obligation

H14 is a stronger full original marked-current estimate for a new bounded-
slope entropy family. In a regime with a genuinely proved high-posterior
exceptional mass smaller than theta^q, it would improve the coefficient
price while preserving a mixing objective comparable to theta. It may also
be useful with a separately paid source control of the exceptional region.

No such improvement is proved here for the unrestricted native experiment.
The current remaining obligation is to pay that exceptional-posterior
portion by an actual original source resource, or to supply another
same-time full-phase comparison with its real observer/current ledger.
Changing the entropy does not remove those source and timing requirements.
