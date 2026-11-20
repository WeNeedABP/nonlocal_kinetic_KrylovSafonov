# Audit of the initial coefficient trace and entropy entrance

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: `notes/mollification_initial_coefficient_trace_and_entrance_reserve.md`,
exact **a97d3c4f2f1ddf36b37a8a6e6662cb5790ef5a33** (ICT34), read fully.
Result: **NO_GAP_FOUND in its actual scalar trace, moving-test identity,
and modified finite entrance/source ledger.** The Q-profile and
critical base-cost transfer remain open.

## 1. Scalar trace and actual moving test

I independently noticed the joint convexity used in T4 before this
candidate was written. For G(U,A)=U^(-p)||A||^2 the Hessian Schur
complement is p(1-p)U^(-p-2)||A||^2, so 0<p<=1 is exactly the
stated convexity range. Its Ito curvature is

    U^(-p)sum_l ||partial_l J-p A zeta_l/U||^2
       +[p(1-p)/2]U^(-p-2)||A||^2|zeta|^2>=0.

The remaining matrix drift is -2g tr(A^2J)/(1-s), at least
-2Lambda_J g||A||^2/(1-s). This proves T3--4. Integrating to the
endpoint and using g<=1 with BIE's exact L1 endpoint limit proves
T5, with the completed curvature on its favorable side. No passive
posterior is inserted into this scalar calculation.

For the moving scalar phi, put a=ell_g/g and t=eta/phi. Completing
the gradient square leaves

    ||A||^2[(B_g/g)-|a|^2-a.t-|t|^2].

Since B_g/g=(p+1)|a|^2/(2p), minimization in a for p<1 gives
-(2-p)||A||^2|t|^2/[2(1-p)]. This checks T6--7, including the
constant C_p and the sign of beta/phi. The terminal-product proviso
is essential and correctly retained. No finite C_p is asserted at
the endpoint p=1.

## 2. Modified potential and its endpoints

The EBI34 source at **e2b2fc1165d7b2b8e2425f3ecb103ae3d395a9f1**
has my audit **cf928ac9db12d89e5bfec0fe7cb6fcf373a8a0dd**. Adding
kappa||A||^2 produces exactly the drift and martingale in T9.
The restriction kappa<=c_intr/(4Lambda_J) pays its adverse
coefficient drift with at most half of Kbar, proving T10.
The square estimate

    |xi^kappa|^2<=2Cbar Kbar
                         +8kappa^2 M_A^2||grad J||^2

then implies T11 with the displayed constants.

The incoming potential is kappa||A0||^2. At the terminal endpoint,
BIE's L1 limit gives ||A_s||^2 tending to zero. If an almost-sure
endpoint is wanted, the bounded process P^kappa+c_ent s is a
submartingale with positive K^kappa drift, hence has an almost-sure
limit; its L1 terminal identification is zero after subtracting
c_ent. This supplies the stated physical terminal value without
assuming differentiability of the terminal row.

The EBI scalar/current completion therefore applies, with its
changed structural martingale constant. The only bounded-potential
debit remains epsilon c_ent w_Q, bounded by T13. The modified
observed density has its own actual first variation and its own
signed matrix remainder, as the candidate explicitly requires.

## 3. Exact initial-tag reserve and scope

Each entrance parent integral weighted by exp(ell H0) is log-convex
in ell, and so is their geometric mean. Its derivative at zero is
exactly the unmodified entrance first variation tested against
g_i0 H0 K_entr. Thus the convex supporting-line bound proves T15
with coefficient epsilon kappa w_Q, with no missing factor of two.

This entrance is inserted after the original arithmetic-height
entrance and before the modified mark interpolation. It is positive
in that exact finite ledger; its eventual price remains the retained
potential debit. The source Bregman and full physical mean are not
altered, and no separately tagged Hellinger convexity is claimed.

RGT comparison of the modified features only adds the bounded
structural exponential factor. Fractional w_Q has the original
Beta(gamma-a,a)c0^(-a) base cost and bounded Gaussian action
multiplicity. The same epsilon multiplies both its debt and its
coercive reserves.

Most importantly, T15 uses F(U_i0) and the entrance observer INCLUDING
the current mirror. Those quantities and their first variation
depend on Q. They are not the physical base test independent of an
inserted mark. NWR's rowwise scalar weighted inequality therefore
cannot simply be applied to this reserve. The candidate states
exactly this missing profile comparison, so its status is accurate.
