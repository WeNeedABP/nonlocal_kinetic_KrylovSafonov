# Gaussian smoothing of the canonical core entropy

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete auxiliary identities, author checked; separate review
pending.** The scalar bounded entropy supplies a real auxiliary Fisher
budget. The physical tail-flux remainder is retained and no projected
occupation estimate is asserted.

Dependencies: CEF at `566b2c58decb6ed11a54b7565b21ce2545917aaa`, KCD at
`229a68176fc838d571f38f267014a5e4cc9a6e47`, and the compatible normalized
score construction in RKC. The Gaussian smoothing parameter a below is a
spatial variance, not a spatial length.

## GCE1 — Bounded entropy and its exact heat defect

Work in one spatial and velocity dimension. Let mu be a nonzero finite
positive measure, of mass at most one, on (y,v). For a>0 use

    G_a(z)=(2 pi a)^(-1/2) exp(-z^2/(2a)),
    m(a,x)=integral G_a(x-y)dmu(y,v),
    F(a,x,b,r)=integral psi((v-b)/r)G_a(x-y)dmu(y,v),
    Z(a,x,r)=max_b F(a,x,b,r),    q=Z/m.

The profile psi is the smooth, even, nonnegative, decreasing compact bump
in KCD/CEF, normalized by psi(0)=1. Thus 0<=q<=1. Fix a smooth convex
increasing function eta on [0,1], with eta=eta'=0 below a threshold q_core<1
chosen sufficiently high for the canonical unique branch in CEF1.
All constants below may depend on this fixed profile and cutoff.

On the support of eta or its derivatives, the maximum has the unique
nondegenerate center b. Write

    D=-F_bb>0,        R=F_xb^2/(2D)=D b_x^2/2.

All a,x derivatives of F in these formulas hold b,r fixed. The envelope
and implicit identities give

    Z_a=F_a=F_xx/2,
    Z_xx=F_xx-F_xb^2/F_bb,
    Z_a-Z_xx/2=-R.                              (GCE1.1)

Since m_a=m_xx/2, the exact local entropy identity is

    partial_a[m eta(q)]-(1/2)partial_xx[m eta(q)]
       =-eta'(q)R-(1/2)m eta''(q)q_x^2.          (GCE1.2)

The cutoff may be chosen flat at its lower threshold. Extending m eta(q)
by zero below that threshold is then legitimate without selecting a root
through multimodal points. On the active region the source is smooth in
x,a and the branch is unique. The same identity follows by a smaller
supported cutoff and a limit when a threshold touches a branch boundary.

Set

    E(a,r)=integral_R m(a,x)eta(q(a,x,r))dx,
    H(a,r)=integral_R[eta'(q)D b_x^2/2
                         +m eta''(q)q_x^2/2]dx.

Then

    partial_a E=-H<=0,
    0<=E(a,r)<=eta(1)||mu||,
    integral_(a_1)^(a_2) H(a,r)da<=eta(1)||mu||. (GCE1.3)

One can first integrate over finite intervals with cutoffs. The spatial
entropy flux is integrable: m_x and Z_x are bounded in absolute integral
by fixed multiples of ||G_a'||_1||mu||, while eta and eta' are bounded.
Thus the boundary terms vanish along cutoffs. This is a genuine bounded
core entropy, rather than the possibly divergent differential entropy of
the full phase-space law. The assertion fixes r throughout the a integral.

## GCE2 — The exact positive radius derivative

Write psi_r(z)=psi(z/r) and

    K(a,x,r)=-integral (v-b)psi'_r(v-b)G_a(x-y)dmu>=0.

Primes on psi_r denote its velocity derivative. Since psi is radially
nonincreasing, the sign is nonnegative. Score stationarity eliminates the
center derivative also when r varies, and yields

    partial_r Z=K/r,
    partial_r E=(1/r)integral eta'(q)K dx>=0.      (GCE2.1)

The profile has the uniform comparison

    -z psi'(z)<=C[1-psi(z)].

Near zero both sides are quadratic, away from zero the denominator is
positive on a compact set, and outside the support the numerator is zero.
Consequently, on the high-core branch,

    0<=K<=C m(1-q),       c m/r^2<=D<=C m/r^2.   (GCE2.2)

The D comparison uses the same core-dominates-curvature argument as CEF1.
In particular,

    K^2/D<=C r^2(1-q)K.                         (GCE2.3)

The radius monotonicity is useful bookkeeping, but does not by itself
bound a diagonal heat budget. Along a chosen increasing curve a=a(r),

    dE(a(r),r)/dr=E_r-a'(r)H.

