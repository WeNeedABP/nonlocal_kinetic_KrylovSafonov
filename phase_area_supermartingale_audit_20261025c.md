# Independent audit of the phase-area supermartingale

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen source, provenance, and verdict

CANDIDATE_VERSION: `phase_area_supermartingale_20261025c.md`, frozen Git
blob `742c106273284264135fc3968dbca38cf922b1a8`, verified from the complete
local source before review. The author's endpoint-clarified revision has
Git blob `1bf4b3e110c9c44a5d50c37ec4971c46b7db6634`; its changed passages
were inspected and are covered by the narrow recheck at the end.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate LLM reviewer from the author,
assigned the complete source and requested stopping-time checks after
finishing unrelated audits. No inherited correctness verdict and no new
subagent. Read the complete source and the complete dependency
`global_phase_area_barrier_20261025b.md` (GPA), inspected Git blob
`1aaa2706ac10b9120878b42fcd16ebc6d07c99fb`. Reconstructed the matrix sign,
supermartingale limits, maximal inequalities, conditional delay, and the
predictable-endpoint argument below. No numerical or formal certification
is claimed. Source and shared checkpoint files were not edited.

SCOPE_CHECKED_AND_NOT_CHECKED: PSM1--PSM5 for the stated actual nonexplosive
simultaneous-tail semimartingale construction, with GPA's pointwise generator
inequality and population restriction in force. The actual process is taken
to have the construction's time-absolutely-continuous jump compensators;
the proof does not construct a new martingale problem. The GPA formulas
needed by PSM were checked directly. No pathwise result for independent
particle copies, adaptive nearest-neighbor replacement rule, projected
occupation theorem, or target regularity estimate is certified.

VERDICT: **NO_GAP_FOUND** under these explicit actual-process hypotheses.

ISSUES / PRECISIONS: no algebraic or stopping-time gap found. Two endpoint
conventions merit explicit wording. First, the terminal time a+h in PSM4 is
random, so deterministic-time absence of jumps alone is insufficient; the
predictability and compensator argument in Section 5 below supplies the
needed justification from the actual construction. Second, if a test is
set to zero at killing, its area hitting bound concerns times strictly
before killing, with the cemetery inverse test equal to zero (equivalently
cemetery determinant +infinity). An inclusive surviving-state endpoint at
a localization time is covered instead by stopping and freezing the test
there. The source's phrase “up to” a common stop should be read with this
distinction; killing must not erase the event one is purporting to count.
When using rational time grids, include the terminal endpoint T explicitly.

## 1. New matrix sign and fixed-regularizer generator

Write a=2/sigma>1. Direct differentiation of the displayed C_h gives

    C_h'=kappa [[2h^(a+1)/(a(a+1)), -h^a/a],
                [-h^a/a, h^(a-1)]].

Its determinant is

    kappa^2 h^(2a)[2/(a(a+1))-1/a^2]
      =kappa^2 h^(2a)(a-1)/(a^2(a+1))>0.

