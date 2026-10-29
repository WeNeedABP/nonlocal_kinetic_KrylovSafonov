# Finite nonlocal tempering with a bounded potential

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: analytic lemma proved below; independent audit requested.
The homogeneous stationary nonlocal profile is an explicit input, not
proved in this note. The passage from the resulting finite subsolution
to an actual kinetic law is a separate superposition interface.

## NTP1. Input and conclusion

Let 1<sigma<2, p=1+sigma, and

    2<gamma<p.

Write I_sigma for the symmetric one-dimensional stable operator in v,
with any fixed positive normalization. Suppose mu>0 is a locally
integrable homogeneous stationary density for

    L=v partial_x+a(x,v) I_sigma,
    lambda<=a<=Lambda,
    I_sigma(a mu)-v partial_x mu=0                   (NTP1.1)

on all of R^2 in distributions. For x!=0 put r=|x|^(1/p), and assume

    mu(x,v)=r^(-gamma) phi(sign(x)v/r),
    F(x,v):=a(x,v)mu(x,v)=r^(-gamma) g(sign(x)v/r),

where, with fixed positive constants,

    phi(z) comparable to (1+|z|)^(-gamma),
    g(z) comparable to (1+|z|)^(-gamma),
    |g'(z)|<=C(1+|z|)^(-gamma-1),
    |g''(z)|<=C(1+|z|)^(-gamma-2).                 (NTP1.2)

Here g is C1 with locally Lipschitz derivative; the second derivative
bound may hold almost everywhere. Finite jumps of g'' are allowed.

Define the nonradial weight

    w(x,v)=sqrt((1+v^2)/(1+x^2+v^2)),
    Z=integral_R^2 w mu,
    q=Z^(-1)w mu.                                 (NTP1.3)

Then Z is finite and strictly positive, q is a probability density, and

    L*q=Bq,
    B=[I_sigma,w]F/(w mu)-v w_x/w,
    |B|<=C,
    integral Bq=0.                                (NTP1.4)

All identities in (NTP1.4) hold distributionally. In particular, if
C>=||B||_infinity, then

    nu_t=e^(-Ct)q,
    k=C+B in [0,2C],
    partial_t nu_t=L*nu_t-k nu_t                    (NTP1.5)

is an exact finite killed FPE with the correct mass balance. Thus it
fits a bounded-killing superposition construction without a singular
potential or a velocity drift.

If gamma>=(sigma+3)/2, the spatial marginal of q fails to be L2 on
every interval containing zero. For gamma=11/4, the two exponent
conditions hold whenever 7/4<sigma<2.

The initial q need not have a finite first velocity moment. This lemma
claims a finite probability density and the local integrability needed
for the FPE, not the compact initial law appearing in LSP.

## NTP2. Why this weight is finite and preserves the singularity

The profile assumptions give

    mu(x,v) comparable to (|x|^(1/p)+|v|)^(-gamma).

Near the phase origin, mu is integrable since gamma<p+1, the homogeneous
dimension. The weight is smooth, positive, at most one, and tends to
one there.

For V=|v|>=1, split the x integral into |x|<=V,
V<|x|<=V^p, and |x|>V^p. On these three regions respectively,

    integral w mu dx <= C V^(1-gamma),
    integral w mu dx <= C V^(1-gamma) log V,
    integral w mu dx <= C V^(1-gamma).

For example, in the middle region mu<=C V^(-gamma) and w<=C V/|x|;
in the last region mu<=C |x|^(-gamma/p) and w<=C V/|x|. These bounds
are integrable in V because gamma>2. For |v|<=1 the part |x|>=1 is
bounded by C |x|^(-1-gamma/p), while the remaining compact region is
covered by local integrability. This proves 0<Z<infinity.

For |x| small, integration over |v|<=|x|^(1/p), where w is bounded
below, yields

    integral q(x,v)dv>=c |x|^((1-gamma)/p).

