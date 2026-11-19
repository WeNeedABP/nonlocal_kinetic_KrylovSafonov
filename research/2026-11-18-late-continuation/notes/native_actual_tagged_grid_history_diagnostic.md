# An actual tagged finite-state history with an exact fold ledger

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **NDH31**, version 1.
Status: finite-state mathematical construction and numerical diagnostic.
It is neither a continuum approximation certificate nor a proof or
counterexample for PES15/NLA11 or the target theorem.

Exact code:
`../computations/native_tagged_adjoint_history_probe.py`, blob
`f51eb4f4fd74110e301d6920ba01f433fc205046`.
Exact recorded result:
`../computations/native_tagged_adjoint_history_results.json`, blob
`db0e49ef3fc03c081ea7067ab4a136eda5063e2c`.
The code imports the positive weights from the unchanged root
`fold_control_history_probe.py`, blob
`89cbf6c8c79a713f7ab193fcb017160ce687cb4a`.

The purpose is narrow: evolve BOTH immutable tag distributions under
one genuine common finite-state history, while recording its exact
folded-height debit and observed true Shannon entropy. This avoids
testing a current against arbitrary frozen priors. It does not assert
that this finite history approximates the original CPB process.

## 1. Exact forward/backward direction

Let T be the positive transport interpolation in the root code and
C_K its positive explicit paired velocity update. The stored scalar
history satisfies

    u_(k+1)=C_(K_k) T u_k.

Thus the ORIGINAL forward adjoint of that step is `T* C_(K_k)*`,
in this order. The probe does not reverse these two substeps.

For the tagged experiment put `H(u)=min(u,1-u)` and define a COMMON
new finite row q_k by minimizing each paired increment of
`T H(u_k)` over `[lower/2, upper+lower/2]`. Its actual forward
step is `T* C_(q_k)*`. The two tags have the same q_k, and their
initial states are the minimum and maximum of u_N on the v=0 row,
each with probability one half. No tag-dependent row or physical
killing is used.

This row has an exact finite folded-height property. Concavity and
the original Markov update give

    H(C_K T u_k)>=C_K T H(u_k).

For every paired increment, the q interval contains the original
K interval with margin lower/2. Hence

    C_K T H(u_k)-C_q T H(u_k)
       >=(lower/2) dt sum_j rate_j |delta_j^2(T H(u_k))|.

The one-step fold debit is therefore pointwise nonnegative. Its
expectation under the ACTUAL tagged law telescopes exactly to the
loss of expected folded height. This is a finite-state analogue of
the explicit bookkeeping in NLA, not an assertion of the continuum
AW source bound or of the exact CPB selector formula.

The original bit-value error is separately recorded. Fold decrease
alone does not identify that error: transitions to the opposite bit
can have small fold at their receivers. In particular no immutable
fidelity theorem is inferred from the fold ledger alone.

## 2. The independent finite observation

At physical step n, observe the current state through `N-n` further
steps of a fresh constant-row copy of the same finite kinetic chain.
The copy coefficient is `a=lower/16`, at most one eighth of the
actual physical lower row. This is a genuine finite Markov channel
to a common terminal index. Constant velocity convolution is applied
by its exact discrete Fourier multiplier, followed by T*.

The observed conditional Shannon entropy is evaluated directly from
the two resulting nonnegative arrays. Its successive differences are
exact finite-history entropy differences. They have NOT been split
into the continuum PES X, D and copy terms. The discrete output is
not claimed to be FSO's self-similar full-stable observer.

## 3. The two recorded runs

Both runs use `128 x 64`, sigma=1, upper=1, mode=4 and physical
horizon 2. Each uses 136 positive time steps. All numbers below are
discrete quantities in natural logarithm units.

| lower row | initial expected fold | terminal expected fold | accumulated exact fold debit | coarse observed entropy | terminal observed entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.01 | 0.1970322334 | 0.0259783569 | 0.1710538764 | 0.0115930175 | 0.1316282795 |
| 0.001 | 0.0328452925 | 0.0117893988 | 0.0210558937 | 0.0011462271 | 0.0251932827 |

At the nine recorded times the observed entropy increases in both
runs. Thus this probe found no adverse net history at those sampling
intervals. This is not a statement about every individual time step,
all starting priors, other parameters, or the continuum limit.

For lower=0.001 the immutable value error is 0.0328453 initially,
rises to 0.0342978 at time 0.5, and is 0.0298421 at the terminal
time. This explicitly distinguishes that error from the decreasing
fold. The continuum native contradiction requires vanishing errors
at fixed structural contrast; these runs do not supply such a family.

The sampled augmented field in the JSON subtracts
`0.01 M_F/M_F(0)` from the observed entropy. It is merely a diagnostic
normalization. Its coarse value is negative in the lower=0.001 run,
because 0.01 exceeds that run's coarse entropy. This illustrates the
paid-coarse-loss constraint in NLA8; it is not a failed monotonicity
test for an admissibly chosen NLA epsilon. A smaller debit, for
example one quarter of the actual coarse gap, could be chosen without
altering any physical path or the exact fold ledger.

## 4. Checks actually performed and limitations

The minimum available self-transition probabilities are above 0.4089,
so the common physical steps are positive Markov updates. The code
checks nonnegative probabilities, half-mass preservation for each
tag, exact forward/backward fold duality and the pointwise fold
inequality. Maximum duality error is at most `1.12e-16`; maximum
tag-mass error is at most `1.34e-15`; the final fold telescoping
residual has absolute value at most `3.1e-16`. The reported
`minimum_exact_fold_debit` is initialized at zero and records only
a negative violation; zero means no negative debit was found. There
was no negative FFT roundoff in these runs.

The lower-rate kinetic velocity resolution ratios are 4.4311 and
14.0125. These are coarse relative to the small-row kinetic scale,
as the earlier FHC audit explains. Periodic velocity, positive
transport interpolation, and the nearest-neighbor small-core proxy
are artificial. The current row is chosen from the transported
discrete fold, and is explicitly not identified with continuum CPB.
No refinement or PDE convergence claim is made.

The analytical output is the exact finite fold-supermartingale
construction and its correct adjoint chronology. The empirical
output is a same-history entropy/height ledger that did not display
an adverse sampled entropy change. The actual PDE history gate
PES15/NLA11 remains open.
