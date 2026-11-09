# A short history window retains the first-order current

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.

Status: **exact finite-channel expansion and method diagnostic; independent
review requested.** This tests a proposed purely geometric cancellation. It
does not refute a native estimate with an additional source-sensitive payment.

## 1. Finite model and the two faces

Let a finite phase Markov chain have a common pointwise generator consisting
of a fixed additive core and a bounded residual jump row. The immutable tag
is carried by the initial joint law. Let `C_tau` be a positive independent
additive observation and suppose its local copy generator matches the fixed
core. On a positive-copy interval all colored observed masses are positive.
The phase generator and the observation depend smoothly on the local time
parameters for this diagnostic.

Let `R(t,tau)` be the ordinary observed binary risk. For a short actual
window `[t,t+h]`, define `S(t,tau,h)` as the risk after observing the actual
upper endpoint through remaining copy age `tau-h`, together with the
residual marks in that window. Known additive marks translate the endpoint
observation by known amounts; this preserves the revealed risk. In a kinetic
analogue the translation would include the known mark time and its shear.
Only the finite additive model is used for the expansion below.

At an empty window let `G` be the incoming residual-mark revelation rate and
`J` its receiving hiding rate. The matched-copy residual current is

    T=G-J.                                          (SCF1)

Extending the lower face backward while fixing the upper endpoint reveals
the event at its receiving observation and contributes `-J_lower`. Moving
the upper endpoint backward, replacing that actual slice by independent
copy and forgetting its mark, contributes `+G_upper`. Thus the limiting
two-face contribution as `h` tends to zero is

    -J+G=T.                                         (SCF2)

There is no automatic cancellation of this first-order term. The upper
face is not a second-order error merely because the window is short.

## 2. Direct small-window expansion

At fixed incoming `(t,tau)`, reveal the residual history over length `h`.
The joint colored masses on a no-residual-event branch have first-order
loss equal to the total marked-rate weighted incoming masses. A one-mark
branch has first-order masses `h m_i^e`; two or more residual marks have
probability `O(h^2)`. Its mark-conditioned posterior is the same before
and after the known additive translation.

The Bayes-risk functional is smooth on positive finite mass vectors. The
perspective derivative and the one-mark expansion therefore give

    S(t,tau,h)=R(t,tau)-h G(t,tau)+O(h^2).            (SCF3)

The hidden core's first-order action cancels with its matching copy-age
change. Formula (SCF3) also follows by first evolving the unaugmented
observation, which changes risk by `-h T`, and then revealing the mark,
which removes `h J`; their sum is `-h(T+J)=-hG`.

The remainder is locally uniform with its first parameter derivatives in
this finite smooth model: it comes from convergent finite matrix exponential
and event-series expansions, and the positive mass denominators stay bounded
away from zero on a sufficiently small parameter neighborhood. This
regularity is stipulated only for the diagnostic, not assumed for the native
measurable coefficient family.

On a fixed native diagonal `t+tau=L`, take

    h_epsilon(tau)=epsilon a(tau),

with a fixed smooth positive `a`. At a fixed positive copy age,

    d_tau S(L-tau,tau,h_epsilon(tau))
      =d_tau R(L-tau,tau)
         -h_epsilon' G-h_epsilon d_tau G+O(epsilon^2)
      =T+O(epsilon).                                (SCF4)

In particular the signed correction `Q=S-R` has derivative `O(epsilon)`
here, whereas the original first-order residual current can be positive and
independent of epsilon. Adding a positive multiple of `S` likewise does not
make the leading current disappear.

## 3. An exact positive current in this class

Use the four-state data and exact rational certificate in
`future_mark_history_risk_chronology.md`, frozen source
`3bfbcf49dcd1dbed4cb03c30656ff523669e5cc3`. Its fixed additive floor is
`A=1/20` on each nonzero mark. After matching its local copy derivative,

    T=112/3125>0,
    G=3213/59375,
    J=217/11875.

The rates are pointwise, common for the phase process, positive and
increment-even. The observation has full support. The script
`experiments/future_history_one_step_exact.py`, blob
`5408a77fdd6b9dd7a3ec4fb5f5b4604ad3191ed8`, and its saved output
`afef05daf281b620ea923b4cd6dd3ac830d7854e` check these values exactly.

At the specified positive observation one may define a local smooth copy
family by its fixed additive-core generator; positivity persists on a small
copy-age interval. A one-sided physical-time expansion from the specified
initial colored masses is sufficient. Alternatively, a small strictly
positive perturbation of those masses preserves `T>0` and gives a two-sided
local positive solution of the finite forward ODE.

Thus (SCF4) has a strictly positive limit. A bound declaring this entire
two-face contribution to be only `O(h/tau^2)R`, with no retained first-order
term or other nonvanishing debit, is false for this diagnostic. It is not a
counterexample to a native inequality that also uses the original small
field source, full posterior jump energy, or folded-row structure.

## 4. Native scope and reopening condition

For the native schedule `h approximately H^sigma`, the numerical clock

    h/tau^2=epsilon_0^sigma/
                  [tau log(e/tau)^(p sigma)]

is integrable when `p sigma>1`. This fact remains useful if an exact
identity FIRST pays the surviving `G-J` by native quantities and leaves a
second-order observation error. It is not evidence that this payment has
occurred. The positive first-order current in (SCF2) survives the generic
short-window construction.

The backward-window label shift theorem of this window pays changes of the
actual posterior or live field across the short physical lag. It does not
identify the two observation priors or remove the current in (SCF2).

The next mathematically distinct test is consequently FPR-specific: use the
folded-curvature relation defining its coefficient, or its relative-height
clock, to pay `G-J`. Repeating time-shift or short-window geometry alone
does not discharge this obligation.
