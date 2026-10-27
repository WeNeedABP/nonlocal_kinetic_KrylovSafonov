# The fresh Gaussian receiver bound also holds for the full kinetic copy

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete auxiliary candidate; independent reconstruction requested.
This extends GFP from a position-only observer to the full-phase standard
reflected copy used in SFC/NBM. The receiving prior is fresh and is not
asserted to remain a product under actual evolution.

Inputs: GFP's Gaussian derivative/pairing argument; ISS's relative first,
second, and mixed derivatives of the standard additive kinetic density;
and the original signed old-posterior current identity.

## FPG1. Statement

Let X have an arbitrary probability law supported in a ball of radius B
about some fixed spatial point. Let F=F(X) take values in [0,1], with no
continuity or modulus assumed. Independently of (X,F), let

    V~N(0,tau Id),  tau>0.

Observe the FULL phase

    O_h=(X,V)+G_h,

where G_h has the standard reflected free kinetic stable density k_h of
SFC, with one fixed positive stable amplitude. Its position and velocity
scales are h^((1+sigma)/sigma) and h^(1/sigma), respectively. Let p_h,q_h,m_h
be the observed density, colored density, and old posterior.

Allow any predictable-at-current-state, increment-even multiplier
k(X,V,w) between fixed positive stable bounds; it may depend arbitrarily
on X,V and w. Define the passive physical current using the conditional
copy k_h(o-(X,V)), and its absolute channel budget exactly as in GFP/OVP.
The absolute value is taken after the even-mark pairing, before summing
the Gaussian-current channels and directions. The same estimates also
bound the absolute value of the direct physical current.

There is a structural constant C such that at EVERY h>0,

    B_abs(h)<=C tau^(-sigma/2).                          (FPG1.1)

For h>=C B^(sigma/(1+sigma)),

    B_abs(h)<=C B Var(F) h^(-2-1/sigma).                 (FPG1.2)

Consequently, with R=B/tau^((1+sigma)/2),

    integral_0^infinity B_abs(h)dh
       <=C R^(sigma/(2sigma+1))       if R<=1,
       <=C[1+R^(sigma/(1+sigma))]     if R>=1.           (FPG1.3)

In particular the full passive budget tends to zero as tau tends to
infinity, for a fixed bounded spatial prior. This is now in the exact
full-phase observation geometry of SFC, without changing its directed
physical/auxiliary balance.

As in GFP, an immutable binary label I can replace F if F(X)=E[I|X], V is
independent of I conditionally on X, and the physical kernel is the same
function of (X,V) for the two labels. The posterior and passive current
are linear in I before taking their quadratic perspective, so this
conditional-mean replacement is exact.

## FPG2. The fine bound uses the actual Gaussian velocity coordinate

Regard (X,F,G_h) as hidden, and write the observed velocity as V+G_h^v,
where V is the independent Gaussian. Differentiation in observed velocity
has the Gaussian score S=-V/tau. Conditional covariance and quotient
identities therefore give

    integral p_h |grad_(o_v) m_h|^4<=C tau^(-2),
    integral p_h |D_(o_v)^2 m_h|^2<=C tau^(-2).         (FPG2.1)

For clarity, the first derivative is E[(F-m)S|O]. The second derivative
contains the centered Gaussian Hessian V tensor V/tau^2-Id/tau and the
two products of the first derivative with E[S|O]. Conditional Jensen,
Gaussian fourth moments, and Holder prove the displayed estimates. They
are independent of the law of X and of the stable copy, including its
correlation between position and velocity.

For the old-posterior first variation

    psi_F(o)=2F m_h(o)-m_h(o)^2,

the same calculation gives an L2 Hessian bound C/tau under the TRUE joint
law of (F,O). Translating only observed velocity by a vector w corresponds
to translating the independent Gaussian V in that joint law, with Gaussian
likelihood having L2 norm exp(|w|^2/(2tau)). Integrating the Hessian along
the two line segments in the centered second difference gives

    E|psi_F(O+(0,w))+psi_F(O-(0,w))-2psi_F(O)|
                                 <=C min(1,|w|^2/tau).  (FPG2.2)

