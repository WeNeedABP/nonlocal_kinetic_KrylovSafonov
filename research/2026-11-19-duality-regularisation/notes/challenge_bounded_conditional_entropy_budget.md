# A bounded conditional entropy with a source-safe variational derivative

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: reconstructed auxiliary theorem and exact smooth physical identity;
independent audit requested. This implements the parent's conditional-score
suggestion while avoiding a velocity moment assumption and an unbounded
negative logarithmic source test. No spatial regularity conclusion is
claimed from the auxiliary budget alone.

## 1. Conditional density after fixed velocity observation

Fix `0<b<1`, `m>0`, and write `J=Psi_m *_v` for the probability Bessel
observation from the all-order matrix note. Let mu be any finite nonzero
nonnegative phase measure, of mass M, and set

    u_h=S_h mu,        g_h=J u_h,
    rho_h(x)=integral g_h(x,v)dv,
    r_h(x,v)=g_h(x,v)/rho_h(x).                             (C1)

Here S_h has the Q_p covariance, p>=1, from the fixed-pair ledger. At h>0
the denominator is strictly positive. At each x, r_h is a probability
density in v and is J applied to a conditional velocity probability.

Use the nonnegative convex function

    eta(r)=(1+r)log(1+r)-r,
    C_eta(h)=integral rho_h(x) integral eta(r_h(x,v))dv dx.   (C2)

The fixed kernel has finite eta integral in every dimension and order:

    K_eta=integral eta(Psi_m(v))dv<infinity.                (C3)

Near a possible kernel singularity this follows from the integrability
of `Psi_m log(1+Psi_m)`; at infinity eta(Psi_m) is bounded by a constant
times Psi_m squared. These are immediate from the Gaussian--Gamma kernel
bounds already checked in the shift-entropy note.

Pointwise Jensen in each conditional velocity prior gives

    0<=C_eta(h)<=M K_eta.                                  (C4)

No second moment, first moment, or density of the original prior is used.
The same definition and bound make sense at h=0 by disintegrating the
measure J mu relative to its original spatial marginal, even if that
marginal is singular. No unregularised spatial density is asserted.

## 2. Exact auxiliary conditional-score dissipation

The joint density and its marginal obey the same full-phase auxiliary
operator after lifting the marginal as a function constant in v:

    partial_h g_h=div(B_p(h)grad g_h),
    partial_h rho_h=div(B_p(h)grad rho_h)
                  =(p+2)h^(p+1)Delta_x rho_h.             (C5)

The Hessian of the perspective `rho eta(g/rho)` therefore gives

    -partial_h C_eta(h)
      =integral rho_h/(1+r_h)|grad r_h|^2_(B_p)
      =integral (rho_h+g_h)
                    |grad log(1+r_h)|^2_(B_p).             (C6)

Consequently

    integral_0^H integral (rho_h+g_h)
                |grad log(1+r_h)|^2_(B_p) dh
       <=M K_eta,                       for every H>0.    (C7)

In particular this pays the conditional spatial score with weight
h^(p+1), and the velocity score with weight h^(p-1).

Here are the relevant analytic justifications. On every positive h
interval, Gaussian smoothing bounds the usual Fisher information of g_h
and of rho_h by conditional Jensen applied to the Gaussian score. Moreover

    rho/(1+r)|grad r|^2
       <=g|grad log r|^2,

and the latter is finite after expanding the joint and marginal scores.
The positive matrix B_p permits the usual Cauchy--Schwarz estimates for
cross components. Compact cutoffs justify the perspective chain rule;
one can also approximate the finite prior and use its nonnegative Hessian
dissipation. The lifted marginal has infinite velocity mass, but the
perspective itself and its differentiated Hessian are integrable as just
shown. No entropy of that infinite reference is subtracted on its own.
Finally (C4) and monotonicity pass the lower endpoint in the nonnegative
integrated identity, yielding (C7).

## 3. The common signed-source derivative is logarithmically bounded

