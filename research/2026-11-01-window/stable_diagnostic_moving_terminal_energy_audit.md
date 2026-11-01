# Audit of the fixed-lag Hilbert energy payment

Date: 2026-11-01. Auditor: `/root/stable_diagnostic`.
Result: **NO_GAP_FOUND** in the moving-terminal energy argument, with
the fresh-label Palm identification retained as an explicitly separate
input. This does not assert closure of the physical-current gate.

Audited snapshots:

- `carrier_packing_moving_terminal_palm_energy.md`, blob
  `fea72cc9e7a50883a7f665822d2e43368fd05343`, MPE2--4.
- `lower_activity_palm_reclassification_verification.md`, blob
  `817e039af5100b1ccc478140de9f45631b5a7f11`, PRV6.

The scalar fresh-category comparison in MPE1/PRV1--5 is being audited
separately. The reconstruction below uses precisely its conclusion:
the incoming selected-channel mean response is a conditional average
of the jump of the same full-history future-reward potential at an
actual REST event, and the selected-to-REST Palm density is bounded.

## MTA1. One terminal Hilbert variable, not a different arbitrary payoff

Fix a deterministic horizon T and the complete retained time/q clock C
on this horizon. Conditional on almost every C, let G_s be the usual
filtration containing the original physical/control history and past A
information. Let b_u be the actual accepted A-source compensator rate,
including its bounded flag multiplier, with 0<=b_u<=b_max. The source
rule and b are unchanged by a current B/REST reclassification.

The random map b: u -> b_u is a strongly measurable element of the
separable Hilbert space H=L2([0,T],du), with squared norm at most
b_max^2 T. Hence

    M_s=E[b | G_s,C]

is an H-valued square-integrable martingale. On the usual conditional
filtration it admits a cadlag H-valued version. For finite orthonormal
projections, scalar martingale isometry bounds the sum of squared jump
norms by the terminal martingale increment variance. Increasing the
projections and using monotone convergence therefore gives

    E[ sum_(s<=T) ||Delta M_s||_H^2 | C ]
        <=E[ ||M_T-M_0||_H^2 | C ]
        <=E[ ||b||_H^2 | C ]<=b_max^2 T.             (MTA1)

This argument does not require a martingale representation theorem,
Markov state, differentiable source rate, or absence of additional
continuous martingale noise. The latter only contributes nonnegative
energy which is discarded.

## MTA2. Exact evaluation on a moving lag

For s<=t, define the deterministic H vector

    k_(s,t)(u)=h^(-1) exp(-(t-u)/h) 1_(s<u<=t).

The conditional expected future source reward is

    R_s^t=<k_(s,t),M_s>_H.

The compensator identity used here is valid under the retained clock
by RSG; it is an identity of conditional expectations of the actual
birth sum. It does not replace its realized jump path by its compensator.

For fixed l>0, s -> k_(s,s+l) is continuous in H. This follows directly
by translation continuity in L2 after extending the kernel by zero.
On a path where M is cadlag in H, the resulting scalar process therefore
has, at every jump s in its time range,

    Delta [<k_(s,s+l),M_s>]
        =<k_(s,s+l),Delta M_s>.                    (MTA2)

The prevalue on the right uses the SAME terminal s+l. There is no
derivative in terminal time and no restriction of a two-parameter
Lebesgue-null set to an unverified diagonal. This is the decisive
improvement over using only separate scalar energy estimates for each t.

The kernel norm is exactly

    ||k_(s,s+l)||_H^2=(1-exp(-2l/h))/(2h)
                        <=min(l/h^2,1/(2h)).       (MTA3)

Thus Cauchy--Schwarz at each actual REST event, followed by MTA1, proves

    E sum_(s<=T-l, REST) |Delta R_s^(s+l)|^2
         <=b_max^2 T (1-exp(-2l/h))/(2h).           (MTA4)

The estimate is uniform in C and can therefore be integrated over the
clock without an additional clock-entropy or clock-intensity factor.

## MTA3. Versions at current events and actual scope

The H-valued construction supplies a single joint version for the
entire family of linear functionals k_(s,t). One may initially identify
the potential at deterministic rational s,t and then use conditional
expectation in H, its cadlag version, and continuity of the kernel.
At an actual REST event the running-source integral has no jump; the
current event is not A. The jump in MTA2 is consequently the pre/post
future-potential difference used in the Palm comparison. No pointwise
representative b_u of an L2 class is evaluated at a random jump time.

For a deterministic measurable terminal choice t=t(s), the same bound
for the pre/post difference follows by applying Cauchy--Schwarz to
`<k_(s,t(s)),Delta M_s>` and its maximal kernel norm. If t(s) is
discontinuous, this is a same-terminal pre/post evaluation, not a claim
that the composed scalar process has no additional deterministic jumps.
The fixed-lag case in MPE/PRV is continuous and has no such qualification.

A full-horizon q clock can be used directly: retaining physical B marks
is unnecessary for this energy proof. Future q increments after t are
independent of the complete original/A history through t because the
selected channel has deterministic Poisson characteristics in that
filtration. Thus they do not alter conditional values of source rates
at u<=t. Past B labels can be revealed in the intermediate full history;
their irrelevance to the future after that history is supplied by the
fresh-marking comparison, not by a phase Markov assertion.

Combining MTA4 with that comparison and the quadratic upper bound for
the same-old-component psi Bregman divergence yields

    integral_0^(T-l) B_Palm(s,s+l) ds
        <=C b_max^2 T min(l/h^2,1/h).               (MTA5)

In particular this quantity tends to zero as l tends to zero with h
fixed. The bound concerns the incoming changed-clock prior. It is
stronger than a strip average but does not estimate the separate
physical transport current, its source contribution, or a strict
entropy coefficient.