Its square is nonintegrable at zero exactly when
2(gamma-1)>=p. No asymptotic assumption on the actual law is needed
for this statement about q.

## NTP3. Weight facts and the transport term

For fixed x, w is an even, increasing function of |v|. For every y,v,

    w(x,y)/w(x,v)<=C(1+|y-v|),                      (NTP3.1)

and, when |v|>=1,

    w(x,y)/w(x,v)<=C max(1,|y|/|v|).               (NTP3.2)

These follow by writing w=A/sqrt(A^2+x^2), A=sqrt(1+v^2): when
|y|<=|v| the ratio is at most one, and when |y|>|v| it is at most
sqrt(1+y^2)/sqrt(1+v^2).

Put ell=1+|v|. On |y-v|<=ell/4 the weight is comparable to its value
at v and

    |w_v(x,y)|<=C w(x,v)/ell,
    |w_vv(x,y)|<=C w(x,v)/ell^2.                   (NTP3.3)

These are direct derivative bounds for the displayed rational square
root. For |x|<=1 we also have the sharper estimates

    1/sqrt(2)<=w<=1,
    |w-1|<=C x^2/(1+v^2),
    |w_v|<=C x^2 |v|/(1+v^2)^2,
    |w_vv|<=C x^2/(1+v^2)^2.                     (NTP3.4)

Finally,

    w_x/w=-x/(1+x^2+v^2),
    |v w_x/w|<=1/2.                              (NTP3.5)

Thus the transport part of B is uniformly bounded even at arbitrarily
large velocities. This is the reason for confining x on the scale
1+|v| rather than multiplying by a spatial-only cutoff.

## NTP4. Commutator estimate for |x|>=1

All constants below may depend on the profile constants, gamma and
sigma. For fixed x set r=|x|^(1/p), V=|v|. The profile estimates imply

    F(x,v) comparable to (r+V)^(-gamma),
    |partial_v^j F(x,v)|<=C(r+V)^(-gamma-j), j=1,2,
    integral_R F(x,y)dy<=C r^(1-gamma).           (NTP4.1)

The commutator has the symmetric principal-value representation

    [I_sigma,w]F(v)
      =PV integral [w(v+h)-w(v)]F(v+h)|h|^(-1-sigma)dh,
                                                               (NTP4.2)

with the chosen normalization understood. Its linear subtraction is
odd and vanishes under symmetric truncation. We estimate this expression
after dividing by w(v)F(v), which is comparable to w(v)mu(v).

First suppose r>=1. On |h|<=ell/4, ell=1+V, symmetrization and
Taylor's theorem give a bound C w(v)F(v) h^2/ell^2 for the sum of the
h and -h numerators: use (NTP3.3), (NTP4.1), and r+V>=ell.
Integration contributes at most C ell^(-sigma)<=C.

On |h|>ell/4 consider two cases. If V<=2r, then F(y)/F(v)<=C for
every y. By (NTP3.1), the absolute integral is bounded by

    C integral_{|h|>1/4}(2+|h|)|h|^(-1-sigma)dh<infinity,

using sigma>1. If V>2r, then V>2 and the cutoff ell/4 is comparable
to V. Split further into |y|<=V/2 and |y|>V/2, with y=v+h.
On the first region |h| is comparable to V and w(y)<=w(v), so its
contribution is at most

    C r^(1-gamma) V^(gamma-1-sigma)
      <=C r^(-sigma)<=C,                          (NTP4.3)

where gamma<1+sigma is used. On the second region F(y)/F(v)<=C,
and (NTP3.2) bounds the weight ratio by C(1+|h|/V). Its integral is
at most C V^(-sigma)<=C. This proves

    |[I_sigma,w]F|<=C w F   for |x|>=1.            (NTP4.4)

## NTP5. Commutator estimate for |x|<=1

Now 0<r<=1 and w is uniformly comparable to one. The extra factor
x^2=r^(2p) in (NTP3.4) pays for the large conditional fibre mass
r^(1-gamma); it cannot be omitted.

