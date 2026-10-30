# Stop quadratic action before applying the scalar Gram estimate

Date: 2026-10-30. Author: `/root/fixed_cutoff`; independently reconstructed
by root. Status: complete corollary of GQA, frozen source
`cutoff_scalar_gram_quadratic_action.md`,
`ae9105d05414ada52e2324c29c989b9ae4b5a1a8`.

Let P be a given actual even stable kinetic law as in GQA, but assume
only that its accumulated quadratic action

    A_t=integral_0^t integral |k_s(w)-a0|^2/a0 nu(dw)ds

is finite almost surely on [0,T]. Put

    D_n(t)=E_P exp(i n e.X_t)-E_0 exp(i n e.X_t),
    M_n=C_sigma[a0 c_(d,sigma)tau]^(-1/sigma)|n|^(-1).

For every m>0,

    integral_tau^T |D_n(t)|^2dt
       <=2 M_n[exp(m)-1]
                    +8 integral_tau^T P(A_t>=m)^2dt.      (SQA1)

Indeed A is continuous and increasing, so the first passage time of m
has no action overshoot. Follow the GIVEN actual path up to that time,
then append fresh scalar stable noise. This splice is an actual law
with quadratic action at most m and the same initial law. It agrees
pathwise with P until the splice; no uniqueness theorem for the original
row is needed. At time t its bounded characteristic function differs
from P's by at most 2P(A_t>=m). Apply GQA to the splice and use
|a+b|^2<=2|a|^2+2|b|^2. This proves (SQA1).

If E_P A_T<=B, Markov's inequality gives

    integral_tau^T |D_n|^2
                   <=2M_n[exp(m)-1]+8(T-tau) B^2/m^2.     (SQA2)

For |n|>=exp(2), taking m=(log|n|)/2 yields a bound by
C_tau |n|^(-1/2)+32(T-tau)B^2/(log|n|)^2. If instead

    P(A_T>=m)<=C_0 exp(-c_0 m),

the choice m=log|n|/(1+2c_0) gives a temporal Fourier energy bound
C |n|^[-2c_0/(1+2c_0)]. Constants retain their dependence on the stated
tail parameters and on tau,T.

Conversely, under the deterministic action bound A of GQA, a response
|D_n|>=b on a measurable time set of measure q requires

    A>=log(1+b^2 q/M_n).                                 (SQA3)

This follows immediately from q b^2<=M_n[exp(A)-1]. It is an exact
logarithmic action cost for a sustained high-frequency response.

All actions here are the full, unweighted path actions relative to the
scalar row. Field-weighted curvature or entropy, a logarithmic mark
row-square norm, and an infinite small-mark action do not satisfy these
hypotheses merely because their own budgets are finite. In particular
SQA does not close the unrestricted sharp-law communication gate.
