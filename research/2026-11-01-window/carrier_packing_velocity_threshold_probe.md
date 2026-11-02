# A velocity-only probe at the logarithmic contrast threshold

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: exact generator algebra; actual hitting construction PARKED.
This is not an actual-law or Holder counterexample.

Fix 0<sigma<2 and use the unnormalized one-dimensional stable
density |w|^(-1-sigma). For v!=0 define the increment-even row

    K(v,w)=Lambda |w|^(-1-sigma), |w|<sqrt(2)|v|,
           lambda |w|^(-1-sigma), |w|>=sqrt(2)|v|,
    K(0,w)=lambda |w|^(-1-sigma).

It is globally stable comparable. The symmetric second difference
of log|v|, after w=|v|z, is log|1-z^2|. Its negative region is
exactly 0<z<sqrt(2). Consequently

    L_K log|v|=|v|^(-sigma)[lambda P_sigma-Lambda N_sigma],

with P_sigma,N_sigma as in PPT (up to the common harmless generator
normalization). The logarithmic singularity at z=1 is integrable.
For a small positive e<min(1,sigma), put
d_e(z)=(1+z)^e+|1-z|^e-2. Then

    L_K |v|^e=c_e |v|^(e-sigma),
    c_e=Lambda integral_0^sqrt(2) d_e(z)z^(-1-sigma)dz
          +lambda integral_sqrt(2)^infinity d_e(z)z^(-1-sigma)dz,
    c_e/e ->lambda P_sigma-Lambda N_sigma.

The last passage is paid by the same local/logarithmic/tail
domination as PPT. Hence if the logarithmic margin is NEGATIVE,
c_e<0 for all sufficiently small positive e. At 0<sigma<1 this
occurs when Lambda/lambda>R_sigma; at sigma=1 it occurs for every
strict contrast, while for sigma>1 even the constant-row logarithm
already has negative source.

The operator on ordinary C2 tests has a useful continuity property
at v=0. Relative to lambda L_sigma, its extra part is supported on
|w|<sqrt(2)|v| and has absolute value at most
C ||phi''||_infinity |v|^(2-sigma). Thus this state-dependent
generator is continuous on smooth test functions at the only
singular state, despite the discontinuity of its scale-dependent
mark selection.

If a full actual martingale law for this row and the stopped Ito
formula for |v|^e on punctured velocity annuli are supplied, the
same nonnegative-supermartingale argument as HPH would give
positive-probability finite-time velocity-origin hitting: its drift
is at most -c R^(e-sigma) before leaving delta<|v|<R, its expected
exit time is uniformly bounded, and its upper-exit probability is
controlled by |v_0|^e/R^e. A jump from a zero left limit at the
limiting stopping time must also be excluded by the actual
compensator. These law/limit obligations have NOT been audited here.

Next executable action: construct the law by smooth state
approximation or a finite-jump approximation using the displayed
C2-generator continuity, then verify the stopped annular limit.
Even a completed velocity-hitting result would not imply kinetic
phase hitting, an independent-pair counterexample, or failure of
the classical Holder target. Its prospective role is a sharp
calibration of the logarithmic scalar-test contrast threshold.
