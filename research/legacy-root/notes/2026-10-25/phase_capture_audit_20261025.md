# Independent audit of the first affine-phase capture lemma

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `backward_coupling_20261025.md`, Git blob
`840b572929c87ef555f8b95d9aaf27295b726206`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned LLM reviewer. The parent
supplied the candidate location, frozen hash, task scope and execution deadline,
without a candidate verdict. I read `SUMMARY.md` first, then the complete
`mathematical_research_goal.md`, the checkpoint including the verbatim exact
target, the complete frozen candidate, and all three complete dependency files
listed below. The mandatory index exposed historical dependency-review labels;
I did not use those labels as mathematical evidence. I independently reconstructed
the hidden-state construction, compensation, Lyapunov localization and moment
calculation. A proposed child review could not launch because all agent slots
were occupied, so no child review is claimed. I sent the author one notation
clarification, and the author confirmed the intended meaning without changing
the frozen source. This is a written mathematical review, not formal verification
or independent expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete BC25.1--BC25.5 auxiliary argument in
all dimensions, for every fixed positive cutoff and globally extended Borel,
increment-even coefficients with the stated stable bounds and common additive
small-jump part. This includes actual kinetic marginals through the first phase
meeting and cutoff-independent stopped estimates. The complete listed dependency
files were inspected, but only the exact construction, scalar/vector reset
calculus and stopping interfaces used by BC25 are asserted as dependencies of
this verdict. The separate conditional PDE theorem SK1--SK4 is not newly audited
here. There is no sticky phase coupling for general coefficients after meeting,
no full kinetic endpoint contraction, no limiting rough-process construction,
and no verdict on the unrestricted target Holder estimate.

VERDICT: **NO_GAP_FOUND** in the stated auxiliary claims, with the nonmaterial
notation clarification recorded below.

## Issues and exact clarification

1. In the prose following BC25.5, `E[(tau cap T/2) M_D]^beta` should read
   `E[((tau cap T/2) M_D)^beta]`. The former can be read as a power of a first
   moment, which is not established and can be unavailable. The preceding
   explicit Holder exponents and the numbered conclusion uniquely identify
   the intended fractional product moment. The derivation below proves that
   moment and BC25.5 directly; no assertion about the first moment is used.
   The author confirmed this meaning. The source was kept frozen during review.

2. No material repair of the mathematical argument is required. In particular,
   the phrase that the scalar construction is unchanged must be read only up
   to the first meeting, as the candidate explicitly requires. Extending its
   sticky continuation to arbitrary hidden kinetic states would be invalid;
   BC25 does not make that extension.

## Most fragile step reconstructed: an actual hidden-state coupling

Write H=T/2, a(t)=T-t, and h=D/a(t). For each off-diagonal pair of full kinetic
states, use velocity-increment branches

    (w,w+h) with q_h(w) = (lambda/2) min(nu_d(w),nu_d(w+h)),
    (w,w-h) with q_-h(w).

Their first-coordinate aggregate density is m_h=q_h+q_-h, and their
second-coordinate aggregate density is the same m_h, since
q_h(u-h)=q_-h(u) and q_-h(u+h)=q_h(u). Also m_h is even and
0<=m_h<=lambda nu_d. The remaining lambda nu_d-m_h is synchronized.
Thus each baseline marginal has exactly lambda nu_d.

The separate branches need not be even. Their **aggregate marginal** m_h is
even, which is the relevant fact: on every finite symmetric annulus, both
removed marginal first moments vanish. Each branch has finite mass when
h!=0, so its small-jump first moment is absolutely integrable. Hence writing
the finite branches without compensation introduces no drift in either
coordinate after adding the two branches. The synchronized infinite-activity
part has its ordinary symmetric compensated construction.

Let r_i=(k_delta(t,X_i,V_i,w)-lambda)nu_d(w). Each r_i is even and supported
on |w|>=delta. Synchronize min(r_1,r_2), put (r_1-r_2)_+ only in the first
coordinate, and (r_2-r_1)_+ only in the second. Two independent finite
proposal envelopes (Lambda-lambda)nu_d 1_{|w|>=delta} suffice. One envelope
is partitioned into common and first-only accepted jumps, whose sum is r_1;
the other supplies second-only accepted jumps. Borel dependence on the full
pair of states is allowed in the acceptance decisions. The intensity of the
proposal envelopes is bounded independently of the state for fixed delta.
The case Lambda=lambda simply has no residual proposals.

