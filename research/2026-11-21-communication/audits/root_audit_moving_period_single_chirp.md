# Independent audit of MBE36

21 November 2026 UTC. Reviewer: `/root`.

**Verdict: no gap found in the exact moving-period identities or the
single-chirp target estimate for every gamma<sigma/(1+sigma).**
This remains a declared one-dimensional ansatz, not the unrestricted
target or an exclusion of all correlated phases.

Exact complete source reviewed:
`../notes/direct_moving_period_and_single_chirp_backward_test.md`,
Git blob `6eba0f200ce7e67dd57ef6c0963b385cf2db2585`.
All calculations below were independently reconstructed. No external
regularity theorem is needed for the single-chirp proposition.

## 1. Moving periods

Differentiating the full periodic identity at the shifted velocity gives
f_t(v+a)=f_t(v)-a_t f_v(v) and the corresponding spatial identity. The
full collision operator agrees at the two sending velocities. Its
subtraction therefore gives the exact quadratic shift term
a f_x-[a_t+(v+a)a_x]f_v in M2. Both chosen integer shifts are legal on
|v|<1/2, are bounded away from zero, and have a uniformly positive
separation. Subtraction of their divided equations proves M4.

The supremum of |f_v| on one period is at least twice its oscillation
divided by that period. This verifies M5, including the derivative of
the reciprocal period. At zero source on an active region, P_x=0 and
f_x=(P_t/P)f_v. Locally writing eta=1/P solves this first-order identity
as G(t,eta v-eta' x), with the sign in M6 as stated. The assertion is
local and does not infer a new equation for an arbitrary waveform G.

## 2. Exact source tests for the single harmonic

For A cos(eta v-eta' x), increment evenness cancels the sine mark term
of the full original operator. The remaining cosine multiplier lies
between lambda c_sigma |eta|^sigma and Lambda c_sigma |eta|^sigma.
Direct differentiation cancels the eta' v transport contribution and
leaves exactly M11. At x=v=0 this gives both scalar bounds in M12.
When |eta'| is large, choosing a cosine zero with v=0 and x in [1/4,1/2]
gives |A eta''|<=4. Essential source norms suffice by approaching these
points: the row is only used through its fixed multiplier bounds, and
the coefficient of that multiplier tends to zero at the sine test.

## 3. The backward interval and both frequency bounds

At amplitude a>0, A'<=1 guarantees A>=15a/16 on the past interval of
length a/16. If |eta'| at the endpoint is large, a first backward drop
to half its value is impossible: on the putative interval M13 bounds
|eta''| by C/a, so its total change is at most a fixed constant. Thus
eta keeps one monotonic direction with slope at least N/2. It spends
at least half this interval outside |eta|<N delta/8, giving M15.

Integrating A'+c_0 |eta|^sigma A<=1 gives
a<=exp(-c N^sigma a^(1+sigma))+a/16. This is the displayed logarithmic
bound M16 and implies M17 for every exponent strictly below
sigma/(1+sigma). Its time buffer is sufficient.

For the velocity frequency choose beta<sigma and
beta/(1+beta)<gamma_1<sigma/(1+sigma). On the same interval, M17 and the
positive amplitude floor bound the change of eta by
C a^(1-1/gamma_1). If the terminal frequency is at most twice that
quantity, the exponent 1+beta-beta/gamma_1 is positive and bounds
a|eta|^beta. Otherwise |eta| stays above half its terminal value and the
same scalar ODE yields a|eta|^sigma<=C log(C/a). This also gives M19
for every beta<sigma. The earlier interval stays inside M17's time
buffer because the second argument starts at t>=3/8.

## 4. Time regularity and the full norm

M19 and the second bound in M12 make A^(sigma/beta) uniformly Lipschitz
on each positive component. Continuity through its zeros extends that
bound globally and proves the beta/sigma modulus of A. For the final
gamma choose beta>max(gamma,sigma gamma), which is possible in the
declared range. The cosine increment inequality gives the spatial and
velocity moduli in M21.

Using the original equation, the two frequency bounds give
|f_t|<=C A^(-(1/gamma-1)) where A>0. If the minimum amplitude between
two times is small, the amplitude modulus bounds both endpoint values.
If it is larger than eps^gamma, integrating this derivative bound gives
eps^(1-gamma(1/gamma-1))=eps^gamma. This proves M23 without division
at an amplitude zero. Homogeneous normalization restores precisely
||f||_infinity+||h||_infinity on the right of M9.

The estimate permits arbitrary eta in C2 and arbitrary admissible rows;
it is not based on periodicity of those rows in this section. It excludes
this concrete changing-frequency prototype at every fixed tuple. A
nonlinear waveform, nonperiodic envelope, or collection of independent
phases still requires a separate full original-row argument.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
