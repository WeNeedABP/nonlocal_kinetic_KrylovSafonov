# Independent audit of last-source and receiver-posterior identities

Date: 2026-11-09. Auditor: `/root/paired_trace`.

Candidates read in full and checked at the exact requested bytes:

- LSR, `../notes/last_source_phase_ledger_and_birth_score_obstruction.md`,
  `89a711c10b1e2165f50444f0cc0445964bfe657a`.
- RIC, `../notes/raw_field_insertion_and_receiver_posterior_commutator.md`,
  `f9e9157554d5f8b78ac50cce236b7fba2271027d`.

Verdict: **NO_GAP_FOUND in either candidate's stated auxiliary scope.**
Neither candidate proves the missing signed temporal commutator estimate
or the unrestricted target. The diagnostic positive part in RIC is not
asserted to be a positive NET current or an ancient sharp failure law.

## 1. Exact dependency scope

The following dependencies were read completely for this audit:

- LHP, `../notes/long_history_aligned_cohort_budget_and_log_pressure.md`,
  `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
- CBA, `../notes/commuting_velocity_source_copy_debit_and_log_age_balance.md`,
  `433611e7f5e6f5e249fb05c0f00d851a6d5d6f1a`.
- CBR, `../../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`.
- SFC, `../../legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- MC, `../../2026-10-28-window/mixed_current_covariance_obstruction.md`,
  `60e2101cf768cba55aeea9f6ce9b2b5ce5020006`.

CAP `8d7628339d889c1fb8b759d78be4474338b9de7e` had already been
read and independently audited in
`paired_trace_audit_copy_aligned_positive_age_kernel.md`,
`76e752008f8a8e8b6323d74d79a1fdd4e7ec2f19`.

This audit uses LHP's exact all-horizon TSC law and conditional range
bounds as stated. It does not identify that law with the original MRP
law, and it does not reassign the paid field action to another law.

MC already proves the generic coefficient/color covariance obstruction,
a common-state zero-energy positive-current example, and a short-time
actual-law version. Thus RIC's instantaneous diagnostic is a useful
all-order two-anchor variant of an inherited obstruction. The new
interface audited here is its exact receiving/posterior decomposition
and its insertion into LHP's regularized long-history pressure.

## 2. LSR: the actual source chronology and every face

A deterministic source compensator `kappa dt` remains deterministic
after the initial tag is revealed. Its count is a Poisson counting
process relative to the retained filtration; its no-event conditional
probability is `exp(-kappa u)`. This proves the masses in LSR2. It
does NOT make the count independent of the physical state, field
action, or future controlled trajectory.

The last-source definition in LSR1 retains the postsource history and
the event of no later source. It can be disintegrated in age using the
genuine source compensator followed by conditional expectation of that
future event. The conditional no-later-source law has density
`exp(kappa u) 1_(no later source)` relative to the corresponding Palm
future. Removing the even additive channel leaves the actual residual
row with killing rate kappa and no extra symmetric drift. These facts
justify LSR3--4 without any assertion that all age components share a
state-only Markov row.

Both maximal-age terms in the differentiation of `int_0^t n(t,u)du`
are present: the moving endpoint contributes `+n(t,t)` and integration
of `-partial_u n` contributes `-n(t,t)`. They cancel; the age-zero
birth remains. The old no-source component retains its full initial
population. At a fixed upper age cutoff the outgoing age face would
not cancel, exactly as the candidate states.

For the copied perspective, homogeneity gives `-kappa E(P)` from
killing. Additivity of the source gives the exact copied birth
`kappa C_Gamma p`. Writing `E_dagger=E(p)+G` then reconstructs

    T_K=T_res^dagger-kappa[E(p)-E(C_Gamma p)]
                              -kappa G-DG.

The mixture variance formula in LSR8 proves `0<=G<=r(p)`.
No copied source smoothing is being propagated through positive age.
On the weighted rectangle, `Dw=0`; integrating `DG` produces the
full four-face functional. At initial time zero, `G=0` because only
the old component exists. The signs of the terminal, lower-copy and
upper-copy faces agree with LSR10; the upper-copy allowance is at
most `exp(-aH)/(4a)` for total mass one. At a later block the actual
initial face remains.

