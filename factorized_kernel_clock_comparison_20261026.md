# A weak clock comparison with arbitrary velocity and radial reference dependence

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

The scalar clock comparison extends to K(x,v,v+w)=c(x)k(v,w), with an
arbitrary autonomous increment-even stable-like reference kernel k(v,w).
No radial or velocity regularity, and no BV norm of c, is used. The
conclusion is uniform TV continuity of spatial occupation averaged over
a physical interval, as initial position varies with common velocity.
It is still not a joint time-space comparison or the full target.

Complete inputs read: RTO `random_spatial_occupation_translation_20261026.md`,
frozen `443131e4a8be125956d5538e43d7340b05f17863`; WOC frozen
`66457ce963eabdf3dc7edf3a3b1ccd8a8001a0f7`; VS1--5, frozen
`59ae9843af5ab056e8dc9808e5e761868002d73b`; and SVB1--3 frozen
`151c350cd656a8dbadee88bc50f1bc9d625b7c50`.

## FKC1. An existing autonomous reference velocity law

Let V_s be an existing nonexplosive scalar Markov velocity process with
autonomous generator

    L_k phi(v)=PV integral [phi(v+w)-phi(v)] k(v,w)dw,

where k(v,w)=k(v,-w) and lambda|w|^(-1-sigma)<=k(v,w)<=
Lambda|w|^(-1-sigma), 0<sigma<2. Its compensated drift is zero under
symmetric truncation and it has no continuous martingale part. Start
at |v_*|<=R_0. This is a conditional actual-law statement: existence
for a raw rough kernel is not manufactured here. It applies to any
available actual reference law satisfying these hypotheses.

For Y_s=y_*+integral_0^s V_rdr, let eta_s be its spatial occupation.
Let kappa>0 be the full-class velocity-slab exponent from VS/SVB. Then
for each finite operational horizon S,

    E sup_(s<=S)||tau_Delta eta_s-eta_s||_TV
                        <=C_S |Delta|^theta,
    theta=kappa/(2kappa+kappa/sigma+2+sigma)>0,     (FKC1.1)

for |Delta|<=1. Constants depend only on the displayed structural data
and R_0; they do not depend on regularity of k in v or w.

To verify the localization, stop when |V| first exceeds R>=2(R_0+1).
The original large-jump count and small-jump martingale maximal inequality
give P(stop<=S)<=C S R^(-sigma). Indeed split at jump size R/4; the
large-jump probability is bounded by C S R^(-sigma), and the retained
martingale bracket is at most C S R^(2-sigma), giving the same estimate
by Doob. Before this stop, the spatial range has length at most 2SR.
RTO's strip-martingale proof and the VS slab bound therefore give

    C_S[epsilon^kappa+|Delta|epsilon^(-1-sigma)
        +sqrt(R|Delta|)epsilon^(-1-sigma/2)+R^(-sigma)].

Set D=2kappa+kappa/sigma+2+sigma, epsilon=|Delta|^(1/D), and
R=C_(R_0)|Delta|^(-kappa/(sigma D)). The first, third and fourth terms
are |Delta|^theta; the second has a strictly larger exponent. This
proves FKC1.1. In particular, for ANY bounded Borel b,

    E sup_(s<=S)|integral_0^s[b(Y_r+Delta)-b(Y_r)]dr|
                          <=C_S||b||_infinity |Delta|^theta. (FKC1.2)

## FKC2. A measurable spatial clock factor

Let c:R->(0,infinity) be Borel with fixed bounds 0<c_min<=c<=c_max.
Define

    phi(x)=integral_0^x c(z)dz,
    g(y)=1/c(phi^(-1)(y)).

For two initial positions x_i and the SAME reference velocity path V,
put y_i=phi(x_i), Y_s^i=y_i+integral_0^s V_rdr and

    t_i(s)=integral_0^s g(Y_r^i)dr,
    tau_i=t_i^(-1),
    X_t^i=phi^(-1)(Y_(tau_i(t))^i),
    W_t^i=V_(tau_i(t)).

Then X'=W and the physical velocity compensator is exactly

    c(X_t) k(W_t,w)dw dt.                          (FKC2.1)

