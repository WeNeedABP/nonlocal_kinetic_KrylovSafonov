# Independent audit: power-weight conversion and the exact zero-temperature debit

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `root_power_terminal_weight_and_heat_edge.md`, frozen Git blob
`fbac7a6c27e3a478f68f6c9c919aef054df0da42`.
Status: **NO GAP FOUND in PWH1--9.** The zero-temperature check below
confirms that removing the heat edge does not alone close the physical
power estimate.

## PWHA1. Observation-uniform terminal-weight modulus

Positivity gives n_t=eta n+b, b<=a_max(1-eta)mu, and
m<=m_t<=(2-gamma)m. Both recent-to-m ratios are at most C/h, and both
recent masses are bounded. The numerator mean-value inequality costs
p(C/h)^(p-1)integral|n_t-n|<=C h^(1-p)(1-eta). The denominator change
costs at most (p-1)(1-gamma)F_p(n_t,m)<=C h^(1-p)(1-gamma).
This proves the stated C(t-s)h^(-p) bound for every common observation,
without a recent-density lower bound or derivative estimate.

## PWHA2. Observation loss and terminal integration

The future covariance is an additional positive Gaussian observation
of fixed gamma_e^x p_R^v. Joint convexity and homogeneity of the power
perspective make its loss nonnegative, also for singular covariance by
approximation. Apply the weight modulus at that same future observation
to obtain PWH8, with exactly the positive heat-loss sign.

Integrating the physical H_p(t)-H_p(t-epsilon) difference leaves just
the two endpoint intervals. Their length is epsilon and their power is
bounded by a_max h^(1-p). The integrated weight remainder, divided by
epsilon, is O_T(h^(-p)). This proves PWH9 with both the conditioning
label and ordered positive-observation regime retained. It does not
bound the positive heat loss divided by epsilon.

## PWHA3. Exact theta=0 test: the critical damping coefficient returns

At theta=0 there is no future Gaussian observation loss. Fix a positive
observation width and write E_p(s,t) for the terminal-weight power,
H_p(t)=E_p(t,t) for the physical power. At the diagonal, TSC's terminal
weight derivatives give

    partial_t E_p|diag
       =-p H_p/h+p B_in/h-(p-1)O_in,

where B_in is the incoming recent source tested by r^(p-1), and O_in
is the incoming whole source tested by r^p. Thus the terminal-time
integrated short-strip edge is the physical time boundary MINUS this
derivative. It contains

    +p H_p/h-p B_in/h+(p-1)O_in.

The full A history production uses post-event weights. Its diagonal
split is physical A collision plus

    p(B_tr-B_in)/h-(p-1)(O_all-O_in).

Subtract that production from the strip edge. The incoming terms
cancel and the remainder is exactly

    +p H_p/h-p B_tr/h+(p-1)O_all,

the original rearranged physical discounted power balance. Non-A
endpoint changes coincide with the physical ones, and the ordinary
physical boundary is retained. The leading p in front of H_p/h is
not a small p-1 coefficient. FPB can make the extra future-remainder
interpolation error vanish in the fixed-h small-strip limit; it cannot
alter this exact derivative or produce strict absorption.

Therefore theta=0 removes the future heat loss but the naive power
conversion reproduces the original source/death identity. A genuinely
new signed finite-strip estimate or a strict coefficient remains
necessary. This corroborates the root's and clock author's independent
zero-temperature calculation and does not claim a full power closure.
