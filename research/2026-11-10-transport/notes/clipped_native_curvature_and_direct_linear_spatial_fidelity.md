# Clipped native curvature gives direct linear spatial fidelity

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **CFL**.
Status: auxiliary derivation; independent audit requested.

This combines the archived CBRF clipping argument with the new FGT
endpoint weight. It gives linear absolute spatial error on the ordinary
FGT law, without first removing a finite channel. The stronger input is
the full native clipped-curvature budget. DLF remains useful under its
weaker drift-only input; its proof is not being reclassified.

## 1. Exact native input and inherited clipping estimate

Write sigma=2s, m=d+sigma, nu(dw)=|w|^(-m)dw. Fix a finite horizon H
with the original strict future buffer. The common original law has
increment-even row lambda<=q<=Lambda and immutable binary tag I.
Retain any observed birth time and the actual spatial birth/tag law.
The initial velocity has one fixed independent product density r0.
The statement also applies to a finite-mass actual first-source cohort,
with its original exit retained and all budgets measured on that cohort.

Let W be the original classical field and f=clip_[0,1] W.
Stop the raw process at its actual exit tau, including its true
overshooting value. Suppose its native estimates give

    sup_(t<=H) E|f(t cap tau,Z_(t cap tau))-I| <= D,
    E TV(B^W;[0,H]) + E O
      + E integral_0^(H cap tau) integral |delta_w^2 W|nu(dw)dt <= C D,
    O=sup_(t<=H)dist(W(t cap tau,Z_(t cap tau)),[0,1]).       (CFL1)

All receiving values in the curvature integral are the full actual
values of W, including marks that leave the box. These are CPB's
classical estimates on a fixed strip. For an actual first-source
cohort, optional sampling and restriction to its one future subpath
must be used; a new process is not restarted after the original exit.
The statement is not inferred from a small ordinary posterior alone.

For completeness, the precise inherited CBRF argument is short.
Set p0(u)=u^- and p1(u)=(u-1)^+. Convex Tanaka gives positive
compensators C0,C1 for the stopped raw process and

    E Ck(H) <= E pk(W_(H cap tau))+E TV(B^W) <= C D.

Let Rk,w be the sum of the two convex jump remainders at marks w,-w.
The even lower row gives dCk>=(lambda/2) integral Rk,w nu(dw)dt.
With consistent subderivatives at the two corners,

    delta_w^2 f
       =[1+p0'(W)-p1'(W)]delta_w^2 W+R0,w-R1,w,

and the bracketed coefficient belongs to [0,1]. Consequently

    E integral_0^(H cap tau) A_f(t,Z_t)dt <= C D,
    A_f=integral |delta_w^2 f|nu(dw).                       (CFL2)

This is CBRF6, not a new clipping theorem. Localization retains
any nonnegative continuous Tanaka term and the true terminal
overshoot, so no receiving overshoot is guessed from the live value.

## 2. The finite even channel pays a linear receiving deficit

Let r(v)=c_m<v>^(-m), and choose a fixed fast weight

    h(v)=epsilon c_m<v>^(-M),   M>m,

with epsilon small enough that the full even finite channel

    K(v,dy)=h(v)[r(y)+r(2v-y)]dy                             (CFL3)

is dominated by the original kernel, uniformly in t,x.
Its total rate is 2h(v), and K(v,d(v+w)) is even in w.
The standard product/reflected Student estimate gives this
domination and also K(v,d(v+w))<=C nu(dw). No channel is removed.

For binary I define G_y=|f(t,x,y)-I| and G_v=|f(t,x,v)-I|.
Because absolute binary error is affine on [0,1], exactly

    integral K(v,dy)G_y
       =2h(v)G_v+(1-2I)L_K f(t,x,v),                       (CFL4)
    L_K f=(1/2)integral delta_w^2 f K(v,d(v+w)).

Thus |L_K f|<=C A_f, and CFL1--2 imply

    E integral_0^(H cap tau) integral K(V_t,dy)
                         |f(t,X_t,y)-I|dt <= C_H D.         (CFL5)

The left side is nonnegative. We only upper-bound its exact right
side by the live error and absolute curvature. This uses the
unchanged original law, includes every receiving tail, and incurs
neither a square root nor a sum over the number of source events.