The diagonal entries are positive, so C_h' is positive definite. Thus
C_h increases strictly in positive-definite order with h and tends to
zero as h decreases to zero. For positive definite M=S+C_h,

    partial_h det(M)^(-beta/2)
       =-(beta/2)det(M)^(-beta/2)tr(M^(-1)C_h')<0.

The trace is positive because it equals the trace of the positive
definite conjugate M^(-1/2)C_h'M^(-1/2). Combining this sign with
GPA's `(T+L-partial_h)F_h<=-c eta_h^(sigma/2)F_h` gives exactly

    (T+L)F_h<=partial_h F_h-c eta_h^(sigma/2)F_h<=0.

Reversing the physical transport changes only the off-diagonal signs of
C_h and C_h'; conjugating by diag(1,-1) preserves positive definiteness.

The GPA dependency uses the actual all-q tail intensity and the population
condition ell^2(N-2)>=2(beta+2)L^2. Its frozen-direction Hessian estimate,
annular integration, and absorption of the remaining-time derivative have
the correct signs for this application. In particular no independent-copy
generator inequality has been substituted for the simultaneous coupling.

At fixed h>0, boundedness of the test and its needed derivatives has no
hidden velocity moment requirement. For example, with C_h=[[c,e],[e,d]],

    Z=det(S+C_h)=det S+dA+cB-2eC+det C_h

dominates a positive multiple of 1+A+B. Its physical derivative is
T Z=2dC-2eB, so |T F_h| is bounded. The velocity Hessian bound and stable
small-/large-jump integrability are as in GPA2. Thus bounded-test Dynkin,
or bounded localization followed by its nonpositive drift, applies.

## 2. Monotone passage to the unregularized supermartingale

For fixed h, F_h(S_t) is adapted, bounded, nonnegative, cadlag, and has
nonpositive predictable drift. Conditional Dynkin therefore makes it a
supermartingale. Take a decreasing deterministic sequence h_n to zero.
Positive-definite ordering gives

    F_(h_n)(S_t) increases to U_t=Delta_t^(-beta/2),

including +infinity when Delta_t=0. For deterministic 0<s<t, conditional
monotone convergence yields

    E[U_t|F_s]=lim_n E[F_(h_n)(S_t)|F_s]
                  <=lim_n F_(h_n)(S_s)=U_s.

GPA4.2 gives E U_s<=C s^(-beta(1+2/sigma)) at every deterministic s>0,
so all terms are integrable at positive deterministic ages. There is no
claim of finite U_0 at a degenerate initial configuration. For optional
arguments one can continue to use the bounded F_h; no unproved path
regularity of the extended inverse at zero is needed.

A nonnegative supermartingale can be killed by a common stopping time:
set its value to zero at and after that time, retaining the original
characteristics beforehand. Conditional expectation on survival proves
the supermartingale property. Alternatively stopping and freezing its
value at a common stop gives a supermartingale that retains the endpoint
value. These are different conventions for the hitting event, as stated
above. Neither permits replacing the pre-stop dynamics by a different
drift or by deleting selected jumps.

## 3. Maximal and hitting bounds

On a countable time grid in [s,T] including s,T, Doob's inequality gives

    P(sup_grid F_h(S_t)>lambda)<=E F_h(S_s)/lambda.

Take increasing finite grids, then h_n decreasing to zero. The two suprema
commute: `sup_n sup_grid F_(h_n)=sup_grid U`. Passing a slightly smaller
lambda upwards to the desired level handles a non-strict threshold.
Cadlag S and continuity of determinant identify the grid infimum with
the full time infimum when rational times and both endpoints are used.
Right approximations handle each interior value; left approximations
also detect a determinant tending to zero at a left limit. Consequently

    P(inf_(s<=t<=T)Delta_t<=epsilon^2)
        <=epsilon^beta E U_s
        <=C epsilon^beta s^(-beta(1+2/sigma)).

There is no dependence on T. A countable increasing sequence of horizons
therefore gives the corresponding entire-future bound, using a slightly
larger epsilon first if the infimum is approached only at infinity.

Letting epsilon decrease to zero on each finite interval shows that its
determinant infimum is positive almost surely. Hence U actually has finite
cadlag paths on every positive-age compact interval, after discarding one
null event for a countable collection of such intervals. This conclusion
comes from the bounded-test maximal inequalities, avoiding circular use
of optional sampling for an inverse already known to stay finite.

For bounded theta>=s, conditional maximal inequalities for each F_h after
theta, followed by the same limits, give

    P(inf_(theta<=t<=T)Delta_t<=epsilon^2|F_theta)
         <=min(1,epsilon^beta U_theta)

on theta<=T. The random starting value is essential. Nothing in this
formula supplies a uniform deterministic moment bound at a newly selected
near-degenerate state.

## 4. Label selection does not change the future joint coupling

In a finite M-coordinate simultaneous-tail system, fix N labels. A test
depending only on those labels sees the same common directional event and
the same independent scalar marks for those coordinates. The retained
coordinates' ellipticity and interpolation bounds are unchanged; their
coefficients may still depend predictably on the whole pre-event state.
GPA's pointwise estimate explicitly allows that dependence. Thus its
constants depend on the selected population N and structural parameters,
not the larger population M or the selected label identities.

If I is chosen measurably at a bounded stopping time a, there are finitely
many possible label sets. Condition on F_a and apply the frozen-label
argument on each event {I=I0}; thereafter I is held fixed. The shifted
filtration is F_(a+u), and future coefficients remain predictable. This
uses the original process's conditional semimartingale characteristics,
not a strong Markov property of coefficients depending only on the selected
state. No label replacement or independent-path interpretation is licensed.

## 5. Conditional delay and the predictable endpoint

For h>0 and 0<delta<h, time-dependent conditional Dynkin gives

    E[F_delta(S_I(a+h-delta))|F_a]
       <=F_h(S_I(a))<=(det C_h)^(-beta/2)
       =C h^(-beta(1+2/sigma)).

The last power follows from det C_h proportional to h^(2a+2), a=2/sigma.
The positive regularization delta keeps the test and time derivatives
bounded throughout the conditional interval.

The remaining endpoint must be checked at the random time A=a+h. Let

    A_n=a+h-h/(n+1), n>=1.

Each A_n is a stopping time, A_n<A, and A_n increases to A. Thus A is
predictable. The actual LTA construction has jump compensators absolutely
continuous in physical time. For jumps of size greater than 1/k, integrate
the predictable indicator of the graph {t=A} against the jump measure.
The expected count equals the corresponding compensator integral, which
is zero because that graph has zero dt measure. Localization removes any
irrelevant finite-horizon integrability issue. Taking the countable union
over k excludes every nonzero jump at A. Positions have continuous
transport paths; hence S_I(A-)=S_I(A) almost surely.

It follows that, along delta_n=h/(n+1),

    F_(delta_n)(S_I(a+h-delta_n))
         tends to Delta_I(a+h)^(-beta/2)

in the extended nonnegative sense, including divergent limits at a zero
determinant. Conditional Fatou proves PSM4.1 exactly. Deterministic-time
no-jump assertions alone would not have justified this step; the actual
time-absolutely-continuous compensators do.

Apply the bounded-test conditional maximal inequality at a+h and then
condition again on F_a. Combined with PSM4.1 it yields

    P(inf_(a+h<=t<=T)Delta_I(t)<=epsilon^2|F_a)
        <=C epsilon^beta h^(-beta(1+2/sigma)),

with the event interpreted only where a+h<=T, or with a horizon chosen
larger than the deterministic bound for a+h. The same estimate holds for
the whole remaining global lifetime by increasing finite horizons. The
initial smoothing delay is paid once for this frozen label block; applying
later stopping times to the same block does not require a new delay.

## 6. Coupling versus iid marginal transfer

GPA5 represents particular one-time functionals of a probability measure
as convex Gaussian perspectives and compares a clock mixture with iid
samples of its marginal. That comparison additionally requires the
own-coordinate coefficient rule and conditional iid structure stated
there. Its observable is a one-time determinant inverse moment. None of
the preceding suprema, optional events, adaptive selections, or sample
paths is covered by that convexity identity.

PSM therefore remains a path theorem for the actual simultaneous-tail
coupling. A new coupling after selection may preserve one-coordinate
laws, if separately verified, but it changes the joint future law. Keeping
old labels and following their true coupled future is distinct from
continually selecting current spatial neighbors. Positive area of the
old block also does not control how many new labels occupy a current
spatial packet. The source correctly retains these missing geometric and
replacement-cost obligations and makes no projected occupation or target
regularity conclusion.

## 7. Endpoint-clarification recheck

The revised source `1bf4b3e110c9c44a5d50c37ec4971c46b7db6634` explicitly
includes T in its rational-time argument, restricts zero-after-killing
hitting statements to the times strictly before killing with cemetery
determinant +infinity, and gives the predictable announcement of a+h
together with the time-continuous-compensator justification. Inspection
of those passages confirms that they implement precisely the conventions
and proof reconstructed above. No other mathematical change was presented.
The revised source retains the verdict **NO_GAP_FOUND** in the stated
actual-coupling scope.
