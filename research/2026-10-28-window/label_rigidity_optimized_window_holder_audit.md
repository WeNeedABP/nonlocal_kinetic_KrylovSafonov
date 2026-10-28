# Independent delta audit of optimized-window Holder regularity

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** in the optimized-window weakening and its
composition with the stated existing OCM/RWL/RCE inputs.

Frozen source: `entropy_approximation_optimized_window_holder.md`, blob
`95b925df9a7bcb04bb132047321fb1b349c5aa6b` (OWV).
The auditor previously reconstructed OCM `068d2fd8522ac6671baa878b2fabea2983697aa6`
in `label_rigidity_original_classical_row_budget_audit.md`, then reread
OWV, RWL, and RCE in full for this delta audit. This note does not replace
the separate detailed audits of EAD, LSP, DSC, or RCE.

## OWA1. The optimized scalar and nested classes

For each finite logarithmic annulus E, the scalar minimizing
int_E |k-a|^2 dmu_c is its mean. Since k lies in [lambda,Lambda], the mean
lies there as well; strict positivity of mu_c(E) gives uniqueness. Its
dependence on the Borel base is measurable by integration. Thus allowing
the scalar to vary with the window introduces no selection issue.

If a longer window satisfies the variance bound B, use its optimizing
scalar on any chosen shorter subwindow. The shorter window's optimized
variance is at most that cost and hence at most B. Every shorter window
can be embedded in a longer one, so the classes are nested in exactly
the direction used by the contradiction.

This is a weaker added assumption than one scalar fitting all windows
of a row. The proof never replaces the order sup_window inf_scalar by
inf_scalar sup_window.

## OWA2. Direct inspection of the weakened OCM input

The only constraint-dependent step of OCM is its control closure on each
fixed A_R={R^(-1)<|w|<R}. All other parts of OCM use only the stable
bounds and the original classical STF equation and tail data. Therefore
it is sufficient that ONE measurable scalar a_j(z) makes the original
row cost on every fixed A_R eventually at most B; the index after which
this holds may depend on R.

The chosen normalized window E_j has endpoints exp(-L_j/2) and
exp(L_j/2). Its optimizing mean a_j gives cost <=B on E_j. For each
fixed R, A_R is contained in E_j once L_j>2 log R, which gives precisely
the required eventual fixed-annulus constraint, uniformly in the base.
It is the SAME scalar a_j that works on all these fixed annuli for that
j. Thus the paired relaxed-control limit does not require separately
chosen or inconsistent scalar coordinates for different R.

The fixed-lambda small-jump cutoff may alter the optimized variance on
the ENTIRE E_j. This causes no difficulty: retain the original mean a_j,
not the cutoff mean. Since delta_j->0, the cutoff eventually agrees with
the original coefficient on each fixed A_R. There is no need to compare
delta_j with exp(-L_j/2). The same closed quadratic sublevels, countable
annulus exhaustion, and joint barycenter Jensen used in OCM then give
one predictable limiting A_t with the GLOBAL budget B.

Outside the equation region, setting both coordinates to lambda makes
these constraints automatic. In an almost-everywhere formulation, the
good set can be selected using the single original centered-window
integral; OCM's fixed-law phase density pays the resulting null sets.

## OWA3. Inner and outer quantifiers

Negating the claimed existential theorem means that for every finite L
there is no uniform estimate with ANY positive exponent and finite
constant for that coefficient class. Fix alpha in OCM's small range.
If a same-time alpha estimate held for one such L, STF2 would yield a
positive Euclidean estimate there, a contradiction. Thus each finite L
has unbounded same-time alpha seminorm after normalization.

One can consequently choose L_j->infinity and, at each j, a normalized
classical example with same-time seminorm tending to infinity. Alpha
remains fixed during the entire STF compactness construction. Dilation
invariance of dmu_c and the EVERY-window hypothesis imply that the
normalized centered E_j corresponds to an allowed original window
starting at r_j exp(-L_j/2). Its optimized mean therefore gives exactly
OWA2's constraint, despite the dependence of r_j on the chosen example.

The exact OCM realization is now available for each fixed alpha, with
the same global B. Only afterward are the compact tagged initial laws
from DSC and alpha_n->0 used in LSP. Retaining the paired controls through
that outer limit preserves the global sublevel set by the same closed
annulus argument. This avoids any interchange of alpha->0 with the
fixed-alpha Arzela compactness step.

## OWA4. Final communication and scope

Removing LSP's fixed channel j(w)=J(w)/nu_sigma(w) gives the exact
decomposition

    k_res(w)=[A_t-j(w)]+[k(w)-A_t].

The remainder budget remains B. The first term has the bounded
two-dimensional factorization (A_t,1) dot (1,-j(w)); it need not be
charged to the global logarithmic square norm. The residual actual
kernel keeps the lower bound lambda/2. These are precisely the stated
inputs of RCE6, so its no-label conclusion completes the contradiction
once the audited inherited DSC/LSP/RCE results are used.

The conclusion is the existence of some finite sufficient window length,
some positive exponent, and a structural constant for this proper
coefficient class. Neither their numerical values nor the unrestricted
stable-comparable target follows. Persistent full-amplitude oscillation
over all logarithmic scales is not covered by one fixed variance budget
on the sufficiently long window.
