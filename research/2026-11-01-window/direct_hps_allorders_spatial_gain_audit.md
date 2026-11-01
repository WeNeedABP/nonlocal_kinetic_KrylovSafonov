# Independent audit of the tied-mode all-orders spatial gain

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.

Candidate: `direct_hps_allorders_spatial_gain.md`, Git blob
`be4ab67aaea8b947b2dfd754303a806cea83ad02`.
Dependencies: the positive Fourier majorant and killed-frequency
representation in PPM/SRG. The audit concerns the one-dimensional
support class stated in HSG1, not arbitrary measurable rows.

**Verdict: PASS.** HSG1--6 prove arbitrary polynomial spatial Fourier
decay, hence smooth positive-time spatial marginals, for every
`0<a<=sigma<2`, `epsilon<a0`, and the specified tied superlacunary
support. No resonant-mark hypothesis is needed. I found no material
gap in the bootstrap, its uniformity over word length and mode size,
or the probability conversion. The statement remains solely spatial;
it is compatible with singular phase occupation.

## 1. Exact path bookkeeping

On a finite accepted history let `c_i` be its signed net mode counts.
The total accepted count at most `N` gives `sum |c_i|<=N`, including
histories with repetitions, cancellations, and arbitrary interlacing.
Writing `D(u)=integral_0^u Xi_s ds` gives the exact identities

    Xi=xi+sum c_i k_i,       Eta=D+sum c_i m_i.

In particular `D` is continuous even at accepted writes. The high/low
classification is constant on each open free flight, so low time is
a union of at most `N+1` flight intervals. Event endpoints have zero
Lebesgue time and do not affect the identities used below.

For the minimal `j` with `k_j>=R/(2N)`, all lower spatial writes
together have modulus less than `R/2`. Thus on every low flight
`R/2<|Xi|<3R/2`. The floor in `k_i` causes no error: one only uses
`k_i<=m_i^a`, monotonicity, and the defining strict inequality for
`k_(j-1)`. The finite initial repetitions disappear as `R` grows.

The relation `R<=2N m_j^a` and `m_j=m_(j-1)^2` imply
`m_(j-1)>=(R/(2N))^(1/(2a))`. Consequently
`N/m_(j-1)->0` for `N=O(log R)`, uniformly in the potentially very
large gap containing `R/(2N)`. This direction of the inequality is
important; no comparability of `m_j^a` and `R` is assumed.

## 2. High modes and the continuous bootstrap

Until the first time `|D|=m_j/4`, the largest active high index `J`
has integer coefficient of modulus at least one. All lower velocity
contributions together are at most `N m_(J-1)`. Hence, uniformly
over all `J>=j`,

    |Eta| >= m_J-N m_(J-1)-m_j/4 >= m_J/2.

It follows that, with `lambda=a0 c_sigma |Eta|^sigma`,

    |Xi|/lambda <= C(R m_j^(-sigma)+N m_j^(a-sigma))
                  <= C N m_j^(a-sigma) = E.

The first inequality uses `a<=sigma` to control every arbitrarily
larger active index by `j`. This is the exact restriction on `a`
in this proof. It cannot silently be replaced by `a<1+sigma`.

If cumulative hazard is at most `L`, the high-state contribution
`D_H` has total variation at most `EL`. Set `D_L=D-D_H` and
`M=N m_(j-1)`. At low times,

    |Eta| >= |D_L|-EL-M.

For `p=1+sigma`, the absolutely continuous function
`g(D_L)=(|D_L|-EL-M)_+^p` starts at zero. Almost everywhere,

    |(g(D_L))'| <= p |Eta|^sigma |Xi| 1_low
                 <= C R lambda.

This argument works for positive and negative terminal `xi`; no
monotonicity of `D_L` is required. Integration gives exactly

    |D| <= 2EL+M+(C R L)^(1/p).

For `N,L=O(log R)`, the three ratios to `m_j` vanish:

    M/m_j = N/m_(j-1),
    EL/m_j <= C NL m_j^(a-sigma-1),
    (RL)^(1/p)/m_j <= (2NL)^(1/p) m_j^(a/p-1).

At the endpoint `a=sigma`, their powers remain strictly favorable:
the second ratio is `O(NL/m_j)`, and `a/p<1`. Applying the same
estimate at the first alleged exit contradicts continuity of `D`.
The bootstrap therefore closes on the entire finite history.

## 3. Low-flight hazard contradiction

High time is at most `C L/m_j^sigma=o(1)`. On each low flight of
length `h_i`, `Eta` is affine with slope of modulus at least `R/2`.
Translation-invariant affine coercivity gives

    integral_flight lambda >= c R^sigma h_i^(1+sigma).

There are at most `N+1` low flights. Jensen's inequality therefore
gives

    A_H >= c R^sigma (H-C L/m_j^sigma)^(1+sigma)/(N+1)^sigma.

For fixed `H>0` this exceeds `L` for sufficiently large `R`. Thus
there is no finite history simultaneously having survival to `H`,
at most `N` accepted events, and cumulative hazard at most `L`.
The proof is independent of accepted-word signs or their order.

## 4. Probability and localization

At every actual baseline event the conditional accepted probability
is at most `q=epsilon/a0`. Induction over event histories yields
`P(N_H>N)<=q^(N+1)`. This also rules out finite-time explosion of
the killed process. With only finitely many finite writes, the
frequency on each remaining flight is bounded and has finite
integrated rate on a finite horizon.

HSG4's localized accepted-only likelihood argument is valid. An
equivalent direct verification avoids constructing an accepted-only
process globally. If `d_u` is the death rate, then

    Z_u = 1_{alive at u} exp((1-q) integral_0^u lambda_s ds)

is a nonnegative local supermartingale: its predictable drift while
alive is `Z_u[(1-q)lambda_u-d_u]<=0`. Localize frequencies, event
count, and cumulative hazard. At the first time cumulative hazard
reaches `L`, optional stopping and then monotone/Fatou localization
give

    P(alive on reaching hazard L) <= exp(-(1-q)L).

Survival to `H` with `A_H>L` is contained in that event. Together
with the deterministic exclusion this proves HSG12. Choosing the
two logarithmic constants for any requested power proves HSG2.
The case `q=0` is the free characteristic directly.

Only the first backward `H=h` units are needed, so constants are
uniform over all terminal times `t>=h` in the stated coefficient
time interval. The initial characteristic is bounded by one for
every initial probability. Fourier inversion with arbitrarily high
polynomial powers gives a bounded continuous derivative of every
order of each spatial density, uniformly over those terminal times.

## 5. Scope and remaining gate

This is an all-orders theorem for one actual tied-support generator,
not a summation of fixed-order estimates. It does not require any
spatial-frequency moment or bounded spatial support, and allows
arbitrary Borel time/mark amplitudes within its variation budget.
It does require the specific superlacunary support and `a<=sigma`.
No phase density, velocity density, conditional-law regularity, or
arbitrary-row Holder theorem follows from this audit.
