# Exact contact current: positive quadratic stress and the original-row residual

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **PCS35**.
Status: **written auxiliary identity and exact scope calibration;
independent audit requested**. This note describes the law defect rather
than assuming it away. The unrestricted target remains open.

Inputs: GQL35, `contact_growing_quadratic_logarithmic_displacement.md`,
exact `dbdea3a62e34c72062c6db643eb04421d3bdcbfd`; the finite-stage
contact geometry and full-source restrictions stated there.

## 1. A positive second-order representation requiring no selection derivative

Let rho_r(dz) be the live marginal of the stopped constant reference in
GQL35, in elapsed time r. Let kappa_(r,z)(dy) be its chosen Borel genuine-
contact kernel. It is a probability kernel at every live sender and

    int y kappa_(r,z)(dy)=z.

Define the live contact marginal

    mu_r(dy)=int rho_r(dz) kappa_(r,z)(dy).

For every smooth phase test phi,

    int phi d(mu_r-rho_r)=int D^2 phi : dS_r,       (P1)

where the matrix-valued measure S_r is explicitly

    S_r = int rho_r(dz) kappa_(r,z)(dy)
                int_0^1 (1-a)(y-z) tensor (y-z)
                             delta_(z+a(y-z)) da. (P2)

It is symmetric positive semidefinite. Its total trace is exactly

    ||tr S_r||=(1/2)int |y-z|^2 rho_r(dz)kappa_(r,z)(dy). (P3)

To prove P1, use Taylor's formula with integral remainder on each segment
from z to y. The linear term vanishes after averaging because the contact
kernel has the exact barycenter z. The remaining term is P2. Consequently

    mu_r-rho_r=sum_(a,b) partial_a partial_b (S_r)_(a,b)        (P4)

as a phase distribution. No regularity, invertibility, Jacobian bound,
or time differentiability of the contact selection was used.

If the smallest eigenvalue of Qbar on the time interval is m_*>0, GQL35
gives, uniformly in r,

    ||tr S_r||<=E_alpha/m_*,
    int_0^h ||tr S_r||dr<=h E_alpha/m_*.            (P5)

Thus the original contact/reference discrepancy is not an unspecified
error: it is the double divergence of a positive quadratic stress with
an explicitly paid mass. Positivity of the stress alone does not give
absolute continuity or total-variation proximity of its endpoints.

## 2. The complete reference continuity defect

Write C=-B for the actual phase drift of the reference in increasing
elapsed time. On tests define

    A_lambda phi=partial_r phi+(Cz) dot grad_z phi+L_lambda phi,

and on measures/distributions define the forward operator

    P_lambda^* m=partial_r m+div_z(Cz m)-L_lambda m. (P6)

The constant operator L_lambda is self-adjoint in velocity. In particular
the full reference law has P_lambda^* rho=0 in the interior before killing.
For the live stopped law, retain its real source/exit distribution N_ref:

    P_lambda^* rho=N_ref.

When initial and terminal faces are included, N_ref consists of the initial
reference measure minus the TRUE exit measure, including the horizon exit.
Every jump exit is located at its actual receiving phase. It is not placed
at its sender and is not replaced by zero. For tests compactly supported
inside (0,h), only the interior exit contribution remains.

Let S denote dr S_r. Applying P_lambda^* to P4 gives the EXACT identity

    P_lambda^* mu
      =N_ref+sum_(a,b) partial_a partial_b R_(a,b), (P7)

where

    R=P_lambda^* S-CS-S C^T.                       (P8)

The operator in P8 acts componentwise on S and is a DISTRIBUTION; its
time derivative is not asserted to be a finite measure.

For the sign and affine commutator, expand

    D^2[(Cz) dot grad phi]
      =(Cz) dot grad(D^2phi)+C^T D^2phi+D^2phi C.

Therefore the difference current, tested against any smooth compact
space-time phi, is exactly

    <P_lambda^*(mu-rho),phi>
       =-int S : D^2(A_lambda phi).               (P9)

This proves P7--8 with their displayed signs. Constant-coefficient L_lambda
commutes with phase derivatives; its complete receiving tails remain in
the bounded smooth test A_lambda phi.

Equation P9 and P5 imply

    |<P_lambda^*(mu-rho),phi>|
      <=(h E_alpha/m_*) ||D^2(A_lambda phi)||_infinity,op. (P10)

Thus this continuity defect vanishes against every FIXED smooth test in
the logarithmic schedule. It is a negative-order distribution estimate.
It does not give a bounded total-variation source, nor justify testing
against a changing native field with unbounded derivatives. When a contact
selection has no specified endpoint traces, P7--10 are first interpreted
on the open time interval; no contact initial/terminal trace is invented.
If such traces are available, the distributional derivative of S retains
their contribution rather than deleting it.

## 3. The original-row equation contains a separate full residual

At contact sources y, let k(r,y,w) be the actual original increment-even
row. Its adjoint is defined weakly by

    <L_k^*mu,phi>=int L_k phi(r,y) mu(dr,dy).

Put

    J_k=(L_k^*-L_lambda)mu,
    <J_k,phi>=(1/2)int mu(dr,dy)
                    int delta_w^2 phi(r,y)
                            [k(r,y,w)-lambda]nu(dw).       (P11)

Then the exact original-row forward defect is

    P_k^*mu
      :=partial_r mu+div(Cz mu)-L_k^*mu
       =N_ref+partial_a partial_b R_(a,b)-J_k.     (P12)

The original coefficient residual J_k is not bounded by the small contact
stress or by the squared jump energy of ONE particular native feature.
Every receiver in P11 is retained. The row may vary arbitrarily at the
contact source, exactly as permitted by the original problem.

## 4. Exact calibration: zero contact cost does not identify the law

Take the globally constant field G=1, original height F=0, and any
transported or growing positive quadratic. Then Gamma=p-1, U=1 and
the genuine contact kernel can be kappa_z=delta_z. Thus

    S=0,  mu=rho,  delta=B_G=D=Gamma_k(G)=0.

The exact original field equation has source zero for EVERY row. In a
strict-contrast class Lambda>lambda, choose an original constant row
k=c with lambda<c<=Lambda. Let rho be the nonstationary
constant-reference law of row lambda, from a point or a smooth localized
initial distribution, before any boundary effects. Then

    P_c^*rho=(lambda-c)L_1 rho,                    (P13)

which is nonzero for generic initial data. For example, its Fourier
transform at a nonzero velocity frequency has the nonzero multiplier
c_sigma(c-lambda)|eta|^sigma applied to the reference transform,
where c_sigma>0 is the normalization of the stable kernel.

All height, original drift, contact displacement and original feature
energy resources in this example vanish exactly, but the reference/contact
law is still not an original-c forward law. This is an admissible auxiliary
calibration with a trivial constant solution, not a target counterexample.
It rules out precisely the inference that those feature-specific resources
or vanishing contact stress alone identify the original occupation law.

## 5. What the identity makes concrete

The geometric part of the contact current is now explicit and positively
controlled: P2, P5 and P9 require no derivative of a selected contact map.
There remain TWO separate obligations for a useful original-law bridge:

* Control the displayed stress current in a topology strong enough for the
  changing native feature or a justified common observer. A bound only for
  fixed smooth tests does not meet that requirement.
* Pay the full original coefficient residual J_k, or establish a comparison
  which genuinely does not require the contact law to be an original law.

The contact-only periodic-stripe calibration addresses the first issue at
the level of oscillation. The constant-field calibration P13 isolates the
second issue even when the geometric contact defect is exactly zero.
These are concrete boundaries of this deduction, not a claim that every
possible contact/current method fails.