If V<=2r, split at |h|=r/4. In the inner part the symmetrized numerator
is at most C x^2 F(v)h^2. Indeed, |w_v|<=C x^2 r and
|F_v|<=C F(v)/r on this region, while |w_vv|<=C x^2.
The contribution is at most C x^2 r^(2-sigma). In the outer part,
|w(y)-w(v)|<=C x^2 and F(y)/F(v)<=C, so the absolute contribution is
at most C x^2 r^(-sigma). Both are bounded, since

    x^2 r^(-sigma)=r^(2p-sigma)=r^(sigma+2)<=1.    (NTP5.1)

If V>2r, split first at |h|=V/4. In the inner part, |v+h| and
|v-h| are comparable to V. The sharper derivative bounds (NTP3.4)
and |F_v|<=C F(v)/V give a symmetrized numerator at most

    C x^2 F(v)h^2/(1+V^2)^2.

Its contribution after division by F(v) is
C x^2 V^(2-sigma)/(1+V^2)^2, uniformly bounded. In the outer part
split into |y|<=V/2 and |y|>V/2. The first contributes at most

    C x^2 r^(1-gamma) V^(gamma-1-sigma)
      <=C x^2 r^(-sigma)<=C.                      (NTP5.2)

The second contributes at most C x^2 V^(-sigma), again bounded by
(NTP5.1). These bounds prove the commutator estimate for 0<|x|<=1.
The null set x=0 can be assigned any admissible values.

All estimates are uniform under symmetric truncation of the h integral.
They therefore establish

    |[I_sigma,w]F|<=C w mu                         (NTP5.3)

almost everywhere, with an integrable majorant on the entire phase
plane. In particular, the commutator is an actual L1 function.

## NTP6. Distributional product rule and mass balance

The stationary input is distributional, and I_sigma F need not be
locally integrable as an ordinary function near the phase origin.
This does not invalidate the product rule. Apply it first to the
symmetrically truncated stable integral. The commutator has the
uniform integrable majorant (NTP5.3), and the stable operators converge
on compact smooth test functions. Passing to distributions gives

    I_sigma(wF)-w I_sigma F=[I_sigma,w]F.

Together with the distributional transport product rule and (NTP1.1),
this proves L*q=Bq. Its boundedness follows from (NTP3.5) and (NTP5.3).

To verify integral Bq=0 without assuming a finite global first
velocity moment, take chi_R(z)=chi(z/R), z=(x,v), with chi=1 on the
unit ball and zero outside the ball of radius two. Then

    integral chi_R Bq=integral q[v partial_x chi_R+a I_sigma chi_R].

The transport factor is bounded by a constant times the indicator
of R<=|z|<=2R, because |v|<=2R there. Its integral tends to zero by
q in L1. Stable scaling and the uniform C2 bounds of chi imply
||I_sigma chi_R||_infinity<=C R^(-sigma); the jump term tends to zero
as well. Dominated convergence on the left proves the claimed identity.

## NTP7. Interface to actual probability laws

This note supplies a finite density q, a bounded measurable potential
B, an exact bounded killing rate k=C+B, and the mass balance for
nu_t=e^(-Ct)q. Thus no unbounded-killing extension is needed for this
profile class. If a bounded-killing superposition lemma for the stated
nonlocal generator is established, it gives an actual conservative law
whose marginals dominate nu_t, and consequently inherit its non-L2
spatial singularity. A two-sided bounded likelihood would give marginal
comparability as well.

The stable kernel a(x,v)|h|^(-1-sigma) is increment-even and uniformly
comparable with fixed constants. The initial q is neither a two-anchor
law nor asserted smooth, and its first absolute velocity moment may
diverge. Removing a finite large-jump channel or conditioning the
initial law does not automatically preserve the marginal lower bound.
Those operations require separate arguments if desired.

This is a diagnostic for universal density/pressure routes. It supplies
no binary immutable tag and no counterexample to the exact Holder
target.
