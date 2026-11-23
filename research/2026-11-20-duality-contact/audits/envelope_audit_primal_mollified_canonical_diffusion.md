# Scoped audit of PMC35

20 November 2026. Auditor: `/root/envelope`.

Candidate: `notes/alternative_primal_mollified_canonical_diffusion_and_label_current.md`, exact Git blob `62ec4115bbf6a9e50a6257fb60ce583418dcdf01`.

**Outcome: NO_GAP_FOUND in the stated local auxiliary construction.** The unrestricted target remains open. The candidate explicitly changes the canonical carrier and retains its real label-parameter flux; the audit does not promote the result to communication or to an original kinetic law.

## 1. Original-source inequality and localization

For an active full-phase convex representation, simultaneous vertical translation of every atom proves (1). Since `delta_w^2 Gamma >= 0` and `Gamma=K+q`, its positive truncated curvature is bounded by the original positive part of `delta_w^2 K` plus the explicit quadratic mark integral. This proves (2) with the genuine original rows and yields (3) from the existing NLR/PSG source reserve. No source is evaluated at an artificial mean center.

The compactly supported Gaussian convolution only uses (3) on the enlarged legal source region. The cutoff-error claim is valid: outside a fixed inner phase ball, the largest covariance eigenvalue is `O(e^2)`, so each fixed kernel derivative is bounded by a power of `e^{-1}` times `exp(-c/e^2)`. Local convex slope bounds control the total Hessian trace measure on the enlarged compact. Thus integrations of cutoff errors against the Hessian measure are superpolynomially small. The transport cutoff error requires only the local phase gradient, not an exterior time derivative.

The declared fixed classical stage gives local time Lipschitz regularity by compact active representations. Uniform native time derivative bounds are not needed for the displayed finite-stage calculus. Parameter smoothing stays inside the enlarged parameter interval and preserves phase convexity, parameter concavity, and the source inequality.

## 2. Gaussian curvature floor and transport sign

For `a=(0,theta w)`, the exact uncut identity is

    [gamma(u+a)+gamma(u-a)]/(2 gamma(u))
       =exp(-a^T Sigma^{-1}a/2) cosh(u^T Sigma^{-1}a).

Hence (7) holds uniformly for `|w|<=e`. Applying it to the positive vertical Hessian measure in the second-difference formula and integrating `w tensor w` yields the factor `e^(2-sigma)` in (8). The cutoff remainder is supported on a fixed annulus and is paid as above.

The transport sign in (9) is correct. In fact

    Y(Gamma*rho)-(YGamma)*rho
       =integral u_v dot grad_x Gamma(z-u) rho(u)du,

and Gaussian integration by parts gives the minus covariance contraction. Consequently the spatial block is `-b e^(2+sigma)`, the mixed block is `-(c_1/2)e^2`, and the velocity block is positive of size `e^(2-sigma)`.

For `c_1=1`, `b=-B`, `a>=2B^2`, the vertical block of the inverse covariance is at most `2/e^2`; thus the curvature constant can be fixed independently of `B`. Taking `B ell_*>1/4` makes the rescaled block matrix positive. This proves (12). The added `e^2 q_*` has zero kinetic derivative and costs only `e^2 tr(A_e D^2 q_*)`, which is bounded and vanishes locally. It does not create an unpaid full-tail quadratic operator.

## 3. Canonical matrix and the changed carrier

For the smooth positive phase Hessian, differentiating its determinant and using the cofactor Piola identity gives (14). The two drift-Hessian terms cancel because `tr B=0`. Adding the constant cofactor background has zero double divergence.

The matrix inequality

    tr(AH) H^{-1} >= A,       A>=0, H>0,

follows by conjugation with `H^(1/2)`. It gives the actual local floor `M_e>=A_e m_e` on the newly constructed density `m_e=det D^2 Gamma_e`. The proof nowhere identifies this density with a convolution of the original Monge--Ampere measure or identifies its matrix with the original jump segment flux. Uniform local mass/trace estimates are invoked only with the declared larger legal compact and the real normal cutoff margins required by NMC/LPG.

## 4. Native binary fidelity on that same carrier

The exact plateau slopes make `Phi_eta` equal to `-delta` or `0` almost everywhere on each legal joint normal/parameter patch. Fubini and convexity imply that at almost every fixed `(t,p)` this derivative makes at most one increasing step. The smoothed derivative remains in `[-delta,0]`. Before the old step, `Phi_e-Phi` is nondecreasing; after it, nonincreasing. Therefore its variation is at most four times its sup norm. This proves (19), including the cases where the step lies outside the interval.

The estimate `u(1-u)<=|u-i|` with `i` binary then proves (20). Uniform primal coercivity bounds the normal preimage of each physical compact. Changing variables on the strictly convex smooth new potential proves (21) for exactly its own density. The `O(e)` joint gradient estimate (22) follows from local integration by parts, the uniform convex Hessian-trace bound, and the `O(e)` potential error.

## 5. Exact coloured and entropy currents

Equations (23)--(26) were independently expanded. Piola gives `m_eta=delta div(F grad b)`, while `Yb=R_eta/delta`. In the coloured identity the term `R m_eta/delta` cancels the second derivative left by the two physical divergences. For a general entropy the remaining quadratic term is exactly

    D=grad b^T M grad b-(R m/delta)b_eta >=0.

The sign uses parameter concavity. The parameter divergence is a real source after integration against a cutoff; it is not controlled by (21) alone. In particular the original plateau derivative at genuine contacts cannot be substituted for the derivative of the regularized center mean. The candidate correctly retains this as the unresolved interface.

## Scope retained

The floor degenerates at the explicit kinetic scale as `e` decreases. The current is local, its global finite-mass realization is not supplied, and the parameter flux can balance the entropy dissipation. The audit establishes the auxiliary smoothing/current construction and native fidelity estimate, not the requested Hölder theorem.
