# A linear-risk upper bound for the signed passive current

Date: 2026-10-30. Author: /root/sharp_current.
Status: exact analytic consequence of the audited SPA score bounds;
independent audit requested. The upper bound is SIGNED. No matching
absolute-current bound or normalized log-risk bound is asserted.

Dependency: `current_scale_selected_passive_action.md` (SPA), frozen
6f3ddba66cad3ff8ad77808e56ee05545b4fd61f; its audit is
`scalar_audit_scale_selected_passive_action.md`,
3b8b15a9613a95344c0294bebf3ae13a53f293a5.

## SPR1. Prior, copy, and exact statement

Let a finite hidden measure of mass M carry Z, a color F in [0,1], and
an arbitrary even multiplier k(w) satisfying 0<=k(w)<=Lambda. The
coefficient may be correlated with the entire hidden sample. Observe
O=Z+G_h with SPA's positive probability copy Q_h. Write

    p(o)=E Q_h(o-Z),
    m(o)=E[F Q_h(o-Z)]/p(o),
    R(h)=E[(F-m(O))^2].

Here E denotes integration against the finite measure and the independent
copy; R is unnormalized when M is not one. Set r=h^(1/sigma). Assume
exactly SPA1.1--1.2, including relative vertical first and second scores
Cr^-1, Cr^-2 and bounded vertical shift comparisons for |u|<=r.

For the passive current

    T_k(h)=(1/2)E int k(w)nu(dw)int Q_h(g)
          [2F D_w m(Z+g)-D_w(m^2)(Z+g)]dg,

one has

    T_k(h)<=C Lambda R(h)/h,
    [T_k(h)]_+<=C Lambda R(h)/h.                    (SPR1.1)

The constant is independent of the prior, its mass, coefficient state/mark
complexity, and h. It uses no derivative of the original coefficient.
The same estimate holds for a positive residual k-c with a fixed additive
baseline 0<=c<=k. A residual allowed to change sign is not covered by
the large-mark sign argument below.

## SPR2. Small marks: the audited risk Hessian estimate

For a fixed hidden sample define

    A(w)=(1/2)int Q_h(g)
                  [2F D_wm(Z+g)-D_w(m^2)(Z+g)]dg.

SPA4 proves, for |w|<=r,

    E|A(w)|<=C R(h)|w|^2/r^2.                       (SPR2.1)

To expose its content, posterior centering gives

    |D_vm(o)|^2<=Cr^-2 Var(F|O=o),
    |D_v^2m(o)|^2<=Cr^-4 Var(F|O=o).

Use

    2F D_wm-D_w(m^2)
       =2(F-m)D_wm-|m(o+w)-m(o)|^2-|m(o-w)-m(o)|^2,

then Cauchy--Schwarz and the bounded-copy translation ratios on the
unit r-ball. The expectation of the posterior variance is R, so both
terms are linear in R. No independence between k and the posterior
error is used: after taking the absolute value simply use k<=Lambda.

Consequently the small-mark contribution is at most

    C Lambda R r^-2 int_(|w|<=r)|w|^2 nu(dw)
                                             <=C Lambda R/h.

## SPR3. Large marks: use the sign of the prediction loss

At any observation o, the exact algebraic identity is

    (1/2)[2F D_wm-D_w(m^2)]
       =(F-m(o))^2
           -(1/2)[(F-m(o+w))^2+(F-m(o-w))^2].        (SPR3.1)

The last two terms are nonnegative losses. Thus, for EACH hidden sample,

    A(w)<=int Q_h(g)(F-m(Z+g))^2 dg.

Since k is nonnegative and bounded above, this implies

    E[k(w)A(w)]<=Lambda R(h),

even if A(w) is negative. For a direct check, when A<=0 the desired
upper bound is automatic; when A>0 use both bounds. Integrating over
|w|>r gives C Lambda R r^-sigma=C Lambda R/h and proves SPR1.1.

The negative tail can be much larger than R. Taking an absolute value
BEFORE this step loses the estimate, which is exactly why SPA's
absolute approximation error retained a risk-free outer-tail term.

## SPR4. What a Dini risk budget would pay

For any time-indexed priors with a justified physical current identity,

    int dt int_0^H R_t(h) dh/h <infinity

implies the finite upper-current budget

    int dt int_0^H [T_(k,t)(h)]_+ dh
                       <=C Lambda int dt int_0^H R_t(h) dh/h.

Moreover the same upper-current integral over 0<h<epsilon tends to zero
as epsilon decreases to zero. No finite-feature approximation is needed
for this particular signed payment.

This statement does not by itself close CAR's normalized strip gate.
Dividing SPR1.1 by a positive R gives only T_k/R<=C/h, whose scale
integral diverges. Finite unnormalized current is compatible with a
positive fresh-source uncertainty edge and with risk tending to zero.
For example the differential inequality along a diagonal permits a
positive power of the remaining copy horizon. Thus a Dini risk bound
must be used in a further equation or commutator estimate; it is not
silently converted into an integrable normalized current or a zero
order-one current.

Finally the priors in a Dini theorem must be the SAME priors in the
physical current calculation. A geometric count weight, velocity
restriction, birth disintegration, or additional time blur changes that
prior and may add source terms. SPR is prior-free, but it does not
identify or discard those physical source/killing terms.