Under the kinetic drift, dD=a(t)d(V_1-V_2): the transport terms cancel exactly.
A synchronized velocity jump leaves D unchanged, while the two shifted
branches change D to 0 and 2D. Their equal masses are

    c_(d,sigma) lambda |h|^(-sigma)
      = c_(d,sigma) lambda a(t)^sigma |D|^(-sigma).

Between the finitely many residual proposal times, D is constant except for
these reset/doubling events. After n unsuccessful events their total rate
is bounded above by

    2 c_(d,sigma) lambda T^sigma |D_start|^(-sigma) 2^(-n sigma).

Therefore there is no off-diagonal accumulation on that interval. Every
residual proposal either meets, changes D to another finite nonzero value,
or leaves it unchanged; there are only finitely many such intervals before
H. The common velocity noise has its usual Levy construction and leaves the
difference invariant. The deterministic variation of a(t) changes the branch
and synchronous densities but not this construction: before the next
D-changing event their dependence on time is deterministic. In particular,
this does not demand a closed Markov law in Y.

Equivalently, the first coordinate may use a full lambda-stable marked
Poisson measure and choose the shifted branches by their density ratios.
The aggregate marginal and compensation identities just checked determine
the second coordinate. The difference-event argument prevents the only
possible singular-rate accumulation. The original finite-proposal marginal
law is unique by its recursion from a prescribed stable baseline; thus each
coordinate has the stipulated full kinetic law, rather than merely formal
one-time generator identities.

At first meeting stop this joint construction. Fresh ordinary independent
marginal noises give a valid continuation. No equality of the hidden-state
coefficients at that time is needed. The event D_0=0 is handled by the
immediate stop, so it causes no singular-rate initialization.

## Lyapunov and stopped-moment reconstruction

For 0<gamma<=min(1/2,sigma/2), split the radial integral for the positive
second difference of |D|^gamma at |z|=|D|/2. On the inner region the Hessian
norm is at most C_d gamma |D|^(gamma-2); integrating its quadratic remainder
against nu_d gives C_(d,sigma) gamma |D|^(gamma-sigma). On the outer region,
with r=|z|/|D|, the positive second difference is at most

    2 gamma |D|^gamma (1+r)^gamma_0 log(1+r).

Its radial integral over r>=1/2 converges uniformly for gamma<=gamma_0<sigma.
This independently checks FC5.2 in all dimensions; the one-dimensional
concavity shortcut is not being applied to a vector norm.

After z=a(t)w, the unmatched residual density is even, bounded above by
(Lambda-lambda)a(t)^sigma nu_d(z). Therefore its contribution is at most
(C gamma/2)(Lambda-lambda)a(t)^sigma |D|^(gamma-sigma). The reset/doubling
contribution is

    c_(d,sigma) lambda (2^gamma-2) a(t)^sigma |D|^(gamma-sigma).

As gamma decreases to zero its coefficient has a strictly negative limit,
while the residual upper bound vanishes. A positive structural gamma can
therefore be chosen to give BC25.1, uniformly in delta and the two hidden
states.

Absorb only the difference at the first meeting. On annuli 1/n<|D|<n,
the D-changing rate is bounded; the finite jump gamma-moment exists because
gamma<sigma. Thus the jump Dynkin formula applies to this cost even though
it is nonsmooth at the stopped zero. Removing the annuli is legitimate:
the construction excludes accumulation toward zero without a meeting,
nonnegative terminal costs permit Fatou, and the integral terms are
nonnegative. The same argument restarted conditionally proves the
nonnegative-supermartingale property of |D_stopped|^gamma.

For R>0, this gives the maximum estimate

    P(M_D>=R) <= min(1, |D_0|^gamma R^(-gamma)).

Stopping also at the first |D|>=R, and using a>=T/2 and gamma-sigma<0,
gives the duration estimate

    E[t wedge tau wedge tau_R] <= C T^(-sigma)|D_0|^gamma R^(sigma-gamma).

