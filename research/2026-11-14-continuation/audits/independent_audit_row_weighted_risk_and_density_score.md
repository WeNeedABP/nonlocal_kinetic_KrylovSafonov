# Independent audit of row-weighted risk and its density score

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Verdict: **PASS, within the explicitly stated one-channel scope.**

Exact sources read in full and independently reconstructed:

- RQB, `notes/row_weighted_bit_risk_identity_and_mixed_amplitude_gap.md`,
  blob `cca0809e068ad19cc8c37c98636bd783d3a1f98a`.
- DSF v2, `notes/density_cross_uses_the_same_risk_weighted_kernel_score.md`,
  blob `00d40e38cb1534fef2fff3cb541ab753c6ab2b76`.

No mathematical correction is requested. This review does not identify
their auxiliary output channel with the complete IRA physical channel.

## 1. Quotient and complete-current signs

For the same symmetric translation generator L acting on all four
moment densities, differentiating n=pu gives

    u_a=Lu+Gamma_L(p,u)/p.

The physical source-coefficient channel has p_t=Lv and n_t=Lw.
Differentiating R=int(n-n^2/p) and applying symmetry gives

    R_t=-2 int(w-uv)Lu+int v Gamma_Lu.

Consequently RQB6 has the correct reverse-current sign and retains
the entire negative square. With m=w-uv, differentiating
J=int[(1-2u)w+u^2v] gives

    J_a=-4 int m Lu+int v Gamma_Lu
                         -2 int(m/p)Gamma_L(p,u),

which is exactly RQB7 after substituting the complete current.
The coefficient bounds imply lambda R<=J<=Lambda R with the SAME
unweighted posterior u. A q-weighted posterior has not been inserted.

For a finite channel the necessary cross integrability follows from
|m|/p<=C, |Delta u|<=1, and the L1 difference estimate for p.
The infinite-channel statement properly requires its displayed
complete nonnegative forms and compensated limiting integrability.

## 2. Same-input positive operator and prefix estimates

The operator A=T_0^*T_0-T_1^*T_1 is positive because T_1=S T_0
with S contractive, and it is bounded above by the identity. Thus
the mixed-gap Cauchy inequality is exact. The second vector is the
SAME latent q at both observation endpoints, as required.

For an integrated bit-gap budget C, Cauchy--Schwarz against 1 and
against z^(-1) respectively yields the displayed O(sqrt(M-z_0))
and sqrt(C/z_0) bounds. These are gap estimates, not identities for
the full marked current. The one-channel flat-density corollary
also has the correct endpoint sign and includes the remaining
negative square.

## 3. The density cross and its numerical constants

Let rho=u(1-u), delta=Lambda-lambda, and
A_0=int rho^2 Gamma_L sqrt(p). Conditional bit expansion gives
|m/p|<=delta rho. Factoring Delta p into Delta sqrt(p) times
the sum of the two square roots, the second Cauchy factor satisfies

    int int (sqrt(p')+sqrt(p))^2 (Delta u)^2
       <=2 int int(p'+p)(Delta u)^2
       =4 int p Gamma_Lu<=4D_u/lambda.

The equality uses the even translation channel; no endpoint
coefficient has been swapped. Hence

    |H|<=2delta/sqrt(lambda) sqrt(D_u A_0)
         <=eta D_u+delta^2 A_0/(eta lambda),

as stated in DSF4.

The reverse triangle inequality for the vectors sqrt(K_z(y)) in
L2(mu) proves the Hellinger contraction at EACH mark. Multiplying
by rho^2 and using, separately for I=0 and I=1,

    rho^2<=|I-u|^2

gives DSF6 with the original correlated likelihood-score loss.
The factor rho^2 is essential. Neither an uncolored mass score
nor a product of posterior expectations replaces that loss.

## 4. Strict scalar contraction and its retained endpoint gate

Writing q_i=E[q|I=i,O], direct multiplication yields

    b s=rho[q_0 q_1+rho(q_1-q_0)^2],
    c^2=rho^2(q_1-q_0)^2.

The ratio increases with rho<=1/4 and is therefore at most
(q_1-q_0)^2/(q_1+q_0)^2, which is bounded by
[(Lambda-lambda)/(Lambda+lambda)]^2. Thus DSF8 is exact,
including the continuous zero-variance endpoints.

This contraction concerns one conditional output. The full jump
cross involves both output endpoints. DSF correctly declines to
insert the scalar bound where it would change the coefficient
attached to a receiving density or to a kernel score. Its full
score also shifts every factor of the actual likelihood. No
terminal ground is held fixed if that output translation moves it.

## 5. Scope and remaining obligations

The sources preserve two independent obstructions: aligning the
complete density-score and physical negative forms with the actual
IRA observation, and summing the mark-specific auxiliary derivatives
into a legitimate common potential. A single q multiplying one
common channel does not solve the arbitrary radial-label problem.
The structural coefficient in DSF7 is not automatically absorbable
at arbitrary ellipticity contrast.

The exact one-channel identities, their positive flat-density
consequence, and the same-input mixed-gap estimates are valid
auxiliary results. They do not prove a native marked-current closure
or resolve the authoritative Holder target.

This auditor did not participate in deriving RQB or DSF. The review
used their complete saved files and rebuilt the algebra above.
