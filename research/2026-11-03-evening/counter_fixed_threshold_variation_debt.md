# The variation debts hold at a fixed oscillation threshold

Date: 2026-11-04. Author: /root/counterexample, following the root's
fixed-threshold strengthening.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: CTD. The frozen VPD and TVD sources are unchanged.

## CTD1. Definition and exact strengthening

For a real function g on a compact interval I and eta>0, define

    TV^eta(g;I)
      =sup_(finite ordered partitions of I)
                         sum_j (|g(t_j)-g(t_(j-1))|-eta)_+.

Fix eta=1/16. For a continuous proxy 0<=m<=1 on a fixed rectangle
J x B in one spatial dimension, put

    V_eta^x(t)=TV^eta(m(t,.);B),
    V_eta^t(x)=TV^eta(m(.,x);J),
    A_eta^x=integral_J V_eta^x(t)dt,
    A_eta^t=integral_B V_eta^t(x)dx.

Under VPD's actual-law/support hypotheses,

    E[1_{X_t in B}|m(t,X_t)-I|]
             >= c exp[-C(1+V_eta^x(t))^gamma],
    gamma=2sigma/(2-sigma),                               (CTD1)

and consequently

    e_m >= c|J| exp[-C(1+2A_eta^x/|J|)^gamma].            (CTD2)

Under TVD's actual-law/moment hypotheses,

    e_m >= c (1+A_eta^t)^(-(3+2sigma)).                   (CTD3)

The constants may change from VPD/TVD, but eta is fixed once and for
all and does not depend on alpha. Thus these are debts for changes
of a fixed size, not for arbitrarily small oscillations.

For OLU's continuous velocity-averaged sharp profiles m_alpha, all
the original hypotheses and deficit bounds apply. The same
inversions therefore give on every fixed nonempty interior rectangle

    A_eta^x >= c [log(1/alpha)]^((2-sigma)/(2sigma)) - C,  (CTD4)

    A_eta^t >= c [alpha log(2/alpha)]^(-theta/(3+2sigma))-C,
    theta=beta/(1+sigma+beta),  0<beta<min(1,sigma).       (CTD5)

No upper bound for either fixed-threshold variation is proved.

## CTD2. The disjoint-cell counting lemma

Suppose a compact interval is partitioned into N consecutive closed
cells C_j with disjoint interiors. If the oscillation of a continuous
g on C_j is greater than 2eta, choose two ordered points s_j<t_j in
that cell such that

    |g(t_j)-g(s_j)|>2eta.

Concatenate these pairs in the order of the cells and append the
outer endpoints to obtain one ordered partition of the whole
interval. Shared endpoints, if any, are included only once.
Each chosen pair remains a consecutive increment in this partition;
the increments between pairs contribute nonnegative terms. Therefore

    TV^eta(g;I) >=
       sum_(selected cells) (|g(t_j)-g(s_j)|-eta)
                       > eta times (number of selected cells).

The same conclusion follows by arbitrarily close interior pairs
if one wants to avoid shared endpoints. Hence the number of cells
with oscillation greater than 2eta is at most TV^eta(g;I)/eta.

In particular,

    N>TV^eta(g;I)/eta
       implies SOME cell has oscillation at most 2eta.   (CTD6)

With eta=1/16 this is precisely an oscillation at most 1/8. This
lemma does not use or assume finite ordinary total variation.
A continuous function on a compact interval has finite TV^eta:
uniform continuity bounds below the length of every increment
larger than eta, and a partition has disjoint increment intervals.

## CTD3. Spatial debt with the same support loss

Fix t and let V=V_eta^x(t). In the VPD proof replace its number of
spatial cells by

    N=1+ceil(16V).

Partition a fixed compact subinterval of B into N equal cells.
Because N>V/eta, (CTD6) produces a cell of oscillation at most 1/8.
One tag therefore has deficit at least 1/4 at EVERY point of this
cell. The exact TFS phase-support lower bound, with a phase ball
of radius comparable to N^(-1), gives

    risk_t >= c exp[-C N^gamma]
            >= c' exp[-C'(1+V)^gamma].

This proves (CTD1). The integration argument of VPD4 is unchanged:
on at least half the time interval,

    V_eta^x(t)<=2A_eta^x/|J|,

which gives (CTD2). All the stretched-exponential support loss has
been kept.

## CTD4. Temporal debt with the same original crossing loss

Let A=A_eta^t<infinity. On the spatial set

    G={x in B:V_eta^t(x)<=2A/|B|}

