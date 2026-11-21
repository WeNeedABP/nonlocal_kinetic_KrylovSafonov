# SMH36 — The scalar minimum retains a weighted-rate Hellinger reserve

Date: 2026-11-21 UTC. Author: `/root/contact_current`.
**Exact auxiliary full-receiver inequality; independent audit requested.**

JRC36 retains the nonnegative excess above the separate receiving-height
minima. This note identifies an additional meaning of that excess. It
controls the actual observer/height weighted receiving rate relative to
the optimizing rate, without any receiving-height comparability premise.
For the DHC36 weight, the optimizing rate is close to one when the log
observer ratio is small compared with the sending tail parameter. No new
law, entropy budget, or normalized-current bound is inferred from that
algebra alone.

## 1. A general constrained-minimum inequality

Let g be positive, strictly decreasing, strictly convex, and continuously
differentiable on `[0,infinity)`, with g tending to zero at infinity.
Assume in addition that `sqrt(g)` is convex. Fix a sending height H>=0
and positive sending and receiving test values B and B'. Define

    c=-g'(H)B>0,
    F(Y)=B' g(Y)+cY,
    Y_*=argmin_(Y>=0) F(Y),
    R(Y)=F(Y)-F(Y_*)>=0.                                (S1)

The minimizer exists and is unique, since F is strictly convex and
coercive. It is a scalar comparison value; Y remains the TRUE receiving
height of the original marked law.

For every Y>=0,

    R(Y)>=B' [sqrt(g(Y))-sqrt(g(Y_*))]^2.                (S2)

