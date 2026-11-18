# Independent audit: fractional-score logarithmic covariance closure

Date: 2026-11-18 UTC. Auditor: `/root/material_time`.
Identifier: **FLC28 audit**, version 1.
Verdict: **NO_GAP_FOUND in the explicitly conditional theorem.**

Audited source:
`../notes/receiving_fractional_score_logarithmic_covariance_closure.md`,
version 2, blob `293c164493fe52c2a5ad313c9d32cfc1dc6e42a0`.

The complete current assumption FLC4 and the weighted adverse-source
condition FLC17 remain unproved. This audit does not upgrade NFS28's
restricted near-cap reserve to those assumptions.

## 1. Source measure and Gaussian interpolation

For the harmonic-mean risk R=Q0 Q1/(Q0+Q1), the two first variations
are nonnegative, bounded by one, and satisfy sum beta_i Q_i=R exactly.
The latent feature powers sum to at most one. Consequently the
source/output measure omega has mass E and its exponential Gaussian
score moment is at most sqrt(2), with the physical score covariance
A=L^T Gamma^(-1)L and kappa^2=tr A. The determinant estimate in FLC6
is dimension independent after this trace normalization.

The truncation proof of FLC7 is valid. In its tail step one may write

    x exp(-x/4)=[x exp(-x/8)] exp(-x/8)
                         <=(8/e) exp(-V),  x>8V,

which gives the displayed estimate after multiplication by exp(x/4).
The low-score part gives the precise factor
kappa^(2-sigma) V^(1-sigma/2). No hidden lower posterior bound,
additive padding, latent density, or moment assumption enters this
interpolation.

The negative copy derivative is exactly
-(v/2)(M2-kappa^2 E). The same actual first variations are used in
both the physical and covariance pairings. Their combination gives
FLC9 with the stated sign of the trace contribution.

## 2. Deterministic kinetic covariance and physical time

Differentiating the Gramian at its upper limit gives
Gamma'=-v(r)L_s L_s^T. After the terminal shear and the change u=rt,
the scaled two-dimensional Gramian is bounded above and uniformly
positive definite on t in [1/2,1]. This establishes FLC11 uniformly
in r and T, before undoing the common shear on L and Gamma.

Substituting beta=2(2-sigma)/sigma^2 gives exactly

    kappa^sigma <= C b0^(-sigma/2) r^(-1) z^(2/sigma-1),
    v kappa^2 <= C/r,
    v kappa^(2-sigma) <= C b0^(sigma/2) z^(-(2/sigma-1)).

Both opposing powers of b0 are retained. This is the final physical
time normalization, rather than a freely rescaled auxiliary time.

## 3. Bootstrap and adverse atoms

With K=D0 b0^(-sigma/2), the coefficient consumed by the copy is
bounded by C D0^(1-sigma/2) b0^(sigma^2/4). Choosing D0 first and
then b0 small makes the fractional reserve positive. The adverse
clock integrates to the exact factor FLC16 because dz/ds=1/r.

Under FLC17, the integrating-factor inequality leaves at least e0/2
before removing the factor. It therefore prevents a jump through
zero as well as a continuous first crossing of the bootstrap bound.
This uses the stipulated literal entropy decrement at adverse atoms;
a tangent evaluated on another population would not suffice.
A sufficiently large structural D0 makes the resulting V bound strict.

The coarse horizon order is consistent: fix a desired lower coarse
mass and current constants, choose b0, then enlarge the physical
horizon T by a fixed amount. In the terminal shear the initial anchor
translations have Mahalanobis size tending to zero as T increases.
Fixed-n initial feature deficits then vanish as alpha/delta does.
No alpha-dependent horizon or uncharged change of law is used.

## 4. Fine face and the repaired anisotropic detail

Version 1 stated only an isotropic upper position-noise estimate before
asserting the kinetic distance bound. I requested the exact anisotropic
step, which is now explicit in version 2.

At s=T-r the physical position component of a Gramian injection is
u-r, not u or a fixed terminal-time coefficient. Hence position noise
has size O(r^(1+1/sigma) z^(-beta/2)), while velocity noise has size
O(r^(1/sigma) z^(-beta/2)). For standardized noise M>=1, the kinetic
gauge is bounded by C R M when R=r^(1/sigma); the position contribution
actually costs only M^(1/(1+sigma)). Thus R_f=L^(-8), M=R_f^(-1/2)
give the asserted sharp raw diameter below 1-2delta.

Disjoint shifted-hinge supports make one observed coordinate consist
only of Gaussian bad noise. Bounded feature powers and R<=min(Q0,Q1)
give E_f<=C exp(-c L^8). The conditional propagation gives
E_f>=c exp(-C(log L)^(2/sigma)), a genuine contradiction.

## 5. Scope and limit order

The risk denominator contains only the two feature coordinates. True
box receivers have both coordinates zero; their removal adds no
further entropy sink, while the exiting jump's original sender loss
remains in the complete current. No gray or near-cap kill is inserted.

The weighted low-source obligation is real. Neither its unweighted
native mass nor its unweighted bracket budget implies FLC17. LHM28
also shows that its instantaneous sign can be adverse. The note
properly retains the missing low score and the full J_low in FLC5.

All structural parameters, n and T are fixed before alpha; the
positive floor and alpha are fixed before the classical/true-box
limit. This allows finite-floor approximation errors to be controlled
before alpha tends to zero. No further repair is requested.

Supporting sources checked at the use points: BSH28
`7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`; SAC28
`0a22dbb8a01d3f61706da22733dc219b4af7ee5f`; NFS28
`9495f8d5f316ed7a139eb4075090b355b61a8dbe`; LHM28
`cf74daa22f8bcb06fd119c48394acf1e1a721c1c`; LMF28
`36e5a1ec5d4304dfe30944af96d68133f232db53`; OEC28
`00ebffbf1b26c5ea025fd2f4bb6caa95e07f4dc9`.
