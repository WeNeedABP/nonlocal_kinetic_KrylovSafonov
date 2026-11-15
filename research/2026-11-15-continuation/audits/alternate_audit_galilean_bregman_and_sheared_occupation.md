# Independent audit of the Galilean Bregman refinement

Date: 2026-11-15 UTC. Reviewer: `/root/independent_route`.
Candidate GBC v1:
`../notes/spatial_galilean_bregman_current_and_the_explicit_sheared_occupation.md`,
Git blob `b863b1154fb866de1d89160579d2e3de07b37fd8`.

**Verdict: CHECKED / NO_GAP_FOUND in the exact positive-dissipation
ledger and the changed-occupation identities.** GBC13 remains an
unproved absorption premise. The result does not establish the target.

I read the full candidate, GSL v1 at
`03a0b2b480ae49193e12665f8cb1baeb61fc7044`, and its root audit
`d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c`. I reopened NGB v2's
classical approximant equation, full bracket identities, monotone
locally uniform limit, and conditional future-work representation.
The native NLA/PSM/NCG source construction had previously been read
and checked in this run; here its exact GSL later-reset interface is
retained as an inherited input. I did not coauthor the GBC identities.

## Conditional bracket and source chronology

Before the reward, F_n has drift -J_n, with J_n>=0 and
0<=U<=F_n<=F<=1. The square identity gives

    E int Gamma_Q F_n
      =E F_n(T)^2-F_n(s)^2+2E int F_n J_n
      <=2F_n(s),

using E int J_n=F_n(s)-E F_n(T). Applying the square identity instead
to 1-F_n changes the drift sign, giving

    E int Gamma_Q F_n
      <=E[1-F_n(T)]<=E[1-U(T)]=1-U(s).

These statements hold from each actual starting state/time. Local
uniform convergence at both the sender and every finite receiving
point, followed by full-mark Fatou on the unchanged law, yields GBC1.
The natural canonical drift cancels from the bracket but remains in
the linear evolution. Integrating after each genuine postjump source
state pays the source sum by d_src; no instantaneous receiving bracket
bound has been inserted.

## Conjugation, convexity and the changed ground

The Galilean map commutes with transport with the stated sign.
For rho=g_e/g, direct multiplication by g proves

    D_q^g(rho f)=rho D_q^(g_e)f+rho R_e^q f.

The shifted harmonic field has D_(q_e)^(g_e)H_e=0. The jump chain
rule therefore gives exactly GBC4, with Bregman density against the
ACTUAL unsheared positive q. The drift's first-order chain rule
contributes no Bregman remainder. The frozen-row bound for R_e^q
differentiates only the ground; it is valid even though q itself has
no uniform base modulus. The positive exponential clock has the
correct sign and retains a nonnegative reaction term.

For the signed even b_e, the natural generator product identity gives

    rho L_b^(g_e)f=rho L_b^g f+Gamma_b^g(rho,f).

This checks both the sign and absence of an additional factor two in
GBC5. It also checks the canonical drift: the identity is for the full
ground-conjugated generators, not just their transformed jump rows.

The logarithmic derivative of rho_e is uniformly bounded by the sum
of two bounded logarithmic derivatives of g. Integrating its line
segment over p_a and using P_ag/g at every intermediate base proves
GBC6 for |w|<=1. For larger marks the two positive endpoint averages
give its constant bound. Hence averaging the absolute cross term first
and applying Cauchy--Schwarz in the original full Q mark measure yields
GBC7. Its second factor is uniformly finite: small marks use bounded
relative ground ratios and |w|^2, while large marks use the complete
Student receiving estimate. No first moment of the shear or physical
velocity is required.

Conditional GBC2 and the finite counted-source/time mass then give
the square-root cost in GBC8. This uses exactly the complete later
source measure from GSL. It is not a replacement by ordinary uncounted
occupation. For the limiting Bellman F, the two integrable terms on
the right of GBC5 define the changed-ground action almost everywhere
on this same source-descendant measure.

## Endpoint ledger and its remaining premise

Convexity and the normalized endpoint values imply 0<=Phi(h)<=h.
This preserves GSL's time-averaged terminal upper bound. The source
change of variables retains the same receiver/ground kernel, while
Phi(h_0)+Phi(h_1)>=2Phi(1/2) at the SAME time and phase gives the
positive common source floor. In particular the two initial birth
time distributions have not been equated; the common time strip is
supplied by genuine later resets.

Dynkin gives E-B=A+D+V+P with V,P nonnegative. Moving V to the
source side and dropping P yields exactly GBC12. For Phi(y)=y^2,
the Bregman expression is (H'-H)^2 with coefficient one. The estimate
does not itself bound -D by a smaller fraction of that square; the
candidate correctly leaves GBC13 open.

## Exact inverse-shear algebra

At z'=S_e z, one has b_-e(z')=-b_e(z) and
delta_-e(z')=-delta_e(z)/rho_e(v). A direct check of the third identity
in GBC14 is

    rho_e L_b^(g_e)(delta_e/rho_e)
        =L_b^g delta_e-delta_e
                         [L_b g_e/g_e-L_b g/g].

It gives the stated positive J_e term and negative reaction correction.
Changing variables z=S_-e z' therefore produces precisely
rho_e(v)^(-1)(S_-e)_#Omega, with the weight evaluated at the pulled-back
velocity. It does not produce an unweighted translate of Omega.
The even p_a average proves GBC16 with addition of the principal
current, rather than cancellation.

The averaged mass of this changed measure is P_ag/g at the original
velocity. Moreover |delta_e|/rho_e after the inverse change of variables
is bounded by one plus the inverse ground ratio, so the bounded
reaction is absolutely integrable. GBC14 then also transfers the
already finite original-current integral to the changed occupation;
no difference of undefined infinite currents is used.

Finally direct expansion of Delta_e=rho_e h_i(S_e z)-f_i(z), with
epsilon_i=f_i-h_i, yields GBC17 with BOTH negative gap terms. Small
ordinary-law gap values do not pay their generators at sheared
receiving states. This is a material remaining trace/absorption issue,
and it is accurately preserved by the candidate.

The audit accepts the complete same-law positive-square refinement
and its explicit sheared measure. It supplies no additional sign or
uniform smallness for the surviving row-difference current.
