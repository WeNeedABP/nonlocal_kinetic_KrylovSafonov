# A high-gauge refinement of the native hinge activation threshold

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **HAR37**.
Status: proved auxiliary comparison and conditional activation
refinement; independent audit requested. Earlier zero exclusion is open.

## 1. Exact inputs and the question being refined

Read HSC37, `challenge_native_hinge_risk_clock_source_coercivity.md`,
exact `b7ad61c47019505de5c6af6aaadebc68486d02f9`, with independent
audits `65062fd0c043d75ab3e0bfbf3eda560b788a243c` and
`60d071cb80865020b8ce2f99a3c7f96e573a3588`; LGR37, exact
`68b66e5173ba296d528dba77fa4dbf2a2f27c958`, with root audit
`1fd41ee64c6c58e794e37e3ded763f8bd81f12b4`; and CFC35's full
positive exponential covariance-norm moments, exact source
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a` and audit
`bab3fdbc01cd2fff6aec1afaa0cbe7361d289b5b`.

The repair worker suggested using the actual high gauge's positive
sign to price the old pair's height mass through the observer-
independent gray charge. The exact comparison below loses a power
of log(1/F), but improves the crude quadratic risk comparison and
can replace HSC's 4L activation charge. Every comparison uses the
SAME actual law, height fields, observer, and hinge decisions.

Write beta=sigma/2 in (0,1), tau=T-t, and retain HSC's notation

    W_N=g_N^beta=tau kappa_N^sigma,
    F_N=the optimized hinge value, Fbar=E_N F_N,
    F_W=E_N[W_N F_N],
    a_i=(1-h_i/(2L))_+, Gbar=int(1-sum_i a_i^2)dmu,
    J_a=sum_i int a_i J_i dmu.                       (R1)

Here h_i=f_i+u>=0, H>2L, at most one a_i is positive, and
0<=F_N<=1. The latter follows by choosing theta=0. Let Xi_N be
HSC's risk-weighted balanced pair, whose mass is F_N and whose
one-slot marginals obey

    (Xi_N)_i<=4 a_i(z) K_N(y-z) mu(dz)dy.             (R2)

Set M_W=E_N int (h_0(z_0)+h_1(z_1)) W_N dXi_N.

## 2. A logarithmic lower comparison for the risk clock

In CFC's normalized current-coordinate covariance, the velocity
Schur complement is g_N^(-1). If Q_N is the norm of that normalized
covariance, then

    W_N^(-1/beta)=g_N^(-1)<=Q_N,
    E exp(c Q_N)<=C_0<infinity                      (R3)

for fixed structural observer constants c>0,C_0>=e. For Fbar>0,
use the probability measure dP_F=F_N dP/Fbar. Jensen gives

    c E_F Q_N<=log E_F exp(c Q_N)
                     <=log(C_0/Fbar).

The function x->x^(-beta) is convex and decreasing. Therefore

    F_W/Fbar=E_F W_N
       >=E_F Q_N^(-beta)>=(E_F Q_N)^(-beta)
       >=[c/log(C_0/Fbar)]^beta.                    (R4)

This does not require independence of F_N and the observer, nor
any monotonicity of a shape variable. It applies to any measurable
F_N between zero and one. The zero-risk case is understood by
continuity. It is stronger, for small Fbar, than HSC's
F_W>=c Fbar^2, but does not assert F_W>=c Fbar.

Put ell_F=1+log(C_0/Fbar). Equation R4 also gives

    log(1+log(C/F_W))<=C+C log ell_F.                (R5)

Indeed log(C/F_W) is at most a constant plus log(1/Fbar)
plus beta log ell_F. No additional power of ell_F is introduced.

## 3. The honest height marginal and the positive high gauge

At a source with active a in [0,1], h=2L(1-a), and

    h a=2L a(1-a)<=L(1-a^2),

because their difference is L(1-a)^2. If neither cap is active,
the left side is zero. Thus the exact sourcewise inequality is

    sum_i h_i a_i<=L(1-sum_i a_i^2).

Integrate the marginal bound R2. Since W_N is observer-only and
int K_N(y-z)dy=1, the remaining source integral factors honestly:

    M_W<=4 L E[W_N] Gbar.                           (R6)

This step does not replace an old-pair marginal by a physical-pair
law, and it introduces no weighted-source moment of the other
particle's noise. Also, pointwise on Xi_N the hinge balance gives
h_0+h_1<2L, so M_W<=2L F_W as in HSC.

On the positive region of a high gauge

    F_hi=Fbar-R_hi Gbar>0,

one has Gbar<Fbar/R_hi. Combine R4 and R6 to obtain

    M_W/F_W<=C (L/R_hi) ell_F^beta.                 (R7)

The estimate remains valid with a non-strict inequality at a first
zero by continuity. It cannot be strengthened to C L/R_hi by
silently treating W_N as independent of the risk or pair heights.

## 4. Refined source coercivity and activation

Before using its crude height bound, the proved native compression
in HSC/NSW reads

    Lambda_tau F_W
       <=2 M_W+C tau J_a
                      +C F_W log(1+log(C/F_W)),
    Lambda_tau=min(H,[a_* log(1/tau)-C_*]_+).        (R8)

Thus, on F_hi>=0,

    [Lambda_tau-C (L/R_hi) ell_F^beta-C log ell_F-C]F_W
                                                <=C tau J_a. (R9)

The high gauge's complete LGR source satisfies

    S_hi>=(R_hi delta/L) J_a,
    d F_hi>=[S_hi-C_1 F_W/tau]dt.                  (R10)

No part of the copy is omitted in this last LGR inequality. If the
bracket in R9 is at least C_2 L/(R_hi delta), its native source
pays the entire displayed compact-score debit in R10.

HSC's two-gauge comparison supplies, BEFORE the first high zero,

    Fbar>=c_1 tau^p                                (R11)

from a positive coarse low gauge. Write X=log(1/tau), and remain
in the unclipped range a_* X-C_*<=H. Then ell_F<=C(1+X), so a
sufficient activation condition is

    X>=C[1+(L/R_hi)^(1/(1-beta))].                  (R12)

The constants depend on the fixed observer, source allowance delta,
coarse lower value, and polynomial exponent p, and not on H or the
classical stage. Condition R12 is only sufficient; the exact gate
is R9 with the actual Fbar and Gbar. One may take the better of
this criterion and HSC's original direct height bound 2M_W<=4L F_W.

In particular, for a family with L/R_hi fixed, this activation
threshold need not grow linearly with the cutoff L. This is a
quantitative improvement of the existing conditional mechanism,
not a newly proved entry into its active region.

## 5. The remaining early-activation gap is explicit

The future-buffer/source budget only gives Gbar<=C M/L. Together
with R11, a possible first zero implies, at best,

    c_1 tau^p<=C M R_hi/L.

For large K=L/R_hi this forces X to be of order log K, whereas the
sufficient activation scale in R12 is of order K^(1/(1-beta)).
These are not comparable in the needed direction. Consequently
R4--R12 do not exclude a first zero before activation.

The monotonicity of Gbar under the feasible actual law does not
by itself repair that gap: its initial future-buffer charge may
already be C M/L. Nor can the same law's gray mass be deleted
because it is not part of an observed ambiguous pair. The next
step still requires a native-history estimate, a paid raw-optimizer
gain, or an exact localized current that rules out the early loss.
No target theorem or native-history counterexample follows here.