## 3. FGT cancels the incoming weight

Use the ordinary h-transform of this original even law and tilt the
initial product receiver to r0 h/a0, where a0=integral r0 h>0.
FGT gives V_pot=L_q h/h>=-C_M and the exact whole-path density,
through every bounded stopping time S,

    Z_S=h(V_S)/a0 * exp[-integral_0^S V_pot(t,Z_t)dt].       (CFL6)

The product part h(v)r(y) of CFL3 becomes the genuine constant
reset a(P_eta-Id), where

    a=integral r h,        eta(y)=r(y)h(y)/a.

All other jumps remain. Choose M as required by any later FGT/RLB
moment application; CFL5 itself only requires M>m.

Define the deterministic spatial field

    m_f(t,x)=integral eta(y)f(t,x,y)dy.

Since eta<=||h||_infinity r/a, the product part of K yields

    h(v)|m_f(t,x)-I|
       <= (||h||_infinity/a) integral K(v,dy)
                                      |f(t,x,y)-I|.        (CFL7)

Retain h(V_t) in CFL6, use its lower potential bound, and integrate
CFL7 against the original pre-exit occupation. Then

    E^h integral_0^(H cap tau)|m_f(t,X_t)-I|dt <= C_H D.

If e=P(tau<=H), the same bounded density gives P^h(tau<=H)<=C_H e.
The field is bounded by one, so on the unstopped common continuation

    E^h integral_0^H |m_f(t,X_t)-I|dt <= C_H(D+e).            (CFL8)

Thus the particular classical spatial field has linear L1 error
on the ordinary FGT law with its full constant reset. Its own
spatial posterior can be rebuilt under that law; testing with m_f
also gives small ordinary spatial Bayes risk. This is an improvement
over SBB's squared-error argument when the stronger CFL1 input is
available. It does not transfer a conclusion to an unspecified law.

## 4. Native noisy face and its precise scope

Suppose the prescribed fixed-alpha classical limit additionally gives

    |m_f(t,x)-m_f(t,y)|
       <=exp(C alpha)|x-y|^(alpha/(1+sigma)),
    E^h integral |m_f(t,X_t)-I|dt <= C alpha.                (CFL9)

The nearest-level-set proof in DLF then applies on this ordinary FGT
law: after averaging over a fixed positive-length observation interval
and revealing all original birth/age coordinates,

    R_alpha(exp(-z)) <= C/z,
    z>=z0,       alpha z<=1+sigma.                          (CFL10)

Specifically use levels epsilon and 1-epsilon with
epsilon=alpha z/[16(1+sigma)]. Their separation is at least
exp[-C-4(1+sigma)epsilon/alpha]; native classification failure is
at most C alpha/epsilon, and an independent spatial Gaussian of
scale exp(-z) crosses the separation with exponentially small
probability. No velocity cutoff is required.

The approximation and true-exit errors must be removed at fixed alpha
before applying the sharp-field modulus. A fixed-j smooth field is
not assigned a uniform derivative or Holder constant.

CFL10 provides a quantitative fine face at polynomial observation
scales as alpha tends to zero. It does not pay the remaining original
row covariance or common rough transport current. It also does not
pass through a later unbounded acceleration likelihood for free.

## Exact sources

- CPB, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  9c264371414cff9e6206dfe9c9abb6c36147c00d, especially CPB2,7,9--12.
- CBRF, research/2026-11-08-endpoint-communication/notes/native_clipped_curvature_and_relative_birth_refit.md,
  6f50d7b5b3974bedba713b407994f87787f7adf0, complete note read;
  Section 1 reconstructed above. Its separate infinite source-clock
  refit conclusion is not needed here.
- FGT, fast_student_ground_state_native_transfer_and_jump_moments.md,
  fae39520f1f63fe17a4e092914784ccfa9e8b9be, matching audit
  e90ec477b6f2886374e38c06f4bc840e093b1900.
- DLF, double_even_source_removal_and_linear_spatial_fidelity.md,
  c3c92502eb29eb6fb70f8c9886b7c8cec1a6abf7, matching audit
  4a4d475cea85b95e45e68d9ea9ccd7b097f8a49c, for comparison
  with the weaker input and the logarithmic classifier calculation.

No complete proof or counterexample to the target is asserted.

