# Independent reconstruction of whole-remainder quantile coupling

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.

CANDIDATE_VERSION: `whole_remainder_quantile_coupling_20261026b.md`,
Git blob hash `314b50371926fdf36ef9c6ed9b05b916c880581d`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate live agent; complete source
read and direct reconstruction of WRC1--5. This is additional LLM scrutiny,
not formal verification or expert certification.
VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Scope checked and not checked

Checked exact one-dimensional marginals, the sharp difference tail,
generator-envelope constants, the contrast comparison, original-kernel
finite-proposal realization, the local cutoff error, and the signed-ray
extension. No global kinetic barrier, arbitrary-kernel angular optimum,
process uniqueness at zero cutoff, or Holder estimate was checked or
established. Those claims are expressly absent from the candidate.

## Most fragile steps reconstructed

For a fixed positive ray, monotone inversion pushes Lebesgue measure dq
under x_i(q)=F_i^{-1}(q) to k_i(w)dw on w>0: its tail above r has
mass F_i(r). Adding the simultaneous negative sign therefore gives each
FULL original even remainder. The inverse-tail bounds imply
`|x0-x1| <= D (sigma q)^(-1/sigma)`, so two signs give tail
`2 D^sigma r^(-sigma)/sigma`. Constant endpoint kernels realize equality;
the resulting difference density is exactly `D^sigma |z|^(-1-sigma)`.

Compensation does not require pair symmetry in the original source
variables. The JOINT measure is invariant under simultaneous sign
reversal. Each coordinate's symmetric truncation indicator is unchanged
by that reversal; hence its linear compensator cancels separately on
finite annuli. The bounded C2 difference test has the centered generator
in WRC1.2. Tail first moments need not exist, and none is used.

For the envelope substitution set
`r=D(sigma q)^(-1/sigma)`. Then
`dq=-D^sigma r^(-1-sigma)dr`, with no missing sigma factor. Splitting
`integral min(Mr^2,B)r^(-1-sigma)dr` at `sqrt(B/M)` yields exactly
`[1/(2-sigma)+1/sigma] M^(sigma/2) B^(1-sigma/2)`.
The envelope is necessary: a difference-tail estimate alone supplies
no pointwise density control. The candidate retains this limitation.

In WRC4 the finite paired residual has coordinate marginal
`k_i(w)1_(|w|>eta)dw`, even when the two cutoff tail masses differ:
the smaller-mass coordinate becomes zero while the other retains its
original large-jump mark. The stable baseline, finite FAC substitution,
and shared small residual then give exactly lambda times the stable
kernel below eta and exactly K_i above eta. Thus no target ellipticity
constant is weakened at the microscopic cutoff. All infinite-activity
channels are additive; measurable state-dependent marks occur only at
finite-rate proposal times. This is a valid stopped interlacing
construction, with no limiting rough-process existence being inferred.

Let m=min(F0(eta),F1(eta)). Above m both full marks are at most C eta,
and m>=a eta^(-sigma)/sigma. The full small-mark square integral is
bounded by `C integral_m^infinity q^(-2/sigma)dq=C eta^(2-sigma)`.
The altered finite marks contribute at most
`C eta^2 max(F0(eta),F1(eta))`, of the same order. The centered Taylor
bound therefore proves WRC4.1 using only the Hessian in the stated
neighborhood. Its constant may depend on positive a, as permitted.

Finally signed rays integrated against dtheta/2 count every physical
increment exactly once. Integrating the scalar two-sign tail gives
`|S^(d-1)| D^sigma r^(-sigma)/sigma`, including the d=1 convention.
The finite cutoff and Hessian estimates integrate over the finite sphere
measure. No ellipticity of the difference process follows or is claimed.

## Source and hypothesis checks

The proof is elementary given measurable even densities between strictly
positive stable bounds; no external theorem beyond integration, monotone
inversion, and finite-proposal stochastic interlacing is load-bearing.
The two strict positive reserves in WRC4 matter: a=lambda-b-c must remain
positive for the uniform inverse-tail cutoff estimate. FAC itself is
used only as an admitted finite annular coupling with exact marginals;
the audit does not certify a new global FAC policy.

The inequality `D^sigma<A-a` for sigma>1 follows from strict
subadditivity of the power 1/sigma in (0,1). This compares coefficients,
not complete nonconvex-profile generator bounds. The candidate correctly
requires paying the second-difference-envelope change before using it
in a kinetic contraction argument.

ISSUES: no material gap found. No repair requested.
NEXT OBLIGATION: prove a global all-angle sign for a specified admissible
cost, including the actual rank integral/envelope loss and stopping/exits.
