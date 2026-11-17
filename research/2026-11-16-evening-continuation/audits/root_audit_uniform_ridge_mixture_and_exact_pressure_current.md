# Root audit of the uniform affine-ridge mixture

Date: 2026-11-17 UTC. Reviewer: /root.
Candidate: URM26 version 2,
../notes/fourier_uniform_ridge_mixture_and_exact_pressure_current.md.
Frozen candidate blob: ab086bbac05d8040135dfc55f5b0256b18fee080.
Verdict: **NO_GAP_FOUND at the explicit same-law potential, full
zero-lower-ridge ledger, and stated remaining-pressure scope.**

The complete candidate was read. The reviewer had proposed testing
ridge averaging, but did not derive the uniform mixture, its exact
Stieltjes expression, or its integrability proof before receiving this
candidate. The underlying LTA candidate and its full collision/leading
transport calculation were already completely reconstructed in this
reviewer's separate LTA audit. This is an internal written audit,
not formal or external verification.

## 1. Exact value and comparison

At a fixed actual output let r=Var(U), s=Var(V), c=Cov(U,V).
The Schur inequality c^2<=rs and bounded U give 0<=r<=1/4.
Integrating r-c^2/(s+rho) over 0<rho<B yields

    p_B=r-(c^2/B)log(1+B/s).

On the admissible set, c^2 log(1+B/s)<=r s log(1+B/s) tends
to zero as s decreases to zero. Thus defining p_B=r there is
the claimed continuous value extension. This statement is distinct
from the coefficient-square quotient below.

For x=B/s, integration of
1/(1+z)<=1-z/(1+x) on 0<=z<=x proves

    1-log(1+x)/x >= x/[2(1+x)].

Consequently p_B>=r B/[2(s+B)]. Integrating and applying
Cauchy--Schwarz to sqrt(m r/(s+B)) and sqrt(m r(s+B)) gives
the exact URM5 denominator. The inequality r<=1/4 pays the
mixed moment int m r s by M_2/4. This is global, depends on B
and the actual second moment, and gives no pointwise pressure floor.

Likewise direct integration gives

    average b_rho^2=c^2/[s(s+B)]<=r/(s+B)<=1/(4B).

At s=0 its defining integral is zero. Along c^2=rs with r fixed,
the displayed quotient may approach r/B, so it has no universal
continuous extension there. Version 2 correctly distinguishes these
two different limits. Its definition, not an asserted continuity,
is what is used in the proof.

## 2. Complete signed ledger and constants

URM7 is exactly LTA's inequality for the same affine potential:
the full live physical collision, ordinary W_U, and both leading
transport terms are included. The retained negative term is
(c_0/2) E[b_rho^2 <V>^2]. The average of the rho^2 risk clock
is bounded by B^2 P_B, since every R_rho is nonnegative.
This gives URM8 with coefficient-square dissipation exactly

    int m c^2 E_y<V>^2/[s(s+B)].

There is no extra reset subtraction: the complete collision
already includes the actual reset. The parameter B<=L epsilon
bounds this particular positive clock, while the signed pressure
and all varying-parameter terms remain explicit.

For the pressure, differentiating b=c/(s+rho) gives four terms.
The integrals of (s+rho)^(-j), j=1,2,3, give precisely the three
Stieltjes coefficients in URM9. In particular

    average (s+rho)^(-3)
      =(2s+B)/[2s^2(s+B)^2].

The signs and factors in URM10 follow. These are the same current
moments and optimizer, not a posterior fitted to a new source.

The centered quadratic feature Q_rho has mean zero and
E[A Q_rho]=rho t/(s+rho). Pairing it with U-u gives h-b_rho t.
Thus ridge averaging retains a separate quadratic-feature covariance.
The pointwise c=0 diagnostic only distinguishes this covariance
from the ridge-envelope square; it is not used as a global current
obstruction or an admissible kinetic counterexample.