Both terms on the right can be positive in magnitude. One cannot bound
integral a'(r)H dr by the entropy range without retaining integral E_r dr.

## GCE3 — Exact physical-time transport at a fixed Gaussian variance

Now let mu_t be an actual forward kinetic law with finite first velocity
moment and the weak/AC regularity needed for the displayed chain rules.
It may have nonnegative bounded killing k<=Q. Set

    j=integral v G_a(x-y)dmu_t,      J=j-bm,
    M=integral (v-b)psi_r(v-b)G_a(x-y)dmu_t,
    C=integral G_a[L psi_r(v-b)-k psi_r(v-b)]dmu_t,
    a_0=integral k G_a dmu_t.

Here L is the actually retained generator, and C is its actual collision
plus killing source. At a score-stationary branch,

    Z_t+(bZ)_x=C-M_x+K b_x,       m_t+(bm)_x=-J_x-a_0.

For A(q)=q eta'(q)-eta(q), direct differentiation gives

    partial_t[m eta(q)]
      +partial_x[bm eta(q)+eta'(q)M-A(q)J]
       =eta'(q)C+eta'(q)K b_x
          +eta''(q)(M-qJ)q_x+A(q)a_0.          (GCE3.1)

In particular,

    M-qJ=m Cov_(a,t,x)(V,psi_r(V-b)).            (GCE3.2)

This is the full physical remainder. Gaussian smoothing has no uniform
pointwise logarithmic derivative bound, so the polynomial-kernel KCD/CEF
pointwise r/delta transport estimate cannot be copied into this setting.
The exact entropy identity replaces that step.

The first moment is used for j,J and the spatial entropy flux. If a full
stable law lacks that moment, this physical identity is not asserted for
it without localization. The actual large-jump killed family from AEK
provides the finite moments needed here. As in KCD, its retained collision
plus killing action on the nonnegative profile is bounded above by the
full-generator action, without double counting large-jump loss.

For fixed t,r,a, assume the first-moment fluxes are integrable and spatial
boundary terms vanish under cutoffs. Integration gives the corresponding
exact formula for partial_t E. The cutoff supported on the canonical
branch avoids any unproved arbitrary-center trace or branch-switch term.

## GCE4 — What the heat budget actually absorbs

Suppose in addition that the conditional velocity variance S is finite.
Since 0<=psi<=1 and E psi=q,

    |M-qJ|^2/m<=m S q(1-q)<=m S(1-q).            (GCE4.1)

For every theta>0, Young's inequality applied separately to the two
physical transport terms gives

    integral[eta' K b_x+eta''(M-qJ)q_x]dx
      <=theta H
        +(C/theta)integral m eta''(q)(1-q)S dx
        +(C r^3(1-q_core)/theta) E_r.              (GCE4.2)

The last term uses K^2/D<=C r^2(1-q)K and GCE2.1. The constants absorb
harmless numerical Young factors; q_core is the fixed core threshold.

Thus, when the full-profile collision inequality from KCD applies,

    E_t+theta E_a
      <=-c lambda r^(-sigma) integral eta'(q)m dx
         +(C/theta)integral m eta''(q)(1-q)S dx
         +(C r^3(1-q_core)/theta)E_r
         +integral A(q)a_0 dx.                 (GCE4.3)

For ordinary bounded killing, the last term is at most a fixed multiple
of Q integral_active m and can be absorbed for sufficiently small r.
For the actual large-jump killed law the comparison described in GCE3
has already placed its nonnegative-profile loss inside the favorable
collision bound; the relative normalization cost remains as displayed.

At natural kinetic smoothing speed theta proportional to r^(2+sigma),
the E_r coefficient is proportional to r^(1-sigma), the stable velocity
scale drift. This is an exact available reorganization of the center
compression term. The second term retains the full conditional variance.
Rare far velocity tails can make S/r^2 arbitrarily large while q is
arbitrarily close to one. Neither score stationarity nor the bounded
entropy E removes that obstruction.

## GCE5 — Exact limit of the result

At every fixed r, GCE1 supplies a bounded positive auxiliary smoothing
Fisher budget, including a separate center-gradient square. GCE2 gives
its monotone velocity-radius reservoir, and GCE3 identifies the exact
physical flux that must be paired with that budget. GCE4 rigorously pays
the center-gradient term by a radius drift, while isolating the remaining
tail covariance.

To combine scales one must justify the chosen a,r transport and control
that covariance or retain its sign. Bounding it only through the existing
quadratic interaction produces the same nonuniform density/scale cost as
CEF. No summable core-entry estimate, projected uniform integrability, or
Holder estimate is proved here.