of measure at least |B|/2, use

    N=1+ceil(32A/|B|)

equal time cells. Then N>16V_eta^t(x) for every x in G.
The counting lemma produces a cell of temporal oscillation at most
1/8 for each such x, and one wrong tag has deficit at least 1/4
throughout that cell.

The first admissible pair (time cell, wrong tag) in a fixed finite
ordering gives measurable disjoint spatial sets E_(j,i). Time
continuity makes their cell suprema/infima measurable through
rational evaluations. TVD's exact original-law lower domination,

    mu_i(J_j x E)>=c |J_j|^(3+2sigma) Leb(E),

applies to each set separately. Summing over the finite pairs
gives

    e_m >= c |B| (|J|/N)^(3+2sigma)
         >= c' (1+A)^(-(3+2sigma)),

which is (CTD3). Nothing changes in the sequential two-jump payment
or the reciprocal crossing-speed factor behind that domination.

## CTD5. Robustness under small uniform errors

If ||g-h||_infinity<=epsilon, then every increment satisfies

    |Delta g| <= |Delta h|+2epsilon.

Taking positive parts and suprema over the SAME partitions gives

    TV^(eta+2epsilon)(g;I) <= TV^eta(h;I).               (CTD7)

The analogous inequality with g and h exchanged also holds.
In particular, if 2epsilon<=eta/2, then

    TV^(eta/2)(h;I) >= TV^eta(g;I).                     (CTD8)

This pays the harmless clipping/range adjustment for the common
sharp profile on a fixed rectangle. STE/AHB's two-anchor range
estimate gives an O(alpha) uniform difference, on each fixed
compact time-space-velocity region, between the unclipped profile
and its clip to [0,1]. Their averages over one fixed compact
velocity weight consequently differ by O(alpha) uniformly there.
For small alpha, (CTD8) transfers the coarse debt to the
unclipped average at another FIXED threshold eta/2.

The same OLU receiver argument and these debts apply to any fixed
nonnegative smooth compact velocity weight psi with integral one:
the lower bound for the selected receiver channel is uniform on
its compact support. One may therefore use a smooth psi in an
exact weak average identity without losing the faithful-proxy
problem.

By contrast, a perturbation epsilon sin(Nt) has TV^eta=0 whenever
2epsilon<=eta, no matter how large N is. Its ordinary variation
can be of order epsilon N. Thus an ordinary-BV calibration made
from arbitrarily small oscillations does not contradict
(CTD4)--(CTD5) and does not defeat a possible fixed-threshold
upper bound.

## CTD6. Provenance and the central unpaid estimate

Exact sources:

- VPD, counter_faithful_proxy_spatial_variation_debt.md,
  148e0ea29ca0fd471d4c6eb249db3a9e9c2660cd.
- TVD, counter_faithful_proxy_temporal_variation_debt.md,
  5cb41fbb76bc87e9cc82285514a26262c9f34a67, independently audited
  by communication2 in comm_audit_temporal_variation_debt.md,
  0e6a8cb7215ab5531d661d68faeb5e5241979075.
- TFS, ../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md,
  4485189182ba4780faeb435e6d169f94bf32ab90.
- OSD, ../2026-10-28-window/label_rigidity_original_law_spatial_domination.md,
  40a62e217e9118f54d889d1f7dd9528051782d2c.
- OLU, ../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06.
- AHB, ../2026-10-30-window/current_ancient_horizon_curvature_budget.md,
  1f03dfed40ed048469ae409ca9921d6bc36be82c, AHB3's pointwise
  two-anchor range estimate on fixed compact regions.

The new step is exactly the threshold-counting replacement CTD2.
VPD/TVD's actual-law probabilities, limiting order, and fidelity
rate have not been strengthened or silently replaced.

A uniform upper bound on A_eta^t or A_eta^x for these SAME faithful
sharp spatial averages would now contradict sharp failure in d=1.
The original classical kinetic equation has not supplied that
upper bound. The weak time-derivative identity contains both a
spatial flux derivative and a rough source/receiver coefficient
term; controlling ordinary variation by an amplitude bound is
already too strong in general.

Even the inherited sharp Holder modulus with exponent proportional
to alpha does not contradict these lower bounds: a fixed-threshold
oscillation count as large as exp(C/alpha) is compatible with such
a modulus. CTD requires only a logarithmic-power spatial debt and
a power temporal debt.

The unrestricted exact target remains open.
