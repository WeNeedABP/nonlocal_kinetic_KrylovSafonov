# Independent audit of IBC35

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Source: `../notes/communication_independent_base_three_slot_gaussian_clock.md`,
exact Git blob **31418d02df319ece6ac9cfbb29cd2e6f5697a258**.
Verdict: **NO_GAP_FOUND in the stated independent-prior current and
bounded-calendar-hazard scope**. This is a mathematical reconstruction,
not formal verification, and supplies no missing fine-face estimate.

## 1. Scope and provenance

I read the complete candidate and reconstructed its three-slot extension
without using a binary sum identity. I previously read the complete GFC28
and DFG28 sources cited by the candidate; here I rechecked the actual
finite-shift algebra and the new Fisher replacement directly. The
application's conservative native construction is an explicit input
through GCP/COL, not re-proved by this audit.

The retained priors are mu_*, mu_0, mu_1, with weights a=1-2p,p,p.
Each has its own original source/latent row. Only weak-law regularization
uses mu_0+mu_1<=mu_*; neither the finite-mark current nor the Fisher
identity requires P_*=P_0+P_1.

## 2. Finite shifts, signs, and the coefficient price

Starting from I3 and moving the incoming source arrays gives I5 with
exp(z_j)=R(y+h)P_j(y)/(R(y)P_j(y+h)). Reversing the shift gives
z_j^-(y+h)=-z_j(y), including the factor m=R(y+h)/R(y).
Consequently the exact D_j and C_j identities in I7 hold.

The product density has log-Hessian at least -Gamma^{-1}, since the
nonnegative weights sum to one. The relative-shift entropy K_h is
nonnegative and equals -int R Delta_h^2 log R, giving K_h<=bE.
The scalar Young comparison in I7 is exactly sufficient for the stated
constants; no ratio upper bound is inserted.

In the coefficient expansion, the linear log term is

    (1/2) int R sum_j alpha_j(Abar-A_j) Delta_h^2 log P_j.

Its coefficients sum to zero. Adding b to every second difference
therefore changes nothing; the added differences are nonnegative.
The independent-base bounds |Abar-A_*|<=2p Delta and
|Abar-A_i|<=Delta give precisely I9. Since
2aD_*+D_0+D_1<=D_h/p, the choice
eta=min(1,lambda/(2Delta)) spends at most lambda D_h/4.
The remaining K_h term is at most the displayed p C_sm bE.
For Delta=0 the exact current is lambda D_h/2.

For outer marks, concavity and degree-one homogeneity of the geometric
product retain the incoming gain. The scalar loss for each colored slot
is x-A-A log(x/A), whose maximum over [lambda,Lambda]^2 is
Lambda log(Lambda/lambda)-Lambda+lambda. Thus I12 has the correct sign
and factor 2p. Dropping incoming mass would not establish this estimate.

## 3. The independent-base Fisher replacement

Let delta_j=s_j-s_R. The weighted-mean identity gives
a delta_*=-p(delta_0+delta_1), and hence pointwise

    a delta_*^2+p delta_0^2+p delta_1^2
       <=(p/a)(delta_0^2+delta_1^2)
       <=4p(s_0^2+s_1^2)+8p s_R^2.

This proves I16 without a two-color posterior relation. Integration by
parts for R and its Gaussian log-semiconvexity give
int R s_R^2=-int R D_h^2 log R<=bE. The regularization in Section 6
makes the required Gaussian score integrals finite; cutoff integration
by parts and the stated limit retain the inequality.

The identity Q_i=(D_i+C_i)/2 also checks: after shifting variables,
int R exp(z_i) becomes int R P_i(y-h)/P_i(y), and conversely.
Therefore Q_i<=D_i+2K_h and p(Q_0+Q_1)<=D_h+4pbE.
Gaussian log-semiconvexity gives

    Q_i>=exp(-b/2) int R s_i^2/2-(1-exp(-b/2))E.

Substitution yields exactly I14, including the additional 4pbE from
the upper Q comparison. For b<=1 the three error terms are bounded
by 6pbE, so I15 is valid.

## 4. Full stable marks and the true kinetic covariance

Integrating the directional variance over |w|<=1/kappa gives the sphere
factor divided by d(2-sigma), while the leverage integral is bounded
by |S^{d-1}|kappa^sigma/(2-sigma). Combining lambda D_h/4 with I15
gives c_*=lambda exp(-1/2)|S^{d-1}|/[32d(2-sigma)] and the additional
3lambda/2 in C_*. The complete outer integral contributes
2|S^{d-1}|c_rate/sigma. Thus I20 retains both ends of the stable tail.

I independently inverted the two-by-two covariance moment matrix in
the basis (L_t,dL_t/dt). If h=T-t, its entries before multiplication
by 2theta are h^(a0+1)/(a0+1),
h^(a0+2)/[(a0+1)(a0+2)], and
2h^(a0+3)/[(a0+1)(a0+2)(a0+3)]. This gives
L_t^T Gamma^{-1}L_t=(a0+2)theta^{-1}h^(-2/sigma).

The Gaussian covariance derivative contributes -theta h^a0 V_L.
Indeed the integrated weighted Hessian identity is the variance plus
int D_L^2 R, with the latter zero. The theta choice in Section 5
leaves the stated positive Fisher reserve and the loss p Gamma_*/h.
All factors and the sign of the final clock I28--29 agree.

## 5. Weak testing, padding, and removal scope

Adding epsilon mu_* to each colored prior changes its source array to
N_i+epsilon N_* and leaves its sink unchanged. Hence its row stays in
[lambda,Lambda], its sink is bounded by r times the padded colored
measure, and epsilon P_*<=P_i^epsilon<=(1+epsilon)P_*.
The three first variations, including the extra epsilon contributions
when expressed in the original slots, are bounded for fixed epsilon.
Their Gaussian backprojections are valid bounded full-tail tests with
bounded second derivatives on time intervals away from T. This is a
legal regularization of the actual arrays, not a replacement posterior.

Only the colors have sinks. After observation each contributes at worst
-prE_epsilon, so the exact total debit is -2prE_epsilon. It would be
incorrect to charge a base sink or silently extend this conclusion to
an arbitrary singular killing measure. The candidate does neither.
The positive regularization decreases to the desired entropy, is
dominated by a fixed multiple of P_*, and its Fisher term passes by
Fatou where retained.

The conservative collapsed-law application is conditional on its
stated GCP/COL construction. Different projected conditional rows for
the base and colors are explicitly permitted by the current theorem.
No same-row assertion or terminal residence-time implication appears.

## 6. Exact conclusion

IBC35 proves the independent conserved-base three-slot Gaussian current
and its bounded-calendar-hazard clock. Its terminal power loss remains
explicit. A small nonzero unobserved overlap at fixed native alpha does
not by itself survive division by (T-t)^(p Gamma_*); this audit supplies
no rate or vanishing fine face beyond the candidate's scope.
