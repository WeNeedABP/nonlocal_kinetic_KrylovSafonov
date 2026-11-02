# Independent reconstruction of weighted pressure and Stieltjes separation

Date: 2026-11-02. Auditor: `/root`.
Candidates read in full:

- `rank_universal_weighted_crossing_pressure.md`, Git blob
  `5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`.
- `rank_bh_pressure_stieltjes_separation.md`, Git blob
  `db593c4736d131bd4cab6dcb895842205b7c2bf2`.

Verdict: **NO_GAP_FOUND in the stated scalar auxiliary scope.** The
pure-jump, martingale-moment, buffered nonatomicity and whole-graph
qualifications are essential. Neither note closes the exact target.

## WCP reconstruction

For the independent pair, D is continuous with derivative W, while W
is a true H^p martingale, p>1. Product integration of W G_e(D) gives
the nonnegative critical tube A_e exactly. A bounded predictable
martingale transform is uniformly H^p by the two BDG inequalities,
so A_e is uniformly L^p. This is sufficient uniform integrability;
there is no concealed full-tail second-moment assumption.

I read the current BPT profile and its actual-row distributional
inequality. Convolution of that entire profile in D against a Gaussian
is permitted by its sublinear endpoint growth. The row is held at the
actual current state before integrating translations. Thus the strict
subquadratic exponent p_0<2 survives, and the low-speed quadratic tube
has cost C epsilon^(2-p_0). This controls the only possible tangent
defect, even if the pair phase origin is hit.

At a meeting D=0, compensation on each finite mark annulus gives zero
expected velocity-jump count because the independent spatial laws are
nonatomic. Exhausting annuli removes every nonzero meeting jump. For
a speed cutoff bounded away from zero, cadlag regularity now makes
the meetings locally finite and transverse. The one-dimensional
time-to-D change of variable has weight |W_tau|, with no extra factor
of two. Uniform integrability passes the pathwise limit to expectation;
the subquadratic estimate then removes the speed cutoff.

In the Gaussian pair formula for det D^2 U_e, moving the spatial test
from its integration point to X incurs C(e+|D|)k_e(D). The bound
|D|k_e(D)<=Ce k_(ce)(D) and the uniform critical tube bound pay the
error. The remaining one-half factor is exactly the symmetrization
factor in the determinant. MAP's time smoothing in the H^p extension
is retained before passing the canonical curvature measure.

The partial Legendre transform gives -H_(e),tt=P_e-J_e^2/mu_e.
Changing dm=mu_e dx therefore pushes forward the determinant without
any additional density. Uniform convergence of the hinge potentials
passes to their partial conjugates; joint continuity of the nonatomic
CDF gives locally uniform convergence of the changing pushforward.
Uniform first position moments keep a compact mass strip in a compact
spatial preimage. FDC's actual finite-density crossing estimate and
its inverse-quantile implication then prove Pi({q>0})=0 under a whole
graph. This yields weighted pressure support for arbitrary admissible
rows, but no finite unweighted count or BV rank variation.

## BHS reconstruction and primary-source check

On an interior time--mass rectangle, uniform first moments bound
Q and A=H_t. The distributional mixed derivative is u dt dm.
MAP8's bounded-hinge product argument pays its local L2 norm even
when only global H^p, p<2, is assumed. Consequently grad H is BV
and its singular derivative is diag(-Pi_s,Z_s), where Z=D_m Q.

I checked Alberti's original author-hosted paper, *Rank one property
for derivatives of functions with bounded variation* (1993),
Corollary 4.6 and Remark 4.7, PDF page 22 (journal page 260):
<https://web.dm.unipi.it/alberti/ricerca/1989-91/rangouno.pdf>.
The statement applies locally to the vector field grad H. Its singular
polar matrix has rank at most one. Relative to Pi_s+Z_s the polar is
diag(-a,b), a,b>=0 and a+b=1; hence ab=0. Thus Pi_s and Z_s are
mutually singular. WCP's whole-graph conclusion additionally gives
pq=0 for the absolutely continuous parts. The cross pairs are
automatically singular, proving Pi perpendicular to the FULL Z.

For finite positive mutually singular measures, the L1 norm of their
convolved difference converges to the sum of their masses by total
variation lower semicontinuity and convolution contraction. The
integral of the minimum of the two convolved densities therefore
vanishes. This pays the harmonic-overlap bound and localizes using a
common cutoff. It concerns direct two-dimensional mollification of H.

The Minty matrix and inverse are exact:

    DS=[[1+pi,-u],[u,1+q]],
    D=(1+pi)(1+q)+u^2,
    Dz=D^(-1)[[1+q,u],[-u,1+pi]].

Strong monotonicity on a convex rectangle makes the inverse
1-Lipschitz. Its nonnegative mixed-diagonal overlap has integral
integral pi q/D, bounded by the paid harmonic overlap. No limiting
product of weak derivatives is inferred.

## Limits that remain material

Mutual singularity of Pi and Z does not mean that a continuous density
of one measure vanishes on the other's singular support. It is not
normal-cone complementarity. Free Cantor-stream calibrations may have
positive pressure, whole monokinetic graph, physical P<<mu and
Pi perpendicular to Z, while conserving kinetic energy. Thus neither
positive pressure nor collapse of a completed coordinate chart alone
contradicts a graph. A source-sensitive energy/trace argument is still
required. No multidimensional projection claim is made here.
