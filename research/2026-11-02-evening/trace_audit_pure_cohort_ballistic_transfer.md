# Independent audit of the pure-cohort likelihood and ballistic transfer

Date: 2026-11-03. Auditor: `/root/trace_geometry`.
Source: `copy_pure_cohort_likelihood_and_ballistic_transfer.md` (CBT),
frozen blob `239c508d0cffbe2ac68c96eef6e21a68cfe696ff`.
Supporting source read in full:
`copy_terminal_pure_source_cohort_tilt.md` (PCT),
`c4ff309bfaa6d8bd0b2c2a5eec16389641ecf65c`.

Result: **NO_GAP_FOUND** in CBT1--6 in their stated scope.
No Borel-set minorization or original sharp-family contraction follows
from these auxiliary conclusions.

## 1. Exact path likelihood and fidelity transfer

The source has deterministic compensator, so its count on the slab is
Poisson with parameter `m=lambda_A ell h`; conditional on the count,
its event times have the uniform order-statistic distribution. Hence
the terminal weighting by `S=sum exp[(r-s)/h]` size-biases the COUNT
exactly by N, even though its full-history density is not merely N/m.
This gives `N under Q = 1+Poisson(m)`. The inequalities
`N<=S<=exp(ell)N` then give both entropy bounds by Jensen, the
likelihood p-moment order `h^(1-p)`, and the exact total variation
`exp(-m)` when the likelihood is at least one on the event N>=1.

For a bounded test `0<=R<=1`, the estimate
`NR<=R+(N-1)_+` gives the displayed `C epsilon/h+C h` transfer.
Conditioning at every ORIGINAL source retains its actual postvalue
and original continuation, and pays the same bound for a nonnegative
bounded submartingale tested at the distinguished birth. The
deterministic short-subinterval Poisson test shows the `epsilon/h`
loss persists even when epsilon is much smaller than h. It is
explicitly a fidelity-budget calibration, not a sharp PDE profile.

The final version correctly uses CLIPPED errors in CBT10. If neither
unclipped error exceeds one, the usual triangle inequality applies;
if one exceeds one, its clipped value already pays the left side
`1-delta^alpha<=1`. Thus the comparison needs no unsupported
untruncated Q-error bound. It also explicitly retains the additive
`O(h)` term from CBT4.

## 2. Actual-law maximal error and endpoint density

PCT's distinguished time is drawn with density proportional to the
deterministic source weight. Its chronological realization uses the
ORIGINAL law before that time, the genuine source mark at that time,
and the ORIGINAL selected future from the actual postphase. The
uniform upper-row maximal estimate can therefore be applied to each
of the two ordinary-noise pieces. No estimate is applied across the
distinguished mark as if that mark were small noise.

Before birth, the velocity error is the original increment from v0;
after birth, it is that incoming error plus the new original increment
from the actual postphase. The spatial error divided by h is their
time integral over an interval of fixed scaled length ell. Thus both
errors are bounded by a fixed multiple of the two original maximal
increments, with probability at most `C h delta^(-sigma)`.
Integrating its minimum with one yields exactly the three rates
`h`, `h log(e/h)`, and `h^(1/sigma)` in CBT7.

The joint density in CBT8 is the change of variables
`y=(theta-r)w_1`, with Jacobian `1/|w_1|`; integrating it gives the
correct born mass. The remaining mass is the stated unborn atom.
The source hyperplane `w_1=0` has zero mass under its absolutely
continuous mark law. The coupling estimate for arbitrary Borel A
correctly uses its strict inner erosion, so it proves the stated
fixed-open and Lipschitz conclusions without silently upgrading weak
convergence to total variation.

## 3. Remaining quantitative obligation

The sharp comparison only combines a potential
`alpha log(1/h)` separation gain with a proved clipped fidelity upper
bound `O(alpha/h+h)`, plus the bad-coupling mass. Its conclusion is
that THIS estimate combination does not close. It does not state
that the actual sharp-profile error has that lower bound, nor that
additional source-sensitive or signed-current structure is
impossible. The changing-Borel-set and source-fidelity gates remain
exactly as identified in the source.