## 3. LSR: CAP's selection and the logarithmic direction

Along a diagonal `t+tau=L`, the CAP path weight has continuous
derivative `-f(tau)` and a jump `f(tau)/kappa` at each marked source.
The component equations consequently have the negative ordinary
population term `-f P`, while the newborn boundary is

    C_Gamma[kappa rho+f p].

The term `-f P` is neither a multiple of the weighted component nor
a scalar killing of it. Summing old and age components restores
CAP's exact full-phase source `f(C_Gamma p-p)`.

For a perspective risk at the weighted posterior b, differentiating
in the direction `-f P` gives

    -f int [(1-2b)P_1+b^2P]=-f E_P[(I-b)^2].

This verifies the sign and the actual ordinary measure in LSR12.
The pathwise floor `W>=theta` implies the colored measure inequality
`P_f>=theta P` and proves LSR13, including arbitrary source ancestry.

On the source-to-current segment `t=s+h0-tau`, `u=h0-tau`, the
derivative is `-(D+partial_u)`. The derivative of `exp(kappa u)`
cancels precisely the killing term. Hence the normalized log risk
has the residual current plus a nonnegative selection contribution
bounded by `f(tau)/theta`, as in LSR14. The statement is restricted
to positive component risk; zero-mass or one-color components are
not assigned a logarithm. The true birth posterior and survival
normalization remain in both endpoint values.

The component masses in LSR15 can also be checked directly. Given
last source at age u, past sources contribute on average
`int_(tau+u)^(tau+t) f`, the final source contributes
`f(tau+u)/kappa`, and the seed is
`1-int_tau^(tau+t) f`. Their sum is the bracket displayed there.
This is a mass calculation only; the candidate correctly refuses
to turn it into proportionality of the corresponding phase measures.
The collapsed risk equation retains both the nonlinear newborn
mixture and the ancestry square `G_f` with its derivative and faces.

## 4. LSR: the actual score and information countertests

For the residual generator `a(v/epsilon)L_sigma`, periodizing
`V/epsilon` gives exactly
`epsilon^(-sigma)a(z)L_T,sigma`. With `q=c/a` and `p=qg`, the forward
equation becomes `partial_t g=epsilon^(-sigma)a L_T,sigma g`.
Weighted differentiation gives the displayed Dirichlet dissipation.
The bounded positive q converts the torus fractional Poincare
inequality into exponential decay toward the weighted mean one.
The initial periodized Gamma density is uniformly bounded and tends
to one; the `epsilon ||Gamma'||_1` Riemann-sum error is sufficient.
Thus the stated convergence to the nonconstant invariant q follows
at every fixed positive physical age.

The positive copy adds torus stable time
`A tau_epsilon/epsilon^sigma`, which tends to zero. The copied
velocity marginal therefore has the same limiting q. Were the
fixed birth-scale relative derivative bound preserved, integrating
in copied position and then periodizing would instead give

    |h_epsilon'|<=C_ell epsilon h_epsilon,
    int h_epsilon=1.

Its torus variation would vanish, forcing convergence to one. This
is a contradiction. The no-source survival probability remains
`exp(-kappa u)>0`, independent of epsilon. The example uses genuine
smooth state rows and an actual time-changed stable residual law.

For the two retained rates `1+-delta cos(2pi z)`, the invariant
normalizations agree by a half-period translation. Direct division
gives the posterior `(1+delta cos(2pi z))/2`, so velocity observation
creates positive information from the common receiving phase prior.
This does not violate data processing: the full retained state
contains the initial tag, whereas the receiving phase alone does
not. Both diagnostics are explicitly outside the native all-horizon
common-field premises they do not refute.

## 5. RIC: exact field insertion and paid raw term

The actual incoming posterior gives

    C_wU=E[delta_w^2 U(Z)|O=o].

