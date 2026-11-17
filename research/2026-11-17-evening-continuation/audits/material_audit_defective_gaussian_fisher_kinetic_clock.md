# Independent audit of the Gaussian Fisher bridge and kinetic clock

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Identifier: **ADFG28**.
Verdict: **NO_GAP_FOUND** for the complete auxiliary current theorem,
including the exact kinetic covariance derivative and its stated limits.

Reviewed source in full:

    notes/root_defective_gaussian_fisher_bridge_and_kinetic_clock.md
    DFG28 version 1
    blob 6c45f5ef67f64b5b5614a29d4c998a536cff4dde.

Dependencies read in full: GFC28 version 1,
2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd, and RBD28 version 1,
71dc4b885976bbe939525fba351400f25eae260d. I independently audited
RBD28 in material_audit_sharp_binary_power_rate_defect.md. The present
review reconstructs the new DFG argument rather than assuming a
finite-difference/Fisher comparison.

## 1. Exact shift identities and the finite Fisher defect

With the notation of DFG, direct substitution followed by y+h->y gives

    int R exp(z_i)=int R(y) P_i(y-h)/P_i(y)dy,

and the other orientation supplies the opposite ratio. Hence
2Q_i=D_i+C_i exactly AFTER integration. No pointwise reversal of
the posterior ratio has occurred.

The inherited scalar estimate with eta=1 gives
C_i<=D_i+4K_h. Therefore

    p(Q_0+Q_1)<=p(D_0+D_1)+4pK_h
                             <=D_h+4p b E.

Gaussian log-semiconvexity gives both inequalities
P_i(y+/-h)/P_i(y)>=exp(+/-h.g_i-b/2).
Averaging them, then using cosh(v)>=1+v^2/2, gives DFG7 with its
factor 1/2 and its defect 1-exp(-b/2).

I reconstructed the score variance explicitly. Write delta=h.(g_1-g_0)
and subtract the harmless common scalar h.g_0. Then the three scores
are u delta, 0, delta, with weights 1-2p,p,p. Their weighted variance is

    { (1-2p)u^2+p-[(1-2p)u+p]^2 }delta^2
      =[p(1-p)-2p(1-2p)u(1-u)]delta^2.

It is at most p delta^2, and then at most
2p[(h.g_0)^2+(h.g_1)^2]. Thus the factor 1/4 in DFG3 is correct.
The two minority-color defects add to
2p(1-exp(-b/2))E, while the shift-reversal estimate contributes
4p b E. The total is exactly the displayed defect, bounded by 5p b E
for b<=1.

The finite shifted integrals from GFC pay the squared scores through
the positive lower bound just obtained. This argument does not require
a latent second moment. In particular no small-displacement Taylor
expansion or enlargement of Gamma enters the proof.

## 2. Every original stable mark is accounted for

For |w|<=1/kappa, b_(Lw)<=1, so substitution into the GFC physical
current bound gives the Fisher coefficient lambda exp(-1/2)/16
and the small-mark defect C_small+5lambda/4.

The exact isotropic moment is

    int_(|w|<=1/kappa) w w^T |w|^(-d-sigma)dw
      =|S^(d-1)| kappa^(sigma-2) I/[d(2-sigma)].

This proves both formulas in DFG11 after tracing against the Fisher
matrix or L^T Gamma^(-1)L. The latter trace is at most d kappa^2.
For the complement, RBD's complete receiving current gives the rate
defect p c_rate E; its stable mass is
|S^(d-1)| kappa^sigma/sigma. Both explicit constants c_* and C_*
therefore check.

More precisely one first integrates on finite paired annuli, retaining
the corresponding truncated Fisher quadratic form. Letting the inner
radius decrease and the outer radius increase gives the full displayed
form. The negative part has a min(kappa^2|w|^2,1) integrable majorant;
the Fisher part is nonnegative. The extended integrated current can
be +infinity, which causes no subtraction of infinite gains and
losses. Fixed positive regularization makes the physical pairing
ordinary and absolutely convergent.

## 3. Exact kinetic matrix calculation

Put a=a0=(2-sigma)/sigma and r=T-s. For each spatial coordinate,
use the linear change taking (tau,1) to (tau-T,1). In these coordinates,
Gamma/(2 theta) is the two-by-two block

    M=[[r^(a+3)/(a+3), r^(a+2)/(a+2)],
       [r^(a+2)/(a+2), r^(a+1)/(a+1)]].

The vector L_s becomes (r,1). Factoring out r^(a+1) and
diag(r,1), the remaining matrix H has entries
1/(a+3),1/(a+2),1/(a+1). Direct inversion gives

    det H=1/[(a+1)(a+2)^2(a+3)],
    (1,1) H^(-1) (1,1)^T=2(a+2).

Therefore

    L_s^T Gamma^(-1)L_s
       =(a+2)theta^(-1)r^(-a-1) I
       =(a+2)theta^(-1)r^(-2/sigma) I.

This verifies the exact leverage and positive definiteness in DFG14--15.

Gamma is the ACTUAL covariance of the Gaussian. Hence covariance
derivative -2theta r^a L_s L_s^T contributes
-theta r^a times the differential heat operator. Integration by parts
for the geometric product gives its Fisher variance V_(L_s), so the
sign and factor in DFG16 are correct.

The power identity for kappa^(sigma-2) is immediate from the leverage.
The stated theta satisfies

    theta^(sigma/2)
       <=(c_*/2)(a+2)^((sigma-2)/2),

which is exactly DFG17. After subtracting the covariance derivative,
at least theta r^a V_(L_s) remains. Also
kappa^sigma=[(a+2)/theta]^(sigma/2)/r.
This proves DFG18, including independence of Gamma_* from p.

## 4. Forward-law testing and regularization

For an unchanged conservative kinetic law, the material coordinate
Z_s=(X_s-sV_s,V_s) has the original even marks L_s w and no inserted
transport drift. The even truncation convention preserves zero drift
under this linear map. The observed arrays retain the actual row,
with its dependence on time, state, mark, and history; only the
interval bounds are used.

The fixed symmetric mixtures satisfy

    R_epsilon=(1+2delta)^(2p-1) R_binary(Ptilde_0,Ptilde_1),

where delta(1+delta)=epsilon. Their observed row coefficients remain
in [lambda,Lambda], and their full current is the fixed linear-mixture
current of the original two colors. The covariance differentiation
uses the same mixtures, so its Fisher term is exactly aligned.

At fixed p,epsilon and on a time interval bounded away from T, bounded
first variations have admissible Gaussian backprojections. Their
even-mark increments have an integrable quadratic-at-zero and bounded
at-infinity majorant. Thus the weak-in-time statement is legal.
E_epsilon decreases to E. Passing to that limit in the integrated
inequality with Fisher discarded is justified on such time intervals;
the negative clock has no endpoint singularity there. The pointwise
positive Gaussian densities also give convergence of the mixture
score expression, permitting Fatou for a retained nonnegative Fisher
term.

## 5. Limits retained in the source

The p Gamma_*/(T-s) adverse clock is a real improvement for the
complete conservative current. Its logarithmic integral still diverges
at s=T. This audit makes no inference that a fine Gaussian face or an
arbitrary measurable decoder is thereby controlled.

The fixed regularization retains epsilon^p P on pure colors. The
unregularized first variations remain unbounded near pure colors.
Literal killing can remove the receiving gain needed by RBD; live
labels introduce additional current and source terms. None is paid
by DFG18. These limitations are stated accurately and prevent a claim
of unrestricted Holder regularity from this auxiliary theorem alone.