For |w|<=sqrt(tau) the Gaussian exponential factor is bounded; for larger
w use 0<=F,m<=1. The physical multiplier may depend on the actual V, so
first use its statewise evenness to form this second difference, and only
then use its upper stable envelope. No false independence of that
multiplier from the Gaussian coordinate is used. Integrating
min(1,|w|^2/tau) against the stable mark measure proves FPG1.1. The same
argument under the Gaussian-current disintegration gives its stated
absolute channel version, as in GFP.

## FPG3. Fold the Gaussian only for posterior estimates

Define

    l_h(x,v)=integral k_h(x,v-a) gamma_tau(a)da.

The marginal posterior is exactly that of the compact spatial prior
shifted by (X,0) through l_h. Convolution preserves every relative
derivative bound of k_h. In particular, with

    L=h^((1+sigma)/sigma),  r=h^(1/sigma),

one has

    |grad_x l_h|<=C L^(-1)l_h,
    |grad_v l_h|<=C r^(-1)l_h,
    |D_x D_v l_h|<=C (L r)^(-1)l_h.

After subtracting the spatial center, |X|<=B. When B/L is bounded by a
sufficiently small fixed constant, the corresponding spatial translation
ratios are bounded above and below. Subtracting the constant hidden-color
mean mu=E F and the density at X=0 in the posterior numerator yields

    ||m_h-mu||_infinity<=C B sqrt(Var(F))/L,
    ||grad_v m_h||_infinity
                                <=C B sqrt(Var(F))/(L r). (FPG3.1)

For the second estimate use the mixed derivative bound in the numerator
and the first derivative of the denominator. These constants are uniform
in tau, because the relative bounds were inherited from k_h before the
Gaussian convolution. Enlarging the threshold constant covers the stated
h range in FPG1.2.

The effective density l_h is used ONLY to estimate the posterior. It is
not substituted for the original conditional copy in a current whose
multiplier depends on the hidden actual V.

## FPG4. Pair the original physical current

Use the exact signed identity with

    a=k_h(o-(X,V)), b=k_h(o+(0,w)-(X,V)),
    delta=m_h(o)-m_h(o+(0,w)).

Its integrand is one half of the actual multiplier times
`(b-a) delta [2F-m_h(o)-m_h(o+(0,w))]`. The original copy's vertical score
and positivity give

    |a-b|<=C min(1,|w|/r)(a+b),
    |delta|<=C (B/L)sqrt(Var(F)) min(1,|w|/r).

The second uses both estimates in FPG3.1. Also the final color bracket is
bounded by 2|F-mu|+C(B/L)sqrt(Var(F)). Integrating a+b over o for each hidden
(X,V), then integrating the prior, costs at most C sqrt(Var(F)). The
remaining stable mark integral is

    integral min(1,|w|^2/r^2)nu_sigma(dw)=C r^(-sigma).

Therefore

    B_abs(h)<=C (B/L)Var(F) r^(-sigma)
             =C B Var(F) h^(-2-1/sigma),

including the absolute channel disintegration. This proves FPG1.2 without
assuming compact support of the actual Gaussian velocities.

## FPG5. Integrate and retain the actual-evolution boundary

The elementary balance between the constant fine bound tau^(-sigma/2)
and the coarse bound B h^(-2-1/sigma), starting at the fixed coarse
threshold B^(sigma/(1+sigma)), is exactly GFP's calculation. It gives
FPG1.3 with the two stated regimes. The case B=0 is trivial because the
color is constant; limits cover arbitrarily small positive B.

FGR supplies genuine fresh Gaussian velocity receiver populations to which
this result applies. What remains unpaid is their later physical
evolution. In particular, FPG does not imply that an arbitrary actual
prior has a small full passive budget, and it does not justify suppressing
the birth/source and boundary terms of a renewal identity. The benefit of
this extension is precise: a valid receiver argument can now use the SAME
full-phase stable copy on both sides, with SFC's exact transport signs and
NBM's already audited microscopic estimates.
