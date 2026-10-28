# Independent audit of coupled-class residual absorption

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in the scoped UAT argument.
Frozen source: `reset_trace_nonproduct_ui_residual_transfer.md`,
`9ea06b7ab3d690239d19ac7988881fb02d09a5ce`.

I reconstructed the new selector, reverse-Fatou residual, actual-law
entropy and stopping-sign interfaces. The final frozen version also
contains the exterior-payoff scope correction identified in this audit.
The inherited HHC growth mechanism is used with precisely its compact
interior high sets and nonnegative receiving values; this note does not
re-prove that previously audited deterministic recurrence.

## 1. Compact class and exact admissible selector

The class consists of all even k in [lambda,Lambda] satisfying the
GLOBAL logarithmic L2 budget relative to one deterministic even a(w).
The finite measure mu_2=(1 wedge |w|^2)nu makes its bounded weak-star
ball metrizable. On compact increment annuli, weak-star convergence
implies weak L2 convergence for logarithmic measure; lower
semicontinuity and annular exhaustion preserve the budget. Order and
evenness are weak-star closed. Thus the control class is compact.

At a fixed smooth bounded test, its second difference is absolutely
nu-integrable, so k->L_k U is continuous for this weak-star topology.
A countable dense family therefore computes the exact infimum. Taking
the first family member within eta of it gives a jointly Borel
approximate minimizing coefficient with the ORIGINAL budget at every
base. No measurable selection from an unverified argmin correspondence
is needed.

## 2. One-sided residual and the direction of Fatou

At fixed full kinetic inf-envelope parameter, W is Lipschitz and
semiconcave with constants uniform over receiving velocities on a
smaller strip. Full-time group shifts preserve the class because a
is time independent. At Alexandrov points the patched test and stable
upper bound give the a.e. inequality

    T W-M_C^-W>=-H.

Local absolute operator integrability follows from the semiconcave
Hessian-measure estimate, independently of a product formula for M_C.

For U_delta the ordinary mollification, semiconcavity bounds every
small positive second difference by C|w|^2; boundedness controls the
tail. Thus for EACH fixed admissible k there is an integrable upper
majorant, and reverse Fatou yields

    limsup L_k U_delta <= L_k W.

Because M_C^-U_delta<=L_k U_delta for every k, take the limsup and
then the infimum over fixed k to obtain the stated upper bound by
M_C^-W. This is a valid inequality and does not interchange an
infimum with a limit. At almost every point T U_delta tends to T W.
Consequently R_delta=(M_C^-U_delta-T U_delta-H)^+ tends to zero a.e.
Its upper bound is uniform at this fixed envelope parameter, since
both the positive operator part and the transport gradient are
bounded. Dominated convergence gives local L1 smallness.

The proof never claims a non-product Jensen identity or uniform
sup-norm convergence of this residual. The envelope parameter is
kept fixed until the residual has been absorbed.

## 3. Same selected law, cutoff and stopping signs

The approximate minimizer satisfies L_k U_delta<=M_C^-U_delta+eta,
so T U_delta-L_k U_delta>=-H-R_delta-eta. Replacing k below a small
cutoff by a removes part of k-a and cannot increase the global square
budget. The literal additive-small-jump plus finite-proposal Markov
construction therefore remains inside the class, with independent
future noises giving restart and evenness giving zero truncation drift.

Its reference a is a rank-one Hilbert factor of norm at most Lambda,
and its actual remainder has budget B. EAD supplies the SAME-law
occupation entropy constant uniformly in the selector, approximation
and jump cutoff. Backward physical time has generator -T+L_k;
reflection of position gives the usual X'=V convention without
changing the coefficient budget.

At the stopping bases a compact receiving cutoff G=chi U_delta equals
U_delta and has the same transport derivative. Nonnegativity at ALL
receivers gives L_k G<=L_k U_delta. The cutoff-law operator error on
this fixed smooth G is C||D_v^2G|| r^(2-sigma). The stopped formula
therefore has exactly the written sign:

    G(start)>=E G(stop)
       -(H+eta+cutoff_error)E tau-E int_0^tau R_delta.

The residual is integrated against this actual selected law. It is
not tested against a free or frozen substitute.

## 4. Uniform absorption and exterior scope

Splitting the actual occupation density at height M_0 gives

    E int R_delta <=M_0||R_delta||_L1
                         +C_epsilon C_E/log M_0.

Choose M_0 first, then the mollification, then jump cutoff and selector
error, at fixed envelope parameter. The residual debit tends to zero
uniformly over the corresponding laws and normalized starting points.
Only afterward decrease the envelope parameter. The constants entering
HHC's finite growth chain are structural; the possibly large envelope
constant changes approximation scales, not the growth constant.

One subtle scope issue was found and corrected before this freeze:
an inf-envelope need not converge to arbitrary Borel exterior values
at jump-exit receivers. The proof now explicitly discards such
nonnegative exterior exit payoffs and passes only positive payoffs on
compact regions where g is continuous. That is enough for the compact
interior high-set comparison used by HHC. There is NO unrestricted
claim that E G_delta(stop) converges to E g(stop) for an arbitrary
exterior stopping payoff.

The opposite sign follows from M_C^-(-u)=-M_C^+u. Kinetic dilation
replaces a by a(Rw) and preserves the GLOBAL budget, so the reference
Holder and equal-time subcritical Liouville conclusions have the stated
uniform constants. The argument remains restricted to a time-independent
control class for its full-time envelope step. It supplies no entropy
bound for unrestricted all-scale rough kernels.
