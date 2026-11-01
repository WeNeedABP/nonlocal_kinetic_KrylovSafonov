# Inverse future-Gram moments for the directional scalar Gaussian clock

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: written auxiliary proof; independent audit requested.
This is a clock/observation lemma, not Gaussianity of the physical law.

## DGI1. Directional clock and covariance

Let a deterministic Poisson clock on `(0,ell) x S^(d-1) x (0,q_0]`
have intensity at least

    c_* dr u_d(dtheta) q^(-1-alpha)dq,
    0<alpha<1, c_*>0, q_0>0,

in the sense that it contains an independent Poisson subclock of
this intensity. Equivalently one can directly use that deterministic
lower intensity for the no-atom probability estimates below. Assume
its selected Gaussian observation covariance is finite, and set

    Sigma_ell=tau sum_j q_j L_(r_j,theta_j)
                                      L_(r_j,theta_j)^T,
    L_(r,theta)=(-r theta,theta), tau>0.

Additional independent Gaussian covariance may be added to Sigma.
For every p>0 and finite T, uniformly for 0<ell<=T,

    E ||H_ell Sigma_ell^(-1)H_ell||^p
                          <=C_(p,T) tau^(-p) ell^(-p/alpha),
    H_ell=diag(ell I_d,I_d).                            (DGI1)

In particular Sigma_ell is positive definite almost surely. For
`e=L_(a ell,theta)`, `0<=a<=1`, `|theta|=1`,

    E(e^T Sigma_ell^(-1)e)^alpha<=C_T tau^(-alpha)/ell.  (DGI2)

This includes both current and terminal heat directions. A common
temperature tau also multiplying the inserted heat cancels from the
corresponding shift-information coefficient.

The root DGC clock has precisely a deterministic stable directional
intensity. Removing a finite channel supported away from zero leaves
this hypothesis on a smaller q_0. More general finite-channel removals
must explicitly retain the stated lower intensity; it is not inferred
from the word "non-A" alone.

## DGI2. Select a finite angular/time frame

For each coordinate i, choose a spherical cap C_i around +e_i of
Euclidean radius

    delta<=1/(16sqrt(d)).

Shrink further if needed to make the caps disjoint. Every cap has
positive surface probability; in d=1 use the single point +1.
Use two time bands

    I_1=(0,ell/4), I_2=(3ell/4,ell).

In each of the 2d disjoint regions `I_k x C_i x (0,q_0]`, select an
atom with largest q; denote its q by Q_(i,k), its direction by
Theta_(i,k), and its time by R_(i,k). Infinite activity ensures a
positive largest q almost surely. Finiteness of the number of atoms
above each positive q threshold ensures that the supremum is attained.
A measurable tie rule can be fixed; continuous q intensity gives
uniqueness almost surely in the base subclock.

Put `u_(i,k)=R_(i,k)/ell` and form the 2d row vectors

    v_(i,k)=(-u_(i,k)Theta_(i,k),Theta_(i,k)).

Replace Theta_(i,k) temporarily by e_i. After reordering coordinates,
the resulting frame is block diagonal with two-by-two blocks

    [-u_(i,1),1; -u_(i,2),1].

Each block has determinant magnitude at least 1/2 and squared
operator norm at most 4, so its smallest singular value is at least
1/4. The total perturbation Frobenius norm from the true directions
is at most `2sqrt(d)delta<=1/8`. Hence the true frame has smallest
singular value at least 1/8, and

    sum_(i,k) v_(i,k)v_(i,k)^T>=I_(2d)/64,

with the equivalent row/column convention understood.

Let `M_ell=min_(i,k)Q_(i,k)`. Keeping only these selected atoms gives

    Sigma_ell>=(tau M_ell/64)H_ell^2.                  (DGI3)

Unlike a comparison using total masses of angular caps, this argument
does not require their masses to have bounded ratios. Large unwanted
clock masses cannot spoil a positive-semidefinite lower bound.

## DGI3. Negative moments of selected maxima

For the deterministic lower subclock, a region has q intensity
`b_i ell q^(-1-alpha)dq`, with `b_i>0` fixed by its cap and quarter
band. Its largest q has

    P(Q_(i,k)<=z)
      =exp[-(b_i ell/alpha)(z^(-alpha)-q_0^(-alpha))],
                       0<z<=q_0.                     (DGI4)

For a larger deterministic clock, selecting its maximum only
improves this lower covariance estimate. The layer-cake identity
and the exponential upper bound imply

    E Q_(i,k)^(-p)
      <=q_0^(-p)+C_(p,T)ell^(-p/alpha)
      <=C'_(p,T)ell^(-p/alpha), 0<ell<=T.              (DGI5)

Explicitly, the nonconstant integral is bounded by
`p exp(C ell) integral_0^infinity z^(-p-1)exp(-c ell z^(-alpha))dz`,
which equals a constant times `ell^(-p/alpha)` after substitution.
Since `M_ell^(-p)<=sum_(i,k)Q_(i,k)^(-p)`, the same bound holds for
M_ell without even needing independence between the selected maxima.

Invert DGI3 and use DGI5 to obtain DGI1. For the claimed directions,
`|H_ell^(-1)e|^2=1+a^2<=2`, giving DGI2. Additional base spatial
blur or other positive covariance only decreases these inverse
quadratic forms.

## DGI4. Consequence for the two heat perturbation lemmas

FSH and OFH require an estimate for the information coefficient of
a rank-one inserted Gaussian under the future Gaussian observation.
With covariance `tau q e e^T`, that coefficient is
`eta=tau e^T Sigma_ell^(-1)e`. DGI2 gives

    E eta^alpha<=C_T/ell.

Thus FSH10 and OFH6 apply to the directional DGC representation as
well as the earlier isotropic q-clock. Their future-source and old-
flag perturbations remain O(1/h), uniformly in spatial blur, in the
current and terminal rank-one directions.

All Gaussian variables in this note are auxiliary observations.
The actual physical scalar endpoints may remain state-dependent
bounded Gaussian tilts. No independent additive Gaussian component
of their physical endpoint is inferred from this covariance bound.
The dominant actual directional heat-loss difference remains open.

