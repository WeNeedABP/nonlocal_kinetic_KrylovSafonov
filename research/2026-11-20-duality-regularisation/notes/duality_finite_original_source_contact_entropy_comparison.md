# Finite original-source contact comparison without differentiating moving tests

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **FEC34**.
Status: exact conditional finite-time entropy estimate. It answers
one source-matching question in the common-time-level route.
The global majorant/contact premise below is NOT inferred merely
from a phase-flat costate or a small Bellman defect on one carrier.

Context: SCV34 **7354e44549f539a580a7642c342a5f7930dd857a**;
UCO34 **c4f8463fba3cdaf25e23a1486ad0afadf7c4086a**;
OCC34 **e2795a0ed30b7d933b71c243f318c0dc4dec3e8f**. The
argument below is a direct concavity/stopped-source calculation.
It does not use a derivative bound for a fine observation kernel.

## 1. Declare the precise contact premise

Let E_t be any nonnegative concave positively one-homogeneous
functional of two positive populations. In particular it can be
the observed quadratic overlap for a common kernel K_t whose
age or kinetic chart depends on t. For an actual pair mu_i(t),
let f_i(t,z) be admissible dual tests satisfying

    E_t(nu_0,nu_1)<=sum_i <nu_i,f_i(t)> for every positive pair nu,
    E_t(mu_0(t),mu_1(t))=sum_i <mu_i(t),f_i(t)>.     (E1)

For quadratic overlap these are exactly the actual backprojected
tests K_t^*(pi^2), K_t^*((1-pi)^2). E1 is valid without asserting
that an independently evolved pair has the same posterior.

Let F_i>=0 be the full classical native heights and let k be the
ORIGINAL row. Assume its actual stopped source inequality

    (partial_t+v.grad_x+L_k)F_i<=A_i.               (E2)

Fix a constant tau>=0 and scalar time functions b_i(t). The
additional global majorant premise is

    P_i(t,z)=tau F_i(t,z)+b_i(t)-f_i(t,z)>=0        (E3)

on every live phase relevant to the comparison. Its actual
sender contact deficit is

    D_t=sum_i <mu_i(t),P_i(t)>=0.                  (E4)

The functions b_i must be actual time functions in the stated
formula. A distributional derivative of a BV common costate is
not silently substituted for one. This is one of the remaining
premises in a possible application.

## 2. Evolve each sender by the original row and keep true exits

From the original sender mu_i(t), independently evolve the
ORIGINAL k law for time h, stopping only at its true source-box
exit. Let nu_i^(t,h) be its live endpoint measure, Xi_i^(t,h)
its true receiving exit measure during that prefix, and

    m_i(t)=|mu_i(t)|,
    A_(t,h)=sum_i E_(mu_i(t)) int_0^(h wedge exit)
                          A_i(t+s,Z_s)ds.

Stopped Dynkin gives

    sum_i <nu_i^(t,h),F_i(t+h)>
       +sum_i int F_i(exit)dXi_i^(t,h)
          <=sum_i <mu_i(t),F_i(t)>+A_(t,h).       (E5)

Every mark and overshoot belongs to that original prefix law.
No history-dependent source has been frozen at a new receiver.

Use the FUTURE actual test only as the dual upper bound E1:

    E_(t+h)(nu^(t,h))<=sum_i <nu_i^(t,h),f_i(t+h)>.

Then E3 and E5, followed by the sender Euler equality in E1,
give exactly

    E_(t+h)(nu^(t,h))-E_t(mu(t))
      <=D_t+sum_i m_i(t)[b_i(t+h)-b_i(t)]+tau A_(t,h)
        -sum_i int [tau F_i(exit)+b_i(t+h)]dXi_i^(t,h).
                                                               (E6)

This is the finite source-matched entropy comparison. It uses
neither partial_t f_i nor a derivative of the original A_i.
The future test need not be paired with the future ACTUAL law:
its only role is an admissible upper bound for the entropy of
the original-prefix endpoint pair.

If b_i(t+h)>=0, the entire exit term is favorable. In general
retain it exactly, or bound its adverse part by
sum_i [b_i(t+h)]_- |Xi_i^(t,h)|. Dropping that term without
checking its sign would be unjustified.

## 3. Time integration telescopes the scalar levels

For a conservative family with constant cohort masses and
locally integrable b_i, integrate E6 over a<=t<=b-h. Its scalar
term is exactly

    sum_i m_i [int_(b-h)^b b_i(s)ds-int_a^(a+h)b_i(s)ds]. (E7)

Thus no time derivative of the moving posterior appears even
after time integration. If A_i<=A and total mass is at most
one, the integrated original-source term is at most
tau A h(b-a-h).

For live actual cohorts whose masses m_i(t) decrease by their
own true exits, retain their bounded-variation mass functions.
The exact scalar identity is

    int_a^(b-h) m(t)[b(t+h)-b(t)]dt
      =int_(b-h)^b m(s)b(s)ds-int_a^(a+h)m(s)b(s)ds
         +int_(a+h)^b [m(s-h)-m(s)]b(s)ds.          (E8)

For bounded b the last term has absolute value at most
h ||b||_infinity TV(m;[a,b]). It is the actual outer cohort
exit cost, distinct from the original-prefix exits in E6.
This gives a complete finite-time ledger in the killed setting.

## 4. Exact contact versus approximate contact

If D_t=0 almost everywhere, the integrated finite estimate has
no sender loss. Whenever the ordinary original-generator limit
is independently justified at that classical stage, it yields
the corresponding original-current inequality with only the
scalar time boundary, original source, and true exits. For a
smooth moving observer the infinitesimal entropy expression is

    partial_t E_t(mu(t)) at fixed mu
       +sum_i <mu_i(t),(v.grad_x+L_k)f_i(t)>.

The expression is obtained by differentiating the FUNCTIONAL
along its original-prefix evolution, not by assuming a bound
for partial_t f_i. This paragraph does not assert a uniform
native/fine-scale generator passage for a merely measurable row.

If only int_a^b D_t dt<=delta is known, division of the finite
estimate by h costs exactly delta/h. The finite estimate itself
still has no e^(-1) or other fine-observer derivative factor.
One must either retain a finite mesoscopic h or prove the needed
contact accuracy before taking h to zero. Sending h to zero
with a fixed positive delta would reopen the gap.

An approximate global majorant
f_i<=tau F_i+b_i+epsilon_i(t,z), epsilon_i>=0, adds the literal
future-prefix term <nu_i^(t,h),epsilon_i(t+h)> to E6. It cannot
be charged to the original actual carrier without proof.
A uniform O(tau) bound pays it numerically, but then gives the
real O(tau/h) error after division by h.

## 5. Why this does not yet complete the global-costate route

For a phase-flat GOC gauge a_i(t), the exact backward equation
contains the positive impulse penalty and the original term
tau chi A_i. It does NOT by itself provide E3 with zero contact
deficit on the needed source. Boundedness of A_i permits a
numerical O(tau) majorant error; it does not authorize deleting
that term before differentiation. E6 is useful precisely because
it retains such errors without differentiating the rough A_i.

The remaining executable obligation is therefore precise:
construct the global majorant and sender deficit with enough
accuracy, or use its finite-time version directly, and compare
the resulting original-prefix entropy to the target's actual
communication functional. The source and moving-test conversion
in E6 is exact once that premise is supplied. No generic adjoint
density, source-row relabelling, or disappearance of the common
time level has been inferred.
