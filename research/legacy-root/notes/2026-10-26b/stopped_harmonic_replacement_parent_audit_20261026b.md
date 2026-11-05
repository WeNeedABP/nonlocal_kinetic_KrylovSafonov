# Review of the stopped original-solution harmonic replacement

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate read completely: `stopped_solution_harmonic_replacement_20261026b.md`
(SHR), final Git `3a323ed3b558b650cb8e8d0b0767e724479b4069`.
Verdict: **NO_GAP_FOUND in the clarified auxiliary application**.

Provenance: the parent proposed this direct terminal solution observable.
The reviewer checked its initial proposal and requested the explicit
uniform-observation-time and random-birth conventions now present in SHR4.
This is an inherited-context reconstruction using SCI, PFG and PEM; it is
not a new proof of their unchanged inputs or a new finite-control principle.

## Actual solution terminal values and the transport sign

The process uses physical X'=-V at physical time t_*-r. For the original
equation f_t+v dot grad_x f=L_K f+h_f, the drift of the evaluated solution is

    -f_t-v dot grad_x f+L_epsilon f
       =-h_f+(L_epsilon-L_K)f.

The spatial and velocity exit boundaries are strictly inside the classical
region. A velocity-exit overshoot changes no spatial coordinate and its
actual exterior velocity value is retained. At a continuous exit the actual
boundary value is used. Thus the source/consistency bound can be integrated
to the first geometric exit or common absolute cap, without a tail error.
SCI's occupation-null-set property permits the essential source norm.

The resulting terminal observable Phi is a single deterministic Borel
function of the common absorbing state. It contains no initial label and
does not change when a population is controlled. Its original Markov
potential h satisfies |h_r-f(t_*-r)|<=eta(T-r) on every admitted live
phase; after absorption it is exactly the recorded value. The fixed spatial
exit rule makes the comparison domain explicit and removes any need to
continue the equation beyond its classical region.

## Zero-source error and energy

For any initial binary label whose future original continuation depends
only on the current state and absolute time, h_r(W_r) is the conditional-
expectation martingale of Phi. Therefore F=I+(1-2I)h is itself a bounded
nonnegative martingale, with starting mean at most d+eta(T-a) for a
deterministic birth a. For a random birth the source contribution is
eta E(T-a), or one first states the inequality conditionally at birth.
The final source explicitly makes that distinction. This uses
the original solution deficit directly; no posterior projection or positive
receiving-density assertion is needed.

PFG's representative argument applies to arbitrary bounded Borel Phi.
The predictable pre-jump equality and strong Markov post-jump equality
identify the actual interior jump square, and increasing physical annuli
retain all microscopic activity. Other predictable variation is nonnegative.
Consequently its interior energy is bounded by the bounded martingale's
bracket, and PEM gives n!4^(1-n) times the initial error for its n-th moment.
The original function h is evaluated along admitted changed-law paths;
neither h nor F is claimed to be a martingale under those changed laws.

## One absolute clock and the overlap coefficient

Different births may use the same h only because the original coefficient,
absorbing rule, and terminal cap are the SAME absolute-time objects.
For stopping-time births, SHR now uses a deterministic observation interval
and keeps the born indicator, or places that interval after deterministic
upper bounds for both births. This avoids multiplying an unconditional
error bound by a correlated random observation length.

For each conditional label population, let its live phase occupation be
P_i(dr,dx,dv), with spatial marginal mu_i. The common velocity observation
H is supported inside the live velocity core and satisfies qH(du)<=Kdu
at every relevant source. The square triangle inequality gives

    int |i-h_r(x,u)|^2 mu_i(dr,dx)H(du)
       <=2|J|c_i+(2/q)e_i.

Here c_i must bound the prediction error at EVERY deterministic observation
time (with its born indicator). A terminal error bound alone under an
arbitrary changed law would not suffice. PEM supplies exactly the uniform
time bound used here through the original martingale and terminal likelihood.

Write mu_i=a_i m against one common dominating measure. For the equally
weighted mixture after the common H observation, the minimal quadratic
prediction error is

    int a_0 a_1/[2(a_0+a_1)] dm
       >=(1/4) int min(a_0,a_1) dm.

The mixture error is at most |J|(c_0+c_1)+q^(-1)(e_0+e_1), proving SHR4.1
with the displayed coefficient four. Subprobability masses and absorbed
paths cause no normalization error: only the live occupation is used and
there is no survival normalization. Multiplying each label measure by
one half divides both sides by one half, as stated.

The resulting overlap UPPER bound is valid for original laws and admitted
controlled laws. It still requires a positive LOWER bound for those SAME
time-visible position measures to imply a contradiction. The correction
does not create that lower bound, a density estimate, or a target Holder
theorem; it provides a cleaner original-solution starting interface.
