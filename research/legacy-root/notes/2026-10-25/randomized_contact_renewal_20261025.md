# A positive renewal probe for concentrating contact fans

Version RCR1, 2026-10-25. Author: `/root/compactness_rigidity`.
**Complete elementary auxiliary lemmas, author-checked; no target proof.**
The point is to distinguish concentration of one contact fan from
concentration after velocity renewal. No assertion below substitutes a
modified position drift for the exact kinetic transport.

## RCR1 — One random switch creates a bounded-density component

Fix T>0 and 0<a<b. Let V_- and V_+ have arbitrary probability laws
supported respectively in [-b,-a] and [a,b]. They may be singular,
atomic, or dependent on one another. Let U be uniform on [0,T],
independent of the pair. Define the endpoint of the two exact ballistic
segments by

    X_T=x_0-U V_--(T-U)V_+.

Then the law of X_T has a density bounded above by 1/(2aT).
Indeed, conditional on (V_-,V_+)=(v_-,v_+), the map

    u -> x_0-Tv_+ +u(v_+-v_-)

is affine with slope at least 2a. Its pushforward of du/T is the
uniform density 1/[T(v_+-v_-)] on its image interval. Averaging these
conditional densities proves the claim. In particular, for every
measurable E subset R,

    P(X_T in E) <= |E|/(2aT).                       (RCR1.1)

Thus no Cantor dimension or velocity-law uniform-integrability premise
is needed. If a larger renewal experiment contains this separated-block
subexperiment with probability at least p_0>0, its whole endpoint law
has a subprobability measure of mass at least p_0 with density at most
p_0/(2aT). Consequently

    P(X_T outside E) >= p_0[1-|E|/(2aT)].           (RCR1.2)

This is exactly a fixed-fraction escape statement when |E|<=aT.
It is weaker than a bound on the whole endpoint law.

The assumption that U is independent of the velocities is substantive.
For example, choosing U as a function of the velocities to force a
prescribed endpoint would invalidate the conditional-density argument.

## RCR2 — A time-dependent, position-independent extension

Let b_-(q,c_-) and b_+(q,c_+) be measurable bounded spatial velocities
on [0,T], with

    b_-(q,c_-) >= a,       b_+(q,c_+) <= -a

for every label outside irrelevant null sets. Labels may again have any
joint law. They are independent of a uniform switch time U. Set

    X_T=x_0+integral_0^U b_-(q,c_-)dq
              +integral_U^T b_+(q,c_+)dq.

For each label pair, the endpoint map F(U) is absolutely continuous,
with derivative at least 2a almost everywhere. Therefore
F(u_2)-F(u_1)>=2a(u_2-u_1), so its inverse is Lipschitz with constant
1/(2a). The pushforward of du/T has density at most 1/(2aT).
The conclusions RCR1.1–2 remain valid. This does not require either
individual velocity path to have bounded variation.

## RCR3 — The exact spatial-compression factor in an actual contact flow

Suppose now that b_i(q,x) are C1 in x, continuous in q, and uniformly
bounded on the compact region containing the flows. Write
Phi_i(q,s,x) for the corresponding flow. Start with field b_1, switch
once at time u to field b_2, and observe at T:

    F(u)=Phi_2(T,u,Phi_1(u,0,x_0)).

Differentiating the flow composition gives

    F'(u)=A_2(T,u,X_1(u))
                   [b_1(u,X_1(u))-b_2(u,X_1(u))],       (RCR3.1)

where

    A_2(T,u,x)=partial_x Phi_2(T,u,x)
             =exp(integral_u^T partial_x b_2(q,X_2(q))dq)>0.
                                                               (RCR3.2)

The identity follows from
partial_u Phi_2(T,u,x)=-partial_x Phi_2(T,u,x)b_2(u,x)
and X_1'(u)=b_1(u,X_1(u)). Thus a uniform separation between the two
instantaneous velocities ensures monotonicity of the switch-time map,
but does not ensure a uniform inverse-Lipschitz bound. A lower bound on
A_2 is still needed for the RCR1 density argument.

For the smooth, unique upper Moreau contact V(t,x,c), with

    G_c(t,x)=max_v[f(t,x,v)-(v-c)^2/(2kappa)],
    1-kappa f_vv(t,x,V)>0,

stationarity yields

    V_x=kappa f_xv/(1-kappa f_vv).

The backward field is b(q,x)=-V(t_*-q,x,c), so RCR3.2 contains exactly

    exp(-integral_u^T
              kappa f_xv/(1-kappa f_vv)(t_*-q,X_2(q),V)dq).
                                                               (RCR3.3)

There is presently no structural lower bound for this factor in the
repository. It is not legitimate to remove it by appealing to the
order of the contact velocities in the center label. Order in that
label and expansion in the starting position are different derivatives.
The differentiability hypotheses in this section are additional to
the target and are used only to identify the exact factor in a smooth
probe; no reduction of the full target to smooth contact maps is made.

## RCR4 — What is special about the deficit-linked field

On a high contact region write u(t,x,c)=1-G_c(t,x). Then

    V=c-kappa u_c,          u_cc<=1/kappa,
    u_t+(c-kappa u_c)u_x >= D_eta^+(t,x)-B.           (RCR4.1)

The first two identities follow from the quadratic Moreau envelope.
The last is the SEB inequality at a smooth unique contact. Along a
backward actual-contact path, u grows by at most B minus the receiving
fiber deficit. This is more information than an arbitrary small
position drift, but the spatial flow divergence is

    b_x=kappa u_cx.

The available small height and the upper bound on u_cc do not alone
bound the integral of this mixed derivative. RCR3 identifies precisely
what a renewal proof must extract from the shared function u and the
inequality in RCR4.1. No such extraction is asserted here.

## Scope

RCR1–2 remove the stationary/time-only Cantor-fan obstruction after a
single random velocity switch. They supply a positive fixed-fraction
escape mechanism, rather than demanding full uniform integrability of
one fan. They do not prove that an actual state-dependent contact
renewal has a switch time independent of its branches, or that its
spatial-flow factor is bounded below. The existing CPO/SEB constructions
provide neither fact. The full rough-kernel Holder estimate remains
unresolved.
