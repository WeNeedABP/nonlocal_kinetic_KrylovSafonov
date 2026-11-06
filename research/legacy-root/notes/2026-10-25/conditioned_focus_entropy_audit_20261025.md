# Whole audit of conditioned covariance focus and entropy

Reviewer: `/root/backward_coupling`, 2026-10-25.

Source: `conditioned_focus_entropy_20261025.md`, frozen Git blob
`4a626f8590f7b9c30db6041b2500cb0b437e9ab3`.

Verdict: **NO_GAP_FOUND for CFE1–CFE3 in their stated scope**. CFE4 correctly
retains the unproved selection of spatial populations. This is a theorem
about one fixed future event, not an arbitrary-set occupation bound or a
uniform Holder estimate.

## 1. Scope and provenance

I read the complete candidate and independently reconstructed the covariance
calculation, Hellinger bound, Doob entropy inequality, and likelihood stop.
I had reviewed the author's completed-law construction CCR, which is one
of the examples to which this note applies. No outside conditioning or
regularity theorem is silently substituted for the stated hypotheses.
No repair to the frozen candidate was needed.

## 2. Repeated focus visits

With `dX=Vdt` and `dV=b dt+dM`, the martingale term in the expectation of
`X dV` vanishes after localization. Subtracting the means gives exactly
`A'=2C` and `C'=B+Cov(X,b)`. The assumed second moments and drift energy
justify these identities and the subsequent absolutely continuous
calculations. Possible martingale jumps do not add a jump to `X` or to
the covariance `C`.

For `R=sqrt(A+eta)` and `w=C/R`, direct differentiation yields
`w'=(B-w^2)/R+e/R`. The estimates `C^2<=AB` and
`|e|<=sqrt(A) g` give `|w|<=sqrt(Bmax)`, `B-w^2>=0`, and the displayed
lower bound for `w'`.

For `F=min(R,epsilon)w`, the derivative on `R<epsilon` is
`w^2+R w'=B+e>=B-epsilon g`. On `R>epsilon` it is at least
`-epsilon g`. The ordinary AC chain rule also applies on the level set;
there `R'=w=0` a.e., and the same lower estimate without the strict
sublevel indicator holds. Thus no boundary measure or count of excursions
is missing. Endpoint control gives `2 epsilon sqrt(Bmax)`. The sublevel
sets increase to `{A<epsilon^2}` as `eta` decreases to zero, so monotone
convergence proves precisely CFE1.1. Closed sublevels follow by enlarging
epsilon and taking a limit. The bound on `int g` is ordinary
Cauchy--Schwarz in time.

## 3. Conditional drift and entropy, including infinite activity

Let `Z_t=h_t/p` be the density martingale. The predictable ratio `q`
is the compensator ratio under the conditional law. If the filtration
contains information beyond the velocity jump mark, it is the predictable
conditional ratio, not an assertion that every post-jump density value is
a deterministic function of that mark. The source explicitly adopts this
interpretation.

For finite intensity and a positive localized density, the compensated
jump formula for the convex function `z log z` gives a jump entropy term

\[
 E_P\int Z_{t-}\,[q\log q-q+1],k_t(w)\,dw\,dt.
\]

Changing predictable expectations from `P` to `Q` removes `Z_{t-}`.
If a jump contains additional information, conditional Jensen bounds this
term by the full density-jump entropy. Continuous martingale information
and other mark types likewise contribute nonnegative convex remainders.
The terminal entropy is exactly `log(1/p)`, since
`Z_T=1_E/p`. Therefore the displayed velocity-mark entropy is bounded by
that number. Positive-density localization, increasing finite mark
truncations, and lower semicontinuity give the same inequality for infinite
activity. An equality for velocity marks alone is not needed or claimed.

The elementary inequality
`(sqrt(q)-1)^2<=q log q-q+1`, including `q=0`, gives CFE2.3.
Factorizing `q-1=(sqrt(q)-1)(sqrt(q)+1)` and applying Cauchy--Schwarz
gives

\[
 |\int w(q-1)k|^2
 \le H\int w^2(\sqrt q+1)^2k
 \le 2H(a^Q+a).
\]

This proves CFE2.2 with its constant. The calculation also justifies the
absolute convergence of the drift integral wherever the two factors are
finite. Under the stopped bound used below both are integrable, and
localization removes any circular assumption of square-integrable drift.
Bounded retained jumps and conditional domination by `1/p` give finite
expected retained quadratic variation under `Q` even before that stop.

## 4. Likelihood stop, stopping jump, and moment bounds

The density identity at the bounded stopping time gives
`Q(tau_eta<=T)=p^{-1} E_P[h_tau 1_{tau_eta<=T}]<=eta/p`.
Càdlàg right continuity handles a jump crossing of the closed lower level;
the density at the actual first crossing is at most `eta`. Histories on
which a zero density is reached have zero conditional probability.

Before stopping, including the pre-jump value at a stopping jump,
`h_{t-}>=eta` and every post-mark label is at most one. Hence
`q<=1/eta`, and the stopped quadratic rate is at most `a1/eta`.
The predictable indicator `1_{t<=tau_eta}` includes the stopping jump.
Combining the entropy and Hellinger bounds now proves CFE3.2. Continuous
label information or a completion mark with zero velocity increment does
not alter the velocity drift estimate.

The modified velocity equals the ordinary stopped velocity, including its
overshoot, and its later position is obtained by free flight. Its path
supremum is bounded by the original velocity path supremum. Conditional
domination therefore gives
`Bmax<=p^{-1} E_P sup_{t<=T}|V_t|^2`. In CCR's completed bounded-jump
setting this is finite by the proved square-integrable martingale bound.
The laws are altered only on the stopped histories of probability at most
`eta/p`. Thus every hypothesis needed for CFE1 is available for that one
modified conditioned population.

## 5. What remains open

Small spatial covariance is much stronger than membership in a small
union of spatial pieces. Conditioning on a different piece at every
observation time creates different likelihood martingales, so their
entropy costs cannot be summed using this proof. The lower variance
condition `B>=b0` also remains explicit; conditioning and dead histories
must be retained before any slab estimate is applied. CFE4 accurately
states these limitations. No arbitrary-set estimate follows from this
whole-audit verdict.
