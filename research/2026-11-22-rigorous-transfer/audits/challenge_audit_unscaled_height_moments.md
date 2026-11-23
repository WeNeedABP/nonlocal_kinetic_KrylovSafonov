# Independent audit: unscaled height moments through scheduled resets

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

## Exact objects and verdict

Reviewed source:

- `notes/communication_unscaled_height_moments_through_scheduled_resets.md`,
  current Git blob `1b02a828c2ad3a66d2845ff2f461da6e701c13e1`.
- Initial reviewed bytes `dc3a22677d4495be7d55bca1f4755b219f33e928`,
  preserved verbatim at
  `versions/communication_hmr35_dc3a2267.md`.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.**
This is a fixed fractional-moment estimate for an explicitly modified,
piecewise-original reset law. It is not an unrestricted Hölder theorem,
an original-law preservation theorem, or a spatial communication estimate.
The actual original source inequality and the full receiving height are
essential hypotheses.

The revised bytes make the reset-count factor literal and distinguish
live moments from the frozen true-exit ledger. These are the only changes
requested in this audit.

## 1. Scalar inequality

For `a,b>0`, write `u=b/a`. Concavity gives

    D_p(a,b)=a^p[1-p+pu-u^p]>=0.

With `U_p=(2/p)^(1/(1-p))`, if `u<=U_p`, then
`u^p<=U_p^p`. If `u>=U_p`, the defining power inequality yields
`u^p<=pu/2`, whence
`D_p(1,u)>=pu/2` and `u^p<=u<=2D_p(1,u)/p`.
Thus HM1 holds with the displayed `C_p`. In particular no receiving
height cap is hidden in the same-power estimate. The constant is finite
for every fixed `p in (0,1)`; uniformity as p tends to either endpoint
is not asserted.

## 2. Original source and true exits

For `H=1+F>=1`, the complete nonlocal concave chain identity is

    (Y+L_k)H^p = p H^(p-1)(Y+L_k)F
                  - integral D_p(H,H') k nu.

The source upper bound therefore gives `(Y+L_k)H^p<=pA-D`.
At the fixed classical stage, stopped Dynkin with a true exit jump
retains the actual nonnegative terminal height. Dropping that terminal
term proves the integrated deficit bound in HM2; dropping the deficit
instead proves its terminal moment bound. Both are upper estimates with
the correct signs.

If growth requires localization, the asserted native subcritical
integrability and the stated finite-annulus/cap order are sufficient
for this use. In particular the nonnegative deficit can pass by Fatou.
The note does not claim that arbitrary unbounded fields with no growth
control satisfy HM2.

## 3. One independently scheduled reset

For live `|v|<=R` and receiver `u in B_L`,
`|u-v|<=R+L`, so the original receiving measure dominates

    lambda (R+L)^(-d-sigma) du
       = c Unif(B_L)(du).

The null receiver `u=v` creates no issue. Integrating HM1 against the
uniform receiving measure gives

    average H(t,x,u)^p <= C_p[H(t,x,v)^p+D(t,x,v)/c].

Before its scheduled reset, the auxiliary path is the original stopped
path. Independence and uniformity of the reset time therefore allow
integration of this inequality over the genuine original pre-reset
occupation in the prescribed window. The pointwise-in-time moment bound
and integrated deficit bound in HM2 give HM3 exactly, with factor
`C_p(1+(c delta)^(-1))`.

In HM3 the indicator refers to the path being live immediately before
the reset; thus its receiving moment includes a receiver that exits the
source-valid box. Such a receiver is subsequently frozen at its actual
value and never evolves as a live source. A post-reset live moment is
smaller. This convention explains the transition to m_n in Section 5
without zero-killing or revival. HM4 follows directly from Markov's
inequality for the same receiving variable.

## 4. Repetition and dependence on the count

Each new scheduled time is independent of the earlier history and
lies in a later disjoint window. Conditional on the previous reset,
the next pre-reset segment is again an original evolution. Applying
HM2--HM3 to its live distribution gives the conservative recurrence

    m_n <= B_N(m_(n-1)+pAT),
    B_N=C_p(1+N/(cT))>=2

for equally spaced windows of width T/N. Iterating and using
`sum_(j=0)^(N-1)B_N^(-j)<=2` yields the revised literal HM6

    m_N<=B_N^N(m_0+2pAT+1).

The extra +1 is harmless and ensures the displayed form also handles
degenerate initial mass. The separate final-segment term pAT is
explicitly retained. For unequal windows the actual minimum width is
required. Thus no count-independent reset theorem has been smuggled
into HM5.

For fixed geometry, `log B_N=log N+O(1)`. If
`N<=eta log(1/alpha)/log log(1/alpha)` with fixed `0<eta<p`,
then `alpha^p B_N^N->0`. This verifies the stated affordable range;
it does not justify an unrestricted infinite-reset limit.

## 5. Native feature conversion and approximation order

On the actual live compact where `alpha F<=M_*`,

    alpha F <= M_*^(1-p) alpha^p F^p
             <= M_*^(1-p) alpha^p H^p.

This proves HM7. Also `1-exp(-alpha F/2)<=alpha F/2`.
Neither inequality is extended to an exit receiver outside that compact
unless a separate height ceiling is known there.

The reset domination uses all marks into B_L. If the finite annulus
omits `|u-v|<epsilon`, the missing receiver integral must indeed be
retained. At each fixed alpha and classical field, compact continuity
bounds the raw p-height on that compact, so this omitted Lebesgue
integral tends to zero. The note correctly chooses that error before
sending alpha to zero and does not infer an alpha-uniform raw-height
bound. The outer annulus covers R+L, and the original full-tail source
ledger remains distinct from the selected reset channel.

## 6. Surviving unresolved obligation

A finite unscaled moment makes a finite native-height threshold
available after any fixed paid schedule. It supplies no lower bound
for the same-calendar-time spatial overlap of two such schedules.
In particular weak spatial convergence, proximity of sample paths,
or a replacement process with unpaid receiving fields cannot supply
that missing conclusion. The source note leaves this obligation open,
with the correct coefficient and law identity.

