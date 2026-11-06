# Independent audit of posterior energy moments and growing reset rates

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the frozen auxiliary result**.

Frozen candidate: `posterior_energy_moments_and_control_rate_20261026b.md`
(PEM), author `/root`, Git blob
`5e494cdde8a2e303602f995abfa8845ec2e9e9de`.
The complete candidate was read. Supporting PFG was read and separately
audited at `0df61deeeb472fd1733ff92ac9627c68037e24f7`; the complete CPR
`concave_power_reset_energy_20261026b.md` was read at
`fab83c089f16c6950eca247eed7decfdac9ec80f`.
The reviewer authored BPE/FRP/ABR predictor notes but did not author PEM
or CPR. The review distinguishes actual Poisson-added controls from the
different factorial descendant measures in PFG/FPE.

## Conditional energy and moments

PFG's predictable jump representative permits compensation after any
stopping time. Keeping only the interior jump variation therefore gives

    E[A_T-A_tau|F_tau]
      <=E[(phi(W_T)-M_tau)^2|F_tau]
      <=M_tau(1-M_tau)<=min(1/4,F_tau).

The inequality remains valid with nonjump exits, additional martingale
variation, and predictable martingale jumps: those omitted contributions
are nonnegative. A itself is the stated time-integrated interior energy
and is continuous and absolutely continuous in time. In particular
EA_T<=epsilon, independently of any phase-density estimate.

For continuous increasing A, the future-increment identity in PEM1 is
correct. Conditional induction gives

    E[(A_T-A_tau)^n|F_tau]
      <=n! C^(n-1) E[A_T-A_tau|F_tau].

For the actual absolutely continuous A, its predictable density allows
the conditional projection inside the nonnegative time integral by
Tonelli and localization. The claimed more general continuous-A version
can alternatively be justified with inverse-level stopping times:
write the power as an integral over levels y<A_T-A_tau, stop at the
first level A_tau+y, and apply the conditional induction there. This
also avoids any assumption that a singular Stieltjes density exists.

Using C=1/4 gives E A_T^n<=n!4^(1-n)epsilon. Summing the nonnegative
power series yields the stated exponential bound for theta<4. The
noninteger estimate follows from x^p<=x+x^ceil(p), and factorial growth
indeed gives C_p^(1/p)=O(p). These are linear-deficit moment bounds;
the stronger epsilon^p factor is neither true in general nor claimed.

## Likelihood transfer and actual controlled-law scope

Holder with conjugate exponents b and p=b/(b-1) gives the displayed
energy bound because the original energy has a finite p-th moment.
Under Q, A remains the same ORIGINAL-kernel path functional; it need
not be the quadratic variation of the predictor under Q. The bounded
terminal and stopping-time errors use E_P F_tau=epsilon and
F_tau^p<=F_tau. Time integration then contributes only T. No relative-
entropy-only estimate is used for the unbounded energy.

On the enlarged original-channel space, bounded predictable theta gives
a genuine finite-point-process stochastic-exponential density. Raising
it to power b factors it into the exponential martingale with multiplier
(1+theta)^b and the compensator correction

    integral q[(1+theta)^b-1-b theta]H_r(du)dr.

The correction increases with theta>=0. Its upper bound is exactly
mu[(1+r_*)^b-1-b r_*], because H is a probability density while alive
and the added rate is zero after death. The auxiliary exponential is a
true martingale by bounded rate/multiplier on the finite horizon.
Predictable state dependence and label-dependent controls are permitted.
Projecting away the auxiliary marking decreases the L^b moment by
conditional Jensen. Every other original jump remains present.

The total controlled kernel may be non-even, which the candidate
states explicitly. It is an auxiliary likelihood-admitted law, not an
asserted member of the original elliptic class. The original stopped
record and its terminal predictor are retained, so no new probability-
of-exit error enters this transfer.

## Growing-rate calculation

Set L_0=log(1/epsilon), r_*=a L_0/(mu log L_0), and
b=1+c/log L_0. Then

    epsilon^((b-1)/b)
       =exp[(-c+o(1))L_0/log L_0],

    (mu/b)[(1+r_*)^b-1-b r_*]
       =[a(e^c-1)+o(1)]L_0/log L_0.

The energy-moment prefactor has logarithm O(loglog L_0), negligible
on this scale. The optimizing c=log(1/a)>0 gives

    a(e^c-1)-c=-(a-1-log a)<0,  0<a<1.

Hence the stated exponential-in-L_0/log L_0 decay is correct for actual
Poisson-added reset processes at that rate. The endpoint and occupation
prediction errors have the same leading exponent without the moment
prefactor. Monotonicity covers smaller uniform rate bounds. The fixed
positive mu and fixed a<1 are necessary to the displayed asymptotic
statement and are included in the candidate.

## Provenance and final limitation

CPR already supplies an analytic finite-control transfer with retained
original dissipation; PFG/FPE already permit comparable growing numbers
of factorial generations. PEM's useful distinction is a generic bounded-
martingale moment argument and an explicit rate for an ACTUAL added-
Poisson control law. It does not convert the descendant population
measure into that law or claim a new finite-control principle.

No structural positive same-time spatial overlap, uniform controlled
density, total-variation fast-reset limit, or target Holder conclusion
follows from the proved bounds. The candidate retains these restrictions
correctly. No repair was required during this audit.