This follows from dt/ds=g(Y_s) and the usual state-dependent time-change
of the existing reference process, in EACH coordinate's own time-changed
filtration. A joint physical filtration observing both paths may reveal
operational future of the slower clock through the faster one. No
joint-filtration martingale or compensator assertion is needed for the
pathwise occupation comparison below. The coefficient is autonomous in the
reference velocity variable; introducing a physical-time-dependent k
would not leave the two paths on one common reference dynamics.

For measurable c the coordinate chain rule is justified by RTO's
spatial occupation absolute continuity. A fixed null set where phi or
its inverse lacks its a.e. derivative receives zero reference occupation
almost surely on every finite interval. Bi-Lipschitz changes of variable
preserve null sets. Thus the displayed construction has the claimed
generator in its actual martingale sense, independent of representatives
on those null sets.

The original kernel c(x)k(v,w) is increment-even and satisfies stable
bounds c_min lambda and c_max Lambda. Its radial shape may depend
arbitrarily on v and w. Only its spatial dependence is factorized.

## FKC3. The clock and observable comparisons

The operational paths differ by the constant
Delta=phi(x_1)-phi(x_0), with |Delta|<=c_max|x_1-x_0|. On a physical
horizon [0,T], both inverse clocks lie in [0,c_max T]. Apply FKC1.2
to the arbitrary bounded clock speed g and use t_i'>=1/c_max. This gives

    E sup_(t<=T)|tau_1(t)-tau_0(t)|<=C_T |Delta|^theta. (FKC3.1)

For a bounded Borel spatial test beta set
b(y)=beta(phi^(-1)(y))g(y). For every finite INTERVAL I=[t_0,t_1]
contained in [0,T],

    integral_I beta(X_t^i)dt
       =integral_(tau_i(t_0))^(tau_i(t_1)) b(Y_s^i)ds.

The difference on a common random operational interval is bounded by
twice the supremum of the signed primitive in FKC1.2. Its two endpoint
errors are bounded by ||b||_infinity times the inverse-clock errors.
Therefore

    E |integral_I[beta(X_t^1)-beta(X_t^0)]dt|
                      <=C_T||beta||_infinity |x_1-x_0|^theta. (FKC3.2)

In fact the measure comparison can be made BEFORE expectation. At a
common operational interval, multiply the difference of the two
translated random occupation measures by the SAME bounded function g,
then push forward by the SAME map phi^(-1). Multiplication costs at most
||g||_infinity and pushforward contracts total variation. An arbitrary
random operational interval is the difference of two cumulative
occupations, so RTO's expected supremum controls it. The endpoint masses
are bounded by the same inverse-clock errors. Thus

    E ||integral_I delta_(X_t^1)dt-integral_I delta_(X_t^0)dt||_TV
                              <=C_T |x_1-x_0|^theta.        (FKC3.3a)

This stronger assertion permits a random spatial test selected after
seeing the two paths, provided its sup norm is bounded. It still does
not permit a time-dependent test. Taking expectations gives in particular

    ||integral_I Law(X_t^1)dt-integral_I Law(X_t^0)dt||_TV
                              <=C_T |x_1-x_0|^theta.        (FKC3.3)

The trivial 2T bound handles larger initial separations. A same-sign
semigroup gap of size at least kappa_gap for one fixed spatial test
cannot persist on an interval longer than
C kappa_gap^(-1)|x_1-x_0|^theta. This is an actual physical-duration
payment for the factorized reference-field mechanism.

## FKC4. Exact limitation

FKC permits arbitrary radius and velocity dependence in ONE common
autonomous reference kernel, so the argument is not restricted to a
Gaussian scale coefficient or an additive stable reference. It still
requires K(x,v,w)=c(x)k(v,w). General spatially varying radial shapes,
general time dependence, and different initial velocities are not
covered by the common-translation coupling.

The output measure averages physical time BEFORE taking total variation.
It does not estimate the joint (t,X_t) occupation, does not allow an
arbitrary Borel time selector, and does not compare a time-dependent
solution label at mismatched clocks. Those are precisely the obstacles
to inserting this subclass result directly into LCO/OCS or FCE.