To prove this, put l=sqrt(g). Its convexity gives

    g(Y)-g(Y_*)-g'(Y_*)(Y-Y_*)
      =[l(Y)-l(Y_*)]^2
       +2l(Y_*)[l(Y)-l(Y_*)-l'(Y_*)(Y-Y_*)]
      >=[l(Y)-l(Y_*)]^2.                               (S3)

The exact decomposition of R is B' times the left side of S3 plus
`[B'g'(Y_*)+c](Y-Y_*)`. At an interior minimizer the last coefficient
is zero. At the boundary minimizer Y_*=0 it is nonnegative and Y>=0.
This proves S2 including the true height boundary.

Write

    r=B'/B,
    rho(Y)=r g(Y)/g(H),
    rho_*=r g(Y_*)/g(H),
    W=g(H)B.

Then the normalized form is exactly

    R(Y)/W >= [sqrt(rho(Y))-sqrt(rho_*)]^2.              (S4)

This is stronger than a comparison restricted to heights near H.
It also survives an actual conditional receiving-height law: if the
expectation is over that law at a fixed original source and physical
mark, Jensen's inequality gives

    E R/W >= E[sqrt(rho(Y))-sqrt(rho_*)]^2
          >=[sqrt(E rho(Y))-sqrt(rho_*)]^2.              (S5)

The middle expression in S5 means the expectation of the square.
The last step follows from concavity of the square root, or directly
from the elementary Hellinger formula. No conditional law is changed.

## 2. Exact DHC parameters and the optimizing rate

Use the exact DHC36 tail weight

    T(u)=integral_u^infinity exp[-exp(v)]dv,
    g(H)=T(1+epsilon H)/T(1),
    Q=exp(1+epsilon H)>=e,
    kappa(Q)=exp(-Q)/T(log Q).                          (S6)

For E an exponential random variable of mean one,

    1/kappa(Q)=E[1/(Q+E)],
    Q<=kappa(Q)<=Q+1,
    1<=kappa'(Q)<=[1+1/Q]^2.                            (S7)

The first identity follows by the substitution t=exp(v). Jensen gives
the two-sided bound for kappa, and differentiation gives
`kappa'=kappa^2 E[(Q+E)^(-2)]`. The lower derivative bound is
Cauchy--Schwarz; the upper follows from `(Q+E)^(-2)<=Q^(-2)`.

This g satisfies the hypotheses of Section 1. In particular

    g g''/(g')^2=Q/kappa(Q)>=Q/(Q+1)>1/2,               (S8)

which proves convexity of its square root.

Set A=log r and

    Q_*=max(e,Q+A),
    a_*=exp(Q+A-Q_*) in (0,1].                         (S9)

The true constrained minimizer and its rate are

    Y_*=[log Q_*-1]/epsilon,
    rho_*=[kappa(Q)/kappa(Q_*)] a_*.                    (S10)

The factor a_* is essential on the boundary branch Q+A<e. Formula S10
there reads `rho_*=exp(A) T(1)/T(log Q)`, as direct substitution
requires. On the interior branch it is simply the hazard ratio
`kappa(Q)/kappa(Q+A)`.

There is a numerical constant C, independent of epsilon, H, B, and B',
such that

    |A|<=Q/2  ==>  [sqrt(rho_*)-1]^2<=C (A/Q)^2.        (S11)

Indeed rho_*(0)=1. On an interior part of the interval `|A|<=Q/2`,
S7 gives `|partial_A log rho_*|<=C/Q`, since Q+A>=Q/2.
On the boundary part that derivative is exactly one; such a part is
possible here only if Q<=2e, so it is again at most 2e/Q. The two
branches agree continuously. Integrating the derivative bounds log
rho_* by `C|A|/Q`; this stays in a fixed bounded interval and proves
S11 by the elementary exponential mean-value bound.

Combining S4 and S11 yields the useful global-in-Y estimate

    |log r|<=Q/2  ==>
    [sqrt(r g(Y)/g(H))-1]^2
       <=2 R(Y)/(g(H)B)+C [log r/Q]^2.                 (S12)

The sending Q, not the receiving height, appears in the condition and
the remainder. In particular S12 imposes no bound on the original
activity `integral(sqrt(g(Y))-sqrt(g(H)))^2 k nu` divided by g(H).
The observer ratio and the height ratio are kept together.

## 3. An exact tangent-rate entropy formula

There is a second exact form of the same excess. For the actual
receiving `Q'=exp(1+epsilon Y)` put `s=Q+A`. Direct substitution gives

    epsilon F(Y)/c=exp(s) T(log Q')+log Q'-1,
    R(Y)/(g(H)B)
      =kappa(Q) integral_(Q_*)^(Q') [1-exp(s-q)] dq/q.  (S13)

The orientation of the integral is retained when Q'<Q_*. In that case
the minimizer is necessarily interior. Let theta=Q'-Q_* and
`Phi(a)=a-1-log a`. Then

    R(Y)/(g(H)B)
      >=[kappa(Q)/max(Q_*,Q')] Phi(exp(-theta)).        (S14)

For theta>=0, the denominator can be replaced by Q'; the numerator
integrates to `theta-a_*[1-exp(-theta)]`, which is at least
`theta-1+exp(-theta)`. For theta<0, a_*=1 and reversing the integral
allows the denominator Q_*. This proves S14 on both branches.

The actual tangent-weighted rate is

    rho_hat=r [-g'(Y)]/[-g'(H)]
           =exp(s-Q')=a_* exp(-theta).                 (S15)

Consequently S14 controls both

    rho_hat-a_*-a_* log(rho_hat/a_*),
    [sqrt(rho_hat)-sqrt(a_*)]^2,                        (S16)

with the reciprocal of the displayed factor in S14 retained. These
quantities equal `a_* Phi(exp(-theta))` and are bounded by that value,
respectively. On `max(Q_*,Q')<=C_0 Q` their cost is at most C_0 times
the normalized excess. There is no unrestricted constant hidden when
the receiving Q' is much larger than Q.

The actual g-weighted rate and the tangent-weighted one differ:

    rho(Y)=[kappa(Q)/kappa(Q')] rho_hat.                 (S17)

S4 is the cleaner global estimate for rho. S14--S17 retain the exact
entropy structure and may be useful when the native tangent-source
coupling of JRC36 is used.

## 4. Placement in the actual full current

In JRC36 notation the complete one-mark product remainder is

    C(Y)=g(Y)B'-g(H)B-g'(H)B(Y-H)
        =g(H)B f_H(log r)+R(Y).                        (S18)

Apply any original even-row estimate for f_H to the FULL original row.
The second term is nonnegative on each actual mark, and S4 or S12 may
be integrated on any selected original marks without changing the law.
If a finite common-receiver channel is also used for JRC's native pair
constraint, it selects part of this same R; a proof must allocate its
fractions if it uses both lower bounds. The two bounds are not two
independent copies of the reserve.

For an outputwise Brier test `B=K_h(y-z) beta_i(y)`, the post/pre ratio
is exactly `r=K_h(y-z')/K_h(y-z)`. The receiving Y is independent of
the artificial observer output conditional on the true physical source
and mark. Thus the same actual Y must satisfy S4 at all outputs; its
separate minimizing comparator Y_* may vary with y. This distinction is
retained when integrating the inequality. One may instead use the
integrated frozen test `B_i(z)=integral K_h(y-z) beta_i(y)dy`, but then
r is the ratio of those integrated tests. These are different valid
inequalities; they cannot be interchanged inside a normalization.

On a declared positive finite source/mark measure, S5 also bounds the
Hellinger deviation of the averaged actual receiving rate. It does not
construct a Doob transform or an auxiliary process. No ellipticity or
increment evenness is asserted for a row multiplied by rho or rho_hat.

## 5. What this does and does not resolve

FSP36's sufficient small-activity condition compares g(Y) with g(H)
before including the observer. S12 instead pays the deviation of the
actual product rate `r g(Y)/g(H)`. Thus a large original height activity
does not by itself make this comparison useless: it may cancel a large
observer ratio in the actual product, and any deviation from the scalar
optimizer is part of the positive current.

There remains a substantive obligation. The full receiving balance must
compare this retained excess, with its actual output dependence and
source/mark multiplicity, to the SAME adverse copy current. Neither the
global finite height reservoir nor S4 alone bounds R divided by the
possibly rare overlap. S12 also does not cover marks with `|log r|>Q/2`
without a separate argument. The native two-colour constraint of JRC36
and the fact that the actual receiver cannot depend on an artificial
output are possible additional inputs, not conclusions of this note.

## Exact antecedents and provenance

* JRC36 `current_joint_receiver_constrained_height_reserve.md`, blob
  `d183fe9f8597e295607b0f0462d148fdab738808`; matching independent audit
  `6459b23422e77f45d6a93176d010bc3111619648`.
* DHC36 `particle_double_exponential_height_conjugate_and_noise_cap.md`,
  blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`; scoped audit
  `df59e3823658458ec4c20679d2920fcecbcc605b`.
* WTA36 `particle_weibull_tail_height_affine_coercivity.md`, blob
  `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`, records the elementary
  convex-square-root debit used in S3. The new step here is centering it
  at the constrained receiving minimizer, with the boundary term retained.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
