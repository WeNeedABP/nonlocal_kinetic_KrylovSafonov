# Root audit: moment-valued recent source comparison

Date: 2026-11-13 UTC. Auditor: /root.
Source: notes/recent_product_moments_and_copied_pressure.md, RMP v1,
Git blob b5a7e59c1b45c1d6a4823c1963eb80493646a8b4.
Verdict: NO_GAP_FOUND in the stated spatial-copy comparison and
same-recent-population pressure bounds. No source closure is certified.

## 1. Actual population and moments

I read RMP completely against the current NML/NDP/NLA/HSF statements.
The seeded source mixture uses actual full continuations from B_(c-u),
with the seed mu_c=B_0 Q_(0,c). Its nonnegative weights sum to one.
NML's uniform product-start path moments therefore give uniform recent
p moments directly, without the crude 1/h source-count bound.
The original birth and color remain part of the measure.

For psi=1,v_j,v_jv_k, the exact generator of
psi(v)(H*k_rho)(x) is psi(v)v.grad(H*k_rho)+(L_Q psi)(H*k_rho).
The full bracket is retained in L_Q(v tensor v). The moment-generator
bounds give C rho^-1(1+|v|^3), integrable with the stipulated p>3.
Polynomial localization and uniform path moments justify Dynkin and
its limit. No derivative of the microscopic row appears.

## 2. Moment-valued TV comparison

Duality against all bounded spatial/birth tests proves the moment-valued
TV leg estimate Cu/rho, not merely convergence against a fixed test.
At the birth receiver the first moment is zero and the second is C_eta.
The parent's true transport displacement supplies the additional
Cu/rho comparison between m_(c-u) and m_c, retaining both color and
birth. For the seed the same argument costs Cc/rho. Integrating the
exponential age weights, including c exp(-c/h), proves RMP4.

## 3. Conditional pressure

The conditional Jensen p moment and the L1 bound for J imply
int N|b_h|^2 <=
(int N|b_h|)^((p-2)/(p-1))
(int N|b_h|^p)^(1/(p-1)).
Thus the exponent in RMP8 is correct. Subtracting b_h tensor b_h
from P/N and using P-C_eta N gives RMP9. Markov's inequality on the
operator-norm deviation yields RMP10 and its explicit small exceptional
mass. Nothing controls inverse covariance on that exceptional set.
The note correctly makes no ordinary-parent or uncopied rank claim.

## 4. Transport and exact source

The relative spatial-copy score bounds grad u by C/rho. The colored
first-moment TV bounds then give |T_h|<=C h/rho^2. Physical velocity
jumps leave this spatial-only output unchanged, so there is no hidden
jump contribution to that particular output current.

The reverse source remains (N-R)/h. Applying the binary perspective
derivative yields [B(N)-B(R)-int R|u-v|^2]/h. Its absolute bound from
TV is only C/rho: the 1/h removes the short-age gain. A changing copy
radius has its own derivative. The note preserves these unpaid terms,
and correctly does not substitute its recent mean/pressure for the
ordinary parent's conditional moments.

The result is a valid auxiliary moment comparison. A signed source
estimate or communication theorem is still required.
