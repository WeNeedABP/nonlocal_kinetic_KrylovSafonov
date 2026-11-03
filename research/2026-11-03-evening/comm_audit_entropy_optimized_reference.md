# Independent audit of the entropy-optimized reference and receiving heat

Date: 2026-11-03. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND** for the stated auxiliary construction and exact
gate. The unrestricted target remains unresolved.

Exact versions inspected in full:

- EOR, `root_entropy_optimized_reference.md`,
  `2aca13c10941f1e6cf8307cf2a5501e6a8676037`.
- BOR, `root_backward_original_law_reference.md`,
  `cd1e99a4e8b648b3cf5dd735635c72c5d169aec9`.
- CEP, `defect_cross_entropy_pair_potential_ledger.md`,
  `6cdc1da696c7e1255299dbc16a53c3d732803227`.

ERC and its original-law mixed-response estimate were independently
reconstructed in `comm_audit_entropy_reference_covariation.md`,
`58a2d1ba3c5f9b44fabf632572397213ec13a5f5`. MRP's continuous BV source
and original jump budget are retained throughout this audit.

## Backward construction and admissibility

On each backward grid interval, the future continuation is already fixed.
Its centered second response at every nonzero mark, multiplied by the
bounded fixed-delta derivative of the potential, defines a measurable
even scalar selector. No stable integral of the unsmoothed terminal
selector is required. The selected row remains within the original
ellipticity interval.

Weak-star compactness uses the finite measure
`dt (1 wedge |w|^2) nu(dw)`. The additive characteristic exponents
identify the limit continuation. On compact preterminal phase/time sets
it converges locally uniformly; the actual narrowly continuous marginal
curves and the continuous common color then give strong local L1
convergence of the delayed scalar responses. The inequality
`(a_n-b) A_n <= 0` passes to the limit against every bounded compactly
supported nonnegative test. Taking b equal to the two endpoints of the
interval gives the MINIMIZING selector in EOR4.

For each fixed alpha and delta, the absolute response has integral at
most `C/(alpha delta)`, by the centered additive derivative estimate.
This pays the exhaustion in time and marks separately from the local
compactness argument. No uniform endpoint estimate as alpha tends to
zero is needed for the selector's existence. Splitting off the common
isotropic additive component makes the derivative, Dynkin and ERC
bounds uniform over the resulting deterministic additive rows.

## Sign and half-factor reconstruction

Write `g=Phi_u(c,u) delta_w^2 u`, `P=E g_+`, `N=E g_-`, and
`B=E k g`. Ellipticity gives `B >= lambda P-Lambda N`.
When `P>=N`, the minimizing selector is lambda and

    -B+lambda(P-N) <= (Lambda-lambda)N.

When `P<N`, it is Lambda and the right side is
`(Lambda-lambda)P`. Thus EOR7 has the asserted smaller-Jordan-mass
bound. These are expectations on the disjoint original history/label
spaces; identifying equal phase points is unnecessary.

Evenness changes the first receiving generator response to one half of
the centered second response. Therefore the coefficient work is exactly
`(1/2) integral[-B+a(P-N)]`, which verifies the factor in EOR8.

Independently applying the two-variable jump chain rule gives

    terminal potential - initial potential
      = E integral Phi_u (L_k-L_a)u
        + E integral Phi_c dB
        + actual u-Bregman heat + mixed receiving remainder.

The pre-jump color is held fixed in the nonnegative u-Bregman heat.
The mixed remainder is exactly
`Delta c [Phi_c(u')-Phi_c(u)]`, bounded by
`C delta^(-1)|Delta c Delta u|`. The continuous BV source contributes
its displayed Stieltjes integral. There is no continuous second-order
term, since `Phi_cc=0` and the u martingale has no continuous part.
Consequently coefficient work equals initial potential PLUS the
nonnegative receiving heat, up to the stated paid errors. Subtracting
that heat after applying the upper Jordan bound has the sign in EOR11.

## Endpoints, scale limit and scope

The actual terminal potential with `F=c_1` is bounded by the binary
entropy of c_1 plus `2 delta`. The two CONDITIONAL wrong-color means,
not the balanced unconditional mean, give the bound
`C alpha log(e/alpha)+2 delta`. Source variation and initial replacement
cost `C alpha log(e/delta)`. ERC pays the mixed remainder by
`C kappa_alpha/delta` for every `0<sigma<2`.

The additive endpoint common component gives
`E Phi_delta(I,u_0) >= m_*/[2(1+2 delta)]`; the factor one half comes
from the balanced label mixture. With `delta=sqrt(kappa_alpha)`, all
errors tend to zero at the displayed rate. Each alpha has its own
legitimately constructed row, and the overlap constant is uniform in
that row, so the liminf assertion follows without compactness of the
selected rows across alpha.

For PLT spatial terminal tests the extra terminal log loss and true death
costs must still be inserted. EOR5 explicitly retains that obligation.
Neither the selector nor the positive heat supplies an upper bound for
the excess curvature. The complete assertion is an exact all-order
sufficient gate in ORIGINAL occupation, not a full regularity theorem.
