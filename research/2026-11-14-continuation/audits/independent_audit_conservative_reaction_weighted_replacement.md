# Independent audit of conservative reaction-weighted replacement

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.

Exact source read in full:

- CRR v1, `../notes/conservative_reaction_weighted_replacement_and_exact_decoder_work.md`, blob `746615eb0613fe12b861fc2901f33e0bea924a6e`.

Result: **PASS for the actual positive-prefix population, critical
aggregate event clock, low-risk complete-current cancellation, lower
barrier, and exact error-work identities.** No native fine transfer is
proved by these statements. This is a separate mathematical
reconstruction, not formal verification.

## Population and nonlinear source

The receiving g cancels the divisor g(W) in the birth measure. Both
raw focal colors therefore have the density beta a_post lambda, and
their masses are beta T. Fresh common convolution preserves equality.
The uniform main death coefficient is 2 beta T/P because each color
has g mass P/2. Together with the exact bounded average L_q g/g in
that color, this gives P_i'=0 without replacing a selected death by
a uniform one or deleting the scalar normalization.

The nonlinear source has the required positive-prefix continuity.
For example its coefficient for color zero is

    u^2 q_0/p_0+u(1-u)q_1/p_1.

Multiplying its variation by p_0 bounds derivatives in q_0 and q_1
by u^2 and (1-u)^2, respectively. The derivatives in p_0,p_1 are
bounded on the cone 0<=q_i<=m_k p_i after the same multiplication.
This is the relevant weighted estimate for the conditional source
disintegration; the unweighted ratios individually need not be
Lipschitz at a zero color. The RWB zero conventions are consistent.
The fixed masses remain positive, and all rates and unweighted-tail
source constants are finite on a positive tau prefix. These facts
give the claimed mild construction in the weighted variation norm.

The exact reaction bound T<=sigma P/z yields delta<=C/(tau z).
Its integration uses dt=tau dz, giving C log(z_f/z_0). This controls
only total weighted events and the uniform death rate; a conditional
parent birth rate can be larger.

## Full current and first crossing

The old-posterior source risk is at least beta m_tau T/2. The death
risk is delta R=2 beta T R/P. Their difference is at least

    beta m_tau T/2 * [1-4R/(m_tau P)].

Since every binary Bayes risk is at most one quarter of observation
mass, R<=m_tau P/4, this expression is nonnegative. On
R<=m_-P/8, beta=4/(m_tau tau) makes the difference at least T/tau,
which cancels exactly the centered terminal reaction. All lower-age
and original-core negative forms remain. The scalar ground
normalizations contribute at most C R in absolute value.

With tau=tau_*exp(-z), the resulting small-risk inequality implies
that z exp(-C tau)R is nondecreasing as z increases while the path
stays in that region. Choosing a barrier strictly below its upper
edge and the structural coarse risk makes the first-crossing argument
valid even when the path previously lay outside the small-risk region.
Thus CRR10 has the stated scope on every positive prefix.

## Decoder covariance and field increment

Births retain X and I, so a frozen spatial e_i is evaluated at the
same X at sender and receiver. The exact parent birth coefficient
is A_i, and its mean under mu_i/P_i is 2T/P. Subtracting uniform
deaths therefore gives precisely the covariance in CRR13. This
retains both the useful zero-error support property and the possibly
positive selection covariance. A time-dependent sharp decoder is
not differentiated by this frozen calculation.

For a velocity-dependent field, add and subtract e_i(V)^2 inside
the receiving integral. This gives the selected full square
increment and the same selection covariance, exactly as CRR15.
The decomposition into 2e_i(V) Delta e_i+(Delta e_i)^2 has no missing
factor. Its selected coefficient need not be even. The separate
bounded scalar normalization work is -sum_i c_i E_i and is not
implicitly absorbed into the main death term.

The note correctly retains the lack of a uniform conditional bound
on A_i for a general measurable phase-dependent row. A mean of
order 1/z alone neither bounds the covariance nor its field analogue
by that smaller factor. It also correctly distinguishes the current
sharp decoder from a fixed-future Bellman bit value. The newly
constructed population depends on the horizon, so the original
common-population fine layer cake cannot simply be reused.

Dependencies reconstructed: RWB `f1dcea6c868fc8876b22889db10fe117d922fe9a`,
BUD `a0e42f909d24d5f7b7c0df864ca3932d45220224`, and CBR
`814078e9ba9d8ed1943d40ed4591b8f03121b960`. The reviewer authored RWB
and CBR; the independent audit here concerns repo_setup's additional
conservative dynamics and exact decoder/square-error identities.
