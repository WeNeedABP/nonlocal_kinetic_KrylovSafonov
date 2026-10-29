# Audit of the exponential-bracket diagonal response improvement

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND in EBD's exact original-law scope.**

Frozen source:
`coupling_exponential_bracket_diagonal_response.md`,
`de2d30dfb8d0cb24d6e3c2110d5c013fa37af877`.

The complete SAP/DJC sources and their ISS/SFC/NCA inputs were read
and reconstructed by this reviewer. Their independent audit is
`coupling_audit_signed_diagonal_response.md`,
`18f85d4d7eee205470f9f16be9573a9fff3bf408`.
This note checks EBD's added exponential argument and its composition.

## 1. Arbitrary-prior readout input and all bracket moments

DJC's posterior gradient identity and bounded copy score give
integral p|grad m|^2<=C rho^(-2)R, with rho=h^(1/sigma).
For a large vertical shift, changing the COPY variable and using
its polynomial translation bound gives shifted risk at most
C(1+|w|/rho)^M R. Capping by one and integrating marks yields
expected readout energy C h^(-1)R^(sigma/M). The pointwise
readout energy remains at most C/h. These statements allow
arbitrary singular priors and make no phase-density assumption.

The global sharp modulus bounds the live posterior risk by
C h^(2alpha/sigma). Thus EBD2.1 has the claimed exponent.
For every p>=1, the elementary bound
E B_t^p<=(C/h)^(p-1) E B_t gives
||B_t||p<=C h^(-1+epsilon_alpha/p).
The multiplicative constant can be taken independent of p.
Minkowski therefore gives ||A_T||p<=C_T p/alpha.
The factor T^(epsilon_alpha/p) is uniformly bounded.

For integer n, the exponential series is bounded termwise by
(c C_T n)^n/n!. The inequality n!>=(n/e)^n makes this a
geometric series after one structural choice of c.
Monotone convergence pays the series and establishes the
uniform exponential moment of alpha A_T.

## 2. The random bracket is not treated as independent

The fresh-copy mark at EACH physical jump preserves the
original law. The signed compensated readout transform has
jumps at most one and predictable bracket A_T. For |u|<=1,
Taylor expansion gives
exp(theta u)-1-theta u<=(exp(|theta|)-1-|theta|)u^2.

Hence the exponential with the exact jump compensator is
a positive local martingale; using the larger quadratic
compensator gives the positive supermartingale in EBD3.1.
Localization and Fatou justify the terminal expectation.
Cauchy--Schwarz splits exp(theta N_T) into this exponential
at 2theta and exp(psi(2theta) A_T). For theta=c sqrt(alpha),
psi(2theta)<=c0 alpha once c is sufficiently small,
uniformly in the allowed alpha range. The bracket exponential
moment consequently gives
E exp(c sqrt(alpha)|N_T|)<=2 sqrt(2).
No conditional independence between N, its bracket or the
original coefficient is assumed.

## 3. Exact rare-error pairing and the remaining current

The bounded clipped terminal deficit chi has expectation
d=O(alpha), and chi/d has entropy at most log(1/d).
Applying the elementary entropy inequality to the preceding
exponential moment pays
E chi|N_T|<=C sqrt(alpha)log(e/alpha).
The squared overshoot gives an additional
||M_T-F_T||2 ||N_T||2<=C alpha sqrt(E A_T)<=C sqrt(alpha).

The square-integrable martingale product identity is already
absolutely integrable by the L2 brackets. Its nonnegative
value is the full marked absolute crossvariation involving
Delta U. Since |Delta F|<=|Delta U|, the stated bound follows
for the live clipped field, over ALL marks and the entire
terminal diagonal. No deterministic terminal cutoff or
unpaid high-order first-difference tail remains.

DJC's separate positive-h weak/BV diagonal identity, source
variation bound and terminal corner identification then
replace its error by the improved rate. The surviving
coefficient-revelation current has positive order-one
integral from the two anchors. EBD correctly does not
identify that covariance with the paid field-increment
crossvariation, change the actual compensator, or infer
the unrestricted Holder estimate.