At fixed h put ell=log(1+r_h) and define the spatial scalar

    a_h(x)=integral [eta(r_h)-r_h eta'(r_h)]dv
          =integral [log(1+r_h)-r_h]dv.                     (C8)

Since r_h is a probability density and `0<=log(1+r)<=r`,

    -1<=a_h(x)<=0.                                        (C9)

The first variation with respect to a perturbation of g_h is

    delta C_eta=integral [ell_h(x,v)+a_h(x)] delta g_h.     (C10)

A perturbation S of the ORIGINAL mass gives `delta g_h=J S_h S`, so
the exact original-source test is

    U_h=S_h^*[J ell_h+a_h(x)].                             (C11)

The spatial term is unchanged by J, since J preserves the velocity
marginal. This is one common-source test, not two independent charges.

The conditional Gaussian covariance of u_h at fixed x is `(h^p/2)I`.
It follows, without a lower bound on rho_h, that

    ||r_h||_infinity<=C_d h^(-pd/2).                       (C12)

Indeed the conditional velocity law is a positive mixture of Gaussians
with that common covariance, followed by the probability convolution J.
Thus (C9)--(C12) imply

    ||U_h||_infinity<=C_(d,p)[1+|log h|],       0<h<=H.     (C13)

Every finite signed original source has the integrable charge

    integral_0^H |<S,U_h>|dh
       <=C H(2+|log H|)||S||_TV.                           (C14)

This includes finite signed spacetime sources through the same uniform
test bound. No velocity moment of an exit overshoot is used. Positive
interpolation of two original finite priors and (C13) also gives a local
total-variation Lipschitz estimate for C_eta at each fixed h; the zero
prior is handled by positive homogeneity and (C4). Differentiability at
the zero measure need not be asserted.

## 4. A correct-carrier shift budget with the spatial marginal background

For c>0 let J_c be the same-rate Bessel kernel of shape c. Define

    V_c(h)=integral (g_h-J_c g_h)log(1+g_h/rho_h).           (C15)

Velocity translation leaves rho_h unchanged. The log-sum argument from
`challenge_bessel_shift_entropy_flux_coercivity.md`, blob
`17c91d6757853117d5e2172c1a5c98baca459756`, therefore applies with identical
background rho_h(x) in place of 1. Equivalently, apply its conditional
version at each x and integrate against rho_h dx. It gives

    0<=V_c(h)<=M C_(d,b,c),                                (C16)

where the finite translation-entropy constant is the same as in that note.

Both `rho_h+g_h` and its velocity translates solve (C5). Their relative
entropy dissipation gives, with `s_h=grad log(1+r_h)`,

    -partial_h V_c(h)
       =integral Psi_(m,c)(w) integral (rho_h+g_h)(y)
                |s_h(y+(0,w))-s_h(y)|^2_(B_p) dy dw.       (C17)

The common `grad_x log rho_h` in the two logarithmic gradients cancels.
Jensen now proves

    integral_0^H integral (rho_h+g_h)|J_c s_h-s_h|^2_(B_p) dh
       <=M C_(d,b,c).                                    (C18)

The infinite background is handled through the nonnegative relative
entropy integrand or the conditional formula (C15); it is never assigned
a separate finite entropy. The positive-h integrability follows from
the conditional-score bounds used in (C6).

## 5. Legitimate matrix-flux estimate for this conditional entropy

Use the actual positive-matrix representation

    T mu=c_m D_v D_v:(A J mu)+S,
    A_h g_h=S_h(A J mu),
    lambda0 I<=A_h<=Lambda0 I.

The scalar a_h in (C11) is independent of v and contributes nothing to
the velocity matrix flux. Its exact physical contribution is therefore

    F_h=c_m integral A_h g_h:D_v D_v J ell_h.               (C19)

Since `grad_v g_h=(rho_h+g_h)grad_v ell_h`, the same one-step integration
by parts and Young inequality as in the shift-entropy flux theorem give

    F_h<=-(c_m lambda0/2) integral
                        |grad_v g_h|^2/(rho_h+g_h)
           +C c_m integral g_h|grad_v A_h|_F^2
           +C c_m integral (rho_h+g_h)
                           |J grad_v ell_h-grad_v ell_h|^2. (C20)

Multiplication by h^(p-1) and integration in h pays the last term by
(C18), and the middle term by the fixed passive matrix-label budget.
For p=1 neither term needs an auxiliary power. This is an estimate of
the actual matrix contribution; it does not replace the physical
transport current or make the marginal obey a kinetic equation.

## 6. The exact physical transport term, rather than a shared-transport assumption

For the physical identities in this section assume, in addition to the
smoothness/decay needed for the chain rule, that the original first
absolute velocity moment is locally integrable in physical time. This
ensures that the following observed velocity current is a finite locally
integrable current. The assumption is automatic for a truly stopped
population supported in `|V|<=R` before exit; it is not part of any
auxiliary or common-source estimate in Sections 1--5. Keep the actual
observed original-velocity current

    j_h=S_h J(V mu),
    beta_h=j_h/g_h,
    bar_beta_h(x)=(integral j_h(x,v)dv)/rho_h(x).           (C21)

The letter beta_h here denotes a vector conditional velocity, not the
Bessel order b. The observed equation in current form is

    partial_t g_h+div_x j_h
        =c_m D_v D_v:J(A_h g_h)+J S_h S.                  (C22)

There is no artificial current `v g_h` in (C22). Applying the same
source variation and matrix calculation to C_eta gives its exact
transport production

    P_cond(h)=integral g_h (beta_h-bar_beta_h)
                            .grad_x log(1+r_h).           (C23)

To verify it, differentiate (C8):

    grad_x a_h=-integral r_h grad_x log(1+r_h)dv.

Insert this identity into `integral j_h.grad_x(ell_h+a_h)`. The spatial
mean of the current produces precisely the subtracted bar_beta_h in
(C23). Thus the physical balance is

    partial_t C_eta(h)=F_h+P_cond(h)+source charge.         (C24)

For a truly stopped population with `|V|<=R` before exit, beta_h and
bar_beta_h are bounded by R. That bound alone does not make (C23)
integrable in h: its x-score is paid only with h^(p+1) in (C7).
Small posterior velocity variance likewise cannot be multiplied by an
unpaid large spatial score and then discarded.

This is the remaining conditional spread/thin-fiber interface. A proof
must relate the exact covariance current in (C23), the original collision,
and the spatial marginal entropy. Treating rho_h and g_h as if they
shared the same PHYSICAL transport would omit (C23). They do share the
auxiliary diffusion in (C5), which is all that was used for (C6).

One possible nonnegative spatial target functional is

    integral eta(rho_h(x))dx+C_eta(h).

Its second term is uniformly bounded by (C4), its original-source test
is logarithmically bounded after adding `log(1+rho_h)`, and its fine face
controls the original spatial marginal entropy. The physical transport
of its first term is the actual marginal current paired with
`grad_x log(1+rho_h)`. No coercive bound for the sum of that term and
(C23) is established here.
