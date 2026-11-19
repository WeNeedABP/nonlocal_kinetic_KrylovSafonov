# Independent audit of the remaining-risk Stein increment current

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Candidate: `notes/challenge_binary_remaining_risk_stein_current.md`,
blob `1d61449623eb0ddcda9c8e98b248b13a41f45d9d`.

Verdict: **NO_GAP_FOUND in B1--B15 and the explicitly unclosed clock
scope.** I read the full candidate, the complete ICE source
`8559feb0e9ae4eb2651b2b6d3c0988cb68d5887a`, and the complete FPL source
`4ae5439b1002d838a3bdda3de6b1d0026a988dc0`. I reconstructed the
posterior mean estimate, the binary minority-weight argument, both
entropy derivatives and every fraction factor. WIC/BCI are provenance
for distinctions in scope; none of their unproved conclusions is used
in the derivation reconstructed here.

## 1. Posterior increment mean and its carrier

At each fixed incoming history the current increment is a centered
bounded even tilt of a Gaussian with variance a=Q_j s. Gaussian
conditioning gives a conditional covariance bounded above by a
structural multiple of `(a^(-1)I+L^T S^(-1)L)^(-1)`. In the standardized
output variable the derivative of the conditional mean has operator
norm at most `C a sqrt(ell)`, where ell is the largest eigenvalue
of `L^T S^(-1)L`.

The standardized output density is a bounded tilt of a standard
Gaussian, so the bounded-density logarithmic Sobolev comparison and
the elementary Herbst calculation give a sub-Gaussian scale
`a^2 ell` for that mean. Its unconditional mean is zero because the
component increment is centered. Conditional Jensen also gives the
scale a without the small-observation factor. Combining them yields
`a min(1,a ell)`, uniformly in the incoming shift and component.

This reasoning does not require L to be injective. One may condition
through its sufficient statistic on its range, or use the full
positive output covariance and Woodbury identity. Correlations in
the bounded tilt can give a nonzero posterior mean in an unobserved
increment direction, but the covariance derivative estimate controls
that FULL vector as well. The zero map leaves the mean identically
zero. The constants remain uniform under Q_j comparable to q.

Mixing the component estimates proves B3 on the actual joint
history/output measure of mass M. It does not introduce incoming
velocity or independent observation noise into the current F.

## 2. Binary algebra and logarithmic risk factor

Conditional on output O, the exact current is
`K=p beta(1-beta)(m_1-m_0)`. With the candidate's weight A,

    E[A|O]=2 beta(1-beta),
    E[A|F|^2|O]
      =beta(1-beta)(E[|F|^2|O,I=1]+E[|F|^2|O,I=0]).

Conditional Jensen and `|m_1-m_0|^2<=2(|m_1|^2+|m_0|^2)` therefore
give B6 with its stated factor two. For any 0<=A<=1 of mass theta,
the normalized density A/theta relative to the original finite
measure has relative entropy at most log(M/theta). Applying the
entropy variational inequality to the sub-Gaussian square in B3
proves B7. It gives B5 after theta=2R, with constants absorbed into
`log(eM/R)` because R<=M/4.

The same calculation with A multiplied by r=beta(1-beta) proves B8
with mass 2R_2. The candidate correctly refuses the false upper bound
R_2<=R^2/M; Cauchy--Schwarz gives the opposite inequality. Both
current bounds vanish when the corresponding risk is zero. Small
bit populations are retained in R and R_2, not renormalized away.

## 3. Exact entropy signs and Young coefficients

The same bridge dilation with history fixed gives the current
`-(1/(2s))div(LD_i)`. Differentiating the decreasing Gaussian
covariance gives `-(theta q/2)D^2:(LL^T p_i)`, an ANTI-HEAT term.

For the bounded convex binary entropy, first variation is log beta
on bit 1 and log(1-beta) on bit 0. Integrating the current by parts
therefore gives exactly

    (1/(2s))int K dot L^T grad beta/[beta(1-beta)].

The anti-heat Hessian contributes positive `(theta q/2)F_L`.
Young's inequality bounds the absolute current by

    (theta q/4)F_L
      +C/(theta q s^2) int |K|^2/(p r).

Since zeta=q s min(1,q s ell), substitution of B5 produces precisely
`(C/theta) min(1,q s ell) R log(eM/R)/s`. Thus B12 has the correct
q and s powers; no inverse age was lost.

For the concave Brier risk, quotient differentiation instead gives
the current `-(1/s)int K dot L^T grad beta` and the negative
anti-heat term `-theta q int p|L^T grad beta|^2`. Young and B8 give
B13 with one half of this negative quadratic term retained. The
candidate keeps the real Shannon and Brier endpoint differences.

## 4. The complete fraction integral

Set z=q ell_*. Woodbury gives

    ell(s)=ell_*/[1+theta z(1-s)],
    k(s)=min(1/s,z/[1+theta z(1-s)]).

For z<=1 the minimum is the second branch throughout and its integral
is `theta^(-1)log(1+theta z)<=z`. For z>1, its exact crossing is

    s0=(1+theta z)/[(1+theta)z].

The first branch interval has integral
`theta^(-1)log(1+theta)`, and the remaining integral is
`log[(1+theta)z/(1+theta z)]<=log[(1+theta)/theta]`.
This proves B14 with a finite C_theta and no omitted small or
terminal fraction. The eigenvalue formula is valid for a general L
because each eigenvalue of the precision matrix undergoes the same
increasing map x to x/[1+theta q(1-s)x].

The function x log(eM/x) is increasing on the relevant interval,
so a genuine bound R(s)<=R_* on this SAME bridge yields B15.
Keeping the exact variable-risk integral in B12 is indeed stronger.
The positive terminal covariance and the sub-Gaussian domination
justify the displayed integrated endpoint limits; no terminal
conditional history is exchanged with a fresh prior.

## 5. Scope

The immutable bit is a function of the incoming history and stays
fixed while one actual bridge fraction varies. An auxiliary Bernoulli
coin used to encode arbitrary predictable weights can retain intrinsic
uncertainty even with complete history observation, as the candidate
states. A terminal Doob weight also has an extra current and cannot
be substituted for this fixed bit without that term.

The stable clock integral still leaves the explicit critical
`int R_*(r)log(eM/R_*(r))dr/r`. Merely having R_*(r)->0 does not
pay it. No sign for its physical chronology or fine spatial trace
has been established by B1--B15. The audit certifies the auxiliary
remaining-risk current estimate and its precise anti-heat ledger,
not a solution of the target.
