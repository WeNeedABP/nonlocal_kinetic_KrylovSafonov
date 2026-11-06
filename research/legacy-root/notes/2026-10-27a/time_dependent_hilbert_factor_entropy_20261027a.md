# Arbitrarily time-dependent increment factors preserve the actual entropy bound

Date: 2026-10-27. Author: `/root/actual_evolution`.
Status: complete auxiliary extension of FRA/HFA; separate reconstruction
requested. This does not assume, or conclude, a uniform factor norm for all
increment-even kernels.

## THF1. Statement

Keep the actual-law existence, conservative process, stable normalization,
symmetric-truncation drift, and finite initial beta-moment hypotheses of FRA1
(`finite_rank_nonlocal_adjoint_entropy_20261027a.md`, frozen
`2f510031b18ab0f23d485fe1b806a6c45185c454`). Replace HFA1's factorization by

    k(t,z,w)=<b(t,z),c(t,w)>_H,
    ||b(t,z)||<=B,  ||c(t,w)||<=C,
    c(t,-w)=c(t,w),  lambda<=k<=Lambda,  R_H=BC.           (THF1.1)

Here z=(x,v), H is a real separable Hilbert space, and both factors are
strongly measurable. The increment factor c may change arbitrarily with
PHYSICAL TIME. It is independent of x,v, and of auxiliary smoothing time h.
No continuity, variation bound, number of switches, or time derivative of c
is assumed. Equalities for almost every w at every physical base suffice.

The conclusions of FRA7/HFA1 hold unchanged: the actual phase-spacetime
occupation has a density rho with a uniform `int rho log_+rho` bound,
depending only on `d,sigma,lambda,Lambda,R_H,T` and the stated initial
moment. Stopped occupation inherits the bound, and its physical-time-retaining
projection is uniformly integrable. The bound is independent of the dimension
of H and all time oscillations of either factor.

This extends the proof's scope from fixed increment shapes to uniformly
factorizable shapes at each physical time. It includes, for example,

    k(t,x,v,w)=a(t,x,v) kappa(t,w)

with bounded scalar factors and positive total stable bounds, even when the
radial shape kappa changes infinitely often in physical time and no fixed
family of increment shapes has a supplied summable norm.

## THF2. The exact flowed equation is pointwise in physical time

Use the same two-oblique probability convolution P_h from FRA3. Set

    p_h(t)=P_h rho_t,
    q_h(t)=P_h(b(t,.)rho_t),       B_h(t)=q_h(t)/p_h(t).

At each fixed t the map `w -> c(t,w)` is independent of the phase variable.
Its fixed-time increment operator therefore commutes with convolution in
(x,v). The same Fourier transport commutator as FRA3 gives

    (partial_t+v.grad_x)p_h
       =L_(<B_h(t,z),c(t,w)>-lambda/2)^*p_h
                    +(lambda/4)(L_(D_1(h))+L_(D_2(h)))p_h. (THF2.1)

This is an identity of distributions in physical time. No derivative of
c(t,w) appears: the original forward equation contains its instantaneous
jump generator, not a derivative of that generator. P_h is independent of
physical time, so taking the physical derivative of p_h introduces no such
term either. In particular the proof never differentiates q_h in t.

The posterior multiplier is still in [lambda,Lambda]. Its variation over
a physical velocity increment is bounded exactly by

    |<B_h(t,z+(0,w))-B_h(t,z),c(t,w)>|^2
          <=C^2 ||B_h(t,z+(0,w))-B_h(t,z)||_H^2.          (THF2.2)

HFA2's Hilbert small-leg comparison and absorption therefore apply with the
same choice of slope ratio, depending only on R_H and the stable parameters.

## THF3. The auxiliary label budget freezes physical time

For EACH fixed t, both p_h(t) and q_h(t) solve FRA3's same auxiliary equation
in h, because b(t,.)rho_t is frozen as its initial vector measure. Thus

    -partial_h int ||q_h(t)||_H^2/p_h(t)
        =sum_i a_i Q_(D_i(h))(p_h(t),B_h(t)),
    0<=int ||q_h(t)||_H^2/p_h(t)<=B^2.                  (THF3.1)

These identities do not require b or c to have any physical-time regularity.
The physical entropy inequality is then integrated over t and h exactly as
in FRA5. The adverse coefficient contribution has multiplier C^2, while the
nonnegative auxiliary potential has bound B^2, so its total payment is governed
by R_H^2. The physical initial/final entropy edges involve only p_h, not b or c.

For infinite-dimensional H, project the vector label onto increasing finite
orthogonal subspaces only in (THF3.1), and pass the nonnegative squared norms
and energies by monotone convergence. The actual elliptic multiplier in
(THF2.1) is never replaced by these projections, so its lower bound is retained.

## THF4. Low-density regularization does not require a fixed reference vector

A fixed coefficient vector, admissible simultaneously at every physical time,
need not exist. Here is the necessary repair to the reference regularization
in FRA6/HFA2. Let

    b_ref(t)=int b(t,z)rho_t(dz).                         (THF4.1)

This is a strongly measurable bounded vector with norm at most B. For almost
every w at every relevant t, Fubini and the actual-law representation imply

    lambda<=<b_ref(t),c(t,w)><=Lambda.                   (THF4.2)

For the same positive reference density g used in FRA6, regularize by

    p_bar=p_h+delta g,
    q_bar=q_h+delta b_ref(t)g.

The regularized vector posterior still has norm at most B, and its pairing
with c(t,w) remains elliptic. In the PHYSICAL equation only p_bar is
differentiated: the extra terms are delta times `Tg` and the fixed-time jump
operators with multiplier `<b_ref(t),c(t,w)>`, together with the oblique
reference terms. They have the same weighted L1 bounds as FRA6, uniformly in t.
No derivative of b_ref is taken or needed. In the AUXILIARY h equation, t and
b_ref(t) are frozen, so the vector perspective errors are O(delta), as before.

For completeness, the weighted convolution-kernel bounds used in FRA6 hold
uniformly after multiplying the jump measure by any even factor of bounded
absolute value, regardless of its physical-time dependence. In the Hilbert
form they follow from the Bochner bound `||c(t,w)||<=C` inside the centered
second-difference integral, followed by `||b||<=B`. Thus the flowed physical
right side has the same weighted L1 bound and admits the same characteristic
chain rule. The logarithmic reference errors remain
`O_(h_0)(delta(1+|log delta|))`. The endpoint and moment estimates are unchanged.

Sending delta to zero at fixed positive h_0, then h_0 to zero, proves the
entropy estimate and its occupation consequences exactly as in FRA6--FRA7.
The constant contains no time modulus of the factors.

## THF5. Boundary of the extension

The increment factor may depend on t because the auxiliary convolution acts
only in phase and the coefficient-label energy differentiates only h. Allowing
c to depend on x or v would destroy the commuting fixed-increment operator in
THF2.1 and is not covered. Allowing c to be reselected as a function of h would
invalidate THF3.1 and is not covered either.

HFA4's Walsh example can be made independent of t. It still forces unbounded
R_H at fixed ellipticity. Thus the extra uniform factor bound remains a genuine
restriction even after arbitrary physical-time dependence is allowed. The
classical Hölder closure for this enlarged class is recorded separately in
`hilbert_factorization_holder_corollary_20261027a.md`.