Exit overshoots cause no difficulty: their cost is nonnegative and is
discarded; it is never bounded by R^gamma. Separating the exit event and
choosing R=T t^(1/sigma) proves BC25.2. Tail integration gives, for the
strict ranges stated in BC25.3,

    E(tau wedge H)^p <= C_p (|D_0|/T)^(sigma p),
    E M_D^q <= C_q |D_0|^q.

If R<=|D_0| the maximum bound is simply the trivial bound one, so the
argument also includes large initial separations. If D_0=0, the stopping
time and maximum vanish exactly.

## Hidden velocity and scaling reconstructed

Since dD=a dA and d(1/a)=a^(-2)dt, semimartingale integration by parts yields

    A_t=A_0+D_t/a(t)-D_0/T-integral_0^t D_u/a(u)^2 du.

The finite-variation multiplier is continuous, so there is no omitted jump
cross term. At capture D_tau=0 and D_0=Delta X_0+T A_0, giving BC25.4
including its minus sign. On S={tau<=H}, and with 0<beta<gamma/(1+sigma),
subadditivity bounds the error by T^(-2 beta) times the fractional moment
of (tau wedge H)M_D. Holder with exponents (1+sigma)/sigma and 1+sigma gives

    E[((tau wedge H)M_D)^beta]
      <= C (|D_0|/T)^(sigma beta) |D_0|^beta.

Both required moments are strictly below their respective endpoints because
beta(1+sigma)<gamma. This proves BC25.5 exactly, with no independence claim
about tau and M_D and no first-moment estimate.

Set r=|Delta V_0|+|Delta X_0|^(1/(1+sigma)) and T=A r^sigma for A>=1,
r>0. Then |D_0|<=(1+A)r^(1+sigma). Substituting into BC25.2 at H gives
C A^(-gamma/sigma). The two terms in BC25.5 are bounded by C A^(-beta)r^beta,
since the second has A-factor

    (1+A)^((1+sigma)beta)/A^((2+sigma)beta) <= C A^(-beta)

and r-factor r^beta. This verifies both parts of BC25.6.

For the spatial component apply the same velocity estimate with exponent
beta/(1+sigma) and multiply by T^(beta/(1+sigma)), using
Delta X_tau=-(T-tau)A_tau. The powers of A cancel, leaving C r^beta, exactly
as BC25.7 states. There is no full-distance contraction hidden in these
estimates. The displayed coarse steering bound has derivative at beta=0
equal to p(epsilon)log(epsilon)+(1-p(epsilon))log(M); positivity of p alone
does not control its sign. This diagnostic is appropriately not described
as a general impossibility theorem.

## Source and hypothesis checks

The inspected local source bytes were checked with `git hash-object
--no-filters` and matched the candidate's frozen references:

- `scalar_coupling_probe.md`: `45292c4a2feb92d0188446803beb88193493c48b`.
  Complete SCP1--SCP6 read. Its same-scalar-state sticky continuation is used
  only in that source, and is excluded from the BC25 extension.
- `focusing_coupling_probe.md`: `d23a8fa861a6001693c303b3f300c2a46d23c454`.
  Complete FC1--FC5 read. The vector positive-second-difference calculation
  and stopped moment ranges were reconstructed above. FC3's closed-focus
  terminal contraction is not imported.
- `same_kernel_coupling_bridge.md`: `8534bd3914824215dbe715243d7f41e839c21089`.
  Complete SK1--SK4 read. Only SK2's baseline-plus-finite-proposal construction
  is needed for this auxiliary lemma. Its hypothetical SK1.2 contraction
  remains an unresolved premise, not an input to BC25.
- `coupling_probe.md`: `db4951cee5f2ffa7472a29b1d9e44834702d4ba1`.
  The cited KP3 statement and proof were inspected. A point process with
  locally finite absolutely continuous compensator has no jump at a
  predictable stopping time, by compensation against that time's graph.
  Continuous position hitting supplies predictability under the stated
  first-hitting assumptions. This only excludes the finite-rate scheduled
  reset discussed in BC25.4 and says nothing about singular accumulations.

No external nonstandard theorem is load-bearing in the extension. The
Poisson construction, compensated jump formula, nonnegative-supermartingale
maximum estimate and Holder inequality are used in the explicit regimes
checked above. Time/velocity reflection changes the sign of the transport
and preserves increment evenness and the same ellipticity bounds, so writing
the lemma for forward time does not alter the backward application scope.
The exact full target remains unresolved.
