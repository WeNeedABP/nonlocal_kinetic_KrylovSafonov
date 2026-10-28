# The inward channel can retain a positive frozen mixed current

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: explicit auxiliary probe, author checked; its cutoff/modulus
construction was also checked in discussion with `/root/mixed_current`.
This is a frozen-prior failure test for CDT, not a fixed-time actual-law
counterexample and not a refutation of the target.

## ICP1. Frozen configuration from the checked mixed-current construction

Use MC2 in `mixed_current_covariance_obstruction.md` and its separate
audit. Fix d=1, 1<sigma<2, copied horizon h=1, and additive copy
amplitude A. It provides a smooth spatial plateau F_0(x) in [0,1],
with F_0=0 near x=-2, F_0=1 near x=2, and |F_0'|<=1; the prior

    P_M=(1/4)(delta_(-2,0)+delta_(2,0)
                           +delta_(-2,M)+delta_(-2,-M));

and a residual multiplier

    k(z,w)=lambda+Delta chi(z)beta(w),

where chi equals one at z_0=(-2,0) and zero at the other three atoms,
and beta is an even smooth nonzero bump near w=+M and w=-M. All
constants M,lambda,Delta are fixed and finite. The full generator is
A+k. The exact passive current of k and F_0 at h=1 is strictly positive:

    T_k(P_M,F_0;1)=c_0>0.                             (ICP1.1)

The initial tag is I=F_0(X), with values 0,1,0,0 at the listed atoms.
The construction requires only a sufficiently large fixed contrast;
it does not vary structural parameters as alpha tends to zero.

## ICP2. A sharp tiny perturbation makes the selected marks inward

Choose nonnegative smooth cutoffs psi(x),phi(v) in [0,1]. The spatial
support of psi is compactly contained in F_0's zero plateau, and psi
is identically one near x=-2. The velocity cutoff is identically one
near zero and zero on neighborhoods of every mark in the support of
beta, hence also near +/-M. Define

    F_alpha(x,v)=F_0(x)+alpha psi(x)phi(v), 0<alpha<1.   (ICP2.1)

It lies in [0,1]. At the four prior atoms its values are alpha,1,0,0.
Thus E|F_alpha-I|=alpha/4.

Let q=d_k(z,z')=|v-v'|+|x-x'|^(1/(1+sigma)). If q<=1, the fixed
Lipschitz bounds and |x-x'|<=q^(1+sigma)<=q imply

    |F_alpha(z)-F_alpha(z')|<=(1+C alpha)q
                                        <=(1+C alpha)q^alpha.

If q>=1, the range bound gives the same estimate with constant one.
Hence the exact sharp modulus required by NBM holds with prefactor
exp(C alpha), uniformly as alpha decreases to zero.

F_0 is independent of v, so every velocity increment of F_alpha is
alpha times the increment of psi(x)phi(v). Bounded derivatives and
the stable upper bound give, at every phase point,

    Gamma_(A+k)F_alpha<=C alpha^2.                     (ICP2.2)

At every prior atom the spatial transport derivative vanishes, since
F_0 and psi are locally constant there. The instantaneous source for
the actual full generator consequently has absolute value at most
C alpha at those atoms. No global source bound is asserted away from
the prior or over a positive physical time interval.

At z_0 and every w in supp(beta),

    delta_w^2 F_alpha(z_0)=0+0-2alpha=-2alpha<0.        (ICP2.3)

These are exactly the coefficient-variable marks carrying MC2's positive
frozen current. They point strictly inward toward the initial tag I=0.

## ICP3. Exact sign thinning leaves this current intact

Apply CDT's zero-tolerance rule to the variable channel on the support
of beta, taking the residual baseline lambda. At z_0 the criterion
(1-2I)delta_w^2F_alpha>=0 fails strictly by ICP2.3, so none of that
channel is removed. At the other three atoms the variable channel was
already zero. Thus the thinned residual coefficient equals k at every
atom of the prior, for every alpha.

The copied observation density p is independent of alpha. Conditional
linearity gives ||m_alpha-m_0||_infinity<=alpha for the old posteriors.
The fixed positive-horizon score bounds also give relative first and
second posterior derivative differences O(alpha). The centered utility
difference is therefore bounded by C alpha min(|w|^2,1), uniformly
over the four atoms. This is integrable against the stable measure.
Consequently

    T_thinned(P_M,F_alpha;1)=c_0+O(alpha)>c_0/2          (ICP3.1)

for all sufficiently small alpha. The same positivity holds on a fixed
small copied-horizon neighborhood of one by continuity.

Thus the combination of sharp modulus, O(alpha) binary defect,
O(alpha^2) full original jump energy, and inward-channel sign does not
make the frozen mixed current vanish. Passing the small color perturbation
to zero cannot be used to discard its coefficient-selection sign.

## ICP4. Exact remaining distinction

This probe does not propagate the O(alpha) near-binary error on one fixed
positive physical time interval. The original F_0 spatial transition
creates an uncontrolled source after sufficiently large actual movement,
just as in MC3. Therefore it does not refute an actual fixed-time
cancellation using transport, the pointwise source premise of CDT,
or the full failure-sequence geometry. It only rules out a pointwise
or frozen-current closure based on the new inward sign alone.