## 3. The zero lower ridge is justified

The centered Student-score differentiation is valid at each
positive epsilon. The precise identities are

    c_y=E[(U-u)A(ell-E ell)],
    s_y=E[A^2(ell-E ell)].

Since |ell|<=p/epsilon and r<=1/4, these imply the estimates
in URM12, including the bound 2p sqrt(s)/[epsilon(s+rho)]
for |b_rho,y|. No derivative of the coefficient row is used.

Bound |h| by s and |c| by sqrt(s)/2. Integrating the absolute
pressure gives

    average 2|H_rho b_rho,y|
       <=4p/epsilon [
          s^(3/2) B^(-1)log(1+B/s)+|t|/(2(s+B))]
       <=4p/epsilon [sqrt(s)+|t|/(2B)].

The integrated third centered moment is at most 8 E|V|^3;
the second moment pays int m sqrt(s). BCV supplies a uniform
strict moment above three on the actual physical strip in
d=1, sigma>1. This dominates the full pressure in space,
physical time, and rho at fixed positive B and epsilon.

The exact collision is absolutely integrable as well. Its
square is bounded by 2 Gamma U+2 b_rho^2 Gamma V. The complete
natural estimates Gamma V<=C<V>^2 and |L_Q V|<=C<V> retain
all receiving marks. The average b_rho^2<=1/(4B) pays every
coefficient-square term against the actual second moment.
For the b_rho^2 A L_Q V term use the conditional inequality
E|A L_Q V|<=C(E A^2+E<V>^2). The term linear in b_rho is
paid by average |b_rho|<=1/(2sqrt(B)). No independent fresh
receiver trace appears.

The leading combination is also dominated directly:
D_rho=u_y-b_rho vbar_y=E[e_rho ell],
E e_rho^2<=r, and rho |b_rho|<=sqrt(rho)/4.
The resulting bound is integrable at rho=0. These are bounds
for the complete currents, not just for a favorable one-sided
inequality. Integrating first over rho_min<rho<B, then using
absolute domination and endpoint convergence, proves the
complete weak-in-physical-time ledger. It does not require an
individual zero-ridge optimizer or its derivative to converge.

## 4. Native faces and parameter changes

Each R_rho is a positive contraction quadratic form in the target
field at fixed prior. Their positive average therefore obeys the
same square-root triangle bound uniformly in B. At the unchanged
genuine product birth the immutable bit has zero conditional
velocity covariance, so every R_rho(I)=r_X(I) and their average
has exactly that value. The upper bound P_B<=r_X preserves the
already established fine-value interface. Neither observation
time nor a shrinking-position coarse face is supplied by this
algebra.

Differentiating the upper endpoint yields
B partial_B P_B=R_B-P_B. The function rho -> R_rho is increasing,
nonnegative and concave. Hence R_B<=2P_B and
0<=B partial_B P_B<=P_B. The relative Student scale derivative
acts on the entire nonnegative loss plus ridge penalty, so the
optimizer envelope gives |partial_epsilon P_B|<=C P_B/epsilon.
These statements can be read in the almost-everywhere/absolutely
continuous sense needed for the weak ledger. The reverse signs
-B' partial_B P_B and -epsilon' partial_epsilon P_B are correct.
A growing B contributes favorably, while a decreasing B has
the explicit |B'|/B clock.

## Outcome

The exact logarithmic mixture, complete zero-lower-ridge passage,
ordinary full-tail current, retained dissipation, and native face
statements are supported. Uniform averaging is a useful admissible
potential; it does not by itself estimate the signed pressure
URM10, establish native spatial communication, or solve the target.

The next step is to pair URM10 with actual fixed-future harmonic
chronology or another exact same-law identity, keeping the full
higher transport flux and all source terms. A finite third moment
justifies the current but does not pay it with a scale-uniform clock.

Fixed project deadline: 2026-11-17 05:39:07 UTC.