The quotient at `o+(0,w)` uses a different likelihood and a different
normalization. Its difference from the actual physical receiving
value cannot be removed by translation or increment evenness.
Substituting `m=b-e` proves RIC4--5 exactly. The audit uses only their
paired symmetric object; no separate first-order stable integral of
an individual B_w is introduced for `sigma>=1`.

Since `c=Cov(I,k|o)` is uniformly bounded,

    int p int |c C_wU|nu
        <=C E_mu int |delta_w^2 U(Z)|nu

is immediate from conditional Jensen and Fubini. The same actual
weighted population appears on both sides, and no observation-score
factor is used. At positive copy scale all other paired currents
are the finite CBR integrands; the raw curvature is finite at the
almost-everywhere physical times supplied by LHP's integral budget.

For a CAP population, one coefficient convention is essential:
RIC's k in `T_rho` is the conditional ORIGINAL TSC row under the
CAP weights. The separate source remains `f(C_Gamma p-p)` and its
perspective contribution is `S_f`. It would be wrong also to insert
the extra `f Gamma/W` diagonal-tilt row into RIC's k while retaining
that same source. LHP's convention and the author's clarification
agree; no such double counting occurs in the frozen candidates.

With `eta=epsilon^theta0`, the denominator is at least eta. The
diagonal coordinate change has unit Jacobian and its physical-time
range is `[1,3]`. LHP9's deterministic-copy-selection bound pays the
weighted curvature there, giving the vanishing upper bound
`C epsilon^(1-theta0)` in RIC9. The supplementary raw, rather than
clipped, error estimate follows by applying the same genuine source
postconditioning to LHP3's range overshoot. It does not bound its
observation derivatives, as the candidate explicitly states.

## 6. RIC: regularized pressure and the scoped positive-integrand example

Along the actual diagonal,

    d_tau log(r+eta)=(T_rho+S_f)/(r+eta).

LHP's ordinary floor bounds the positive source allowance by
`f/theta`, also when S_f is negative. The coarse risk is bounded
below. Jensen on the fine risk strip bounds its averaged logarithm
by `log(C epsilon+epsilon^theta0)`. This proves the coefficient
theta0 in RIC10. The exact decomposition `j=j_raw+j_rem`, followed
by the paid absolute raw term, gives RIC11. No physical endpoint
strip or four-face term has been exchanged for a same-time face.

For the static two-anchor prior, the common field satisfies I=U(X)
and is independent of velocity; thus both the physical error and
every velocity second difference vanish. The joint stable copy's
nonfactorization forces some velocity-dependent posterior. The
displayed exponent test in CBA works for all `0<sigma<2`, including
the claim that the two anchors may be taken in a fixed small compact.

For rates `A` and `A+delta`, direct expansion verifies

    j_0=-(delta b/2) delta_w^2[(1-b)^2].

A bounded nonconstant function cannot be convex on every velocity
line. Hence some second difference is negative and j_0 is positive
on a positive-measure region. Adding the same sufficiently small
epsilon to both rates changes the integrand by precisely
`-(epsilon/4)(S_b^2+A_b^2)` and retains strict positivity on a smaller
region. The resulting row `A+epsilon+delta U(x)` is one common smooth
state coefficient with a fixed strict structural interval.

The integral of the POSITIVE PART is therefore strictly positive.
The statement does not require the entire signed integral to be
positive. Kinetic dilation keeps the risk fixed and multiplies the
stable mark integral by `tau^(-1)`, proving RIC16 exactly. These
examples change the anchor geometry with tau and have no paid
ancient temporal field budget. They cannot replace the unit-anchor
native family used in the pressure argument.

## 7. Remaining obligation after this audit

The source ancestry ledger and the raw curvature part are now fully
accounted for at their stated scopes. What remains is a signed
time-integrated control of the paired receiving/posterior term

    c K_U-(a/4)(S_b^2+A_b^2),

in the SAME actual CAP population, retaining the true source boundary,
ancestry squares, and endpoint strips. A generic preservation of birth
scores is false; an instantaneous bound using only physical fidelity
and velocity curvature is also false. Neither fact excludes a bound
using the original temporal source equation and all-horizon action.
