# Critical two-copy entropy for the actual common-clock law

Date: 2026-10-25. Author: `/root/signed_transport`; Gaussian comparison
independently reconstructed by `/root/rank_spread`.
Status: auxiliary extension, author checked; separate review requested.
The signed physical transport remains open.

## CPC1. The simultaneous difference jump is itself stable comparable

Use the actual common-subordinator construction LTB in
`linear_tail_baseline_bridge_20261025b.md`, including its fixed
linear small-q baseline. At a common clock event of size q, two conditionally
independent copies receive increments

    Z_i=T_i(sqrt(q)G_i), i=1,2,

where G_1,G_2 are independent standard real Gaussians and each current map
T_i is odd, increasing, absolutely continuous, with l<=T_i'<=L almost
everywhere. The maps may depend on q, their current source state and past.
The bounds remain uniform. Positions do not jump.

Let G_b denote the centered Gaussian density of variance b. The density
p_i of Z_i is

    p_i(z)=G_q(T_i^(-1)(z))/T_i'(T_i^(-1)(z)),

almost everywhere, and therefore

    (l/L) G_(l^2 q)(z)<=p_i(z)<=(L/l)G_(L^2 q)(z).  (CPC1.1)

Indeed |z|/L<=|T_i^(-1)(z)|<=|z|/l and the Jacobian is between l and L.
Oddness makes p_i even. Convolution gives the difference increment
Z_1-Z_2 an even density k_q satisfying

    (l/L)^2 G_(2l^2 q)<=k_q<=(L/l)^2G_(2L^2 q).    (CPC1.2)

Normalize the stable clock intensity nu(dq)=c_sigma q^(-1-sigma/2)dq so
that its mixture of G_q is |z|^(-1-sigma)dz. Mixing CPC1.2 then gives

    lambda_pair |z|^(-1-sigma)<=K_pair(z)
                      <=Lambda_pair |z|^(-1-sigma), (CPC1.3)
    lambda_pair=(l/L)^2 (sqrt(2)l)^sigma,
    Lambda_pair=(L/l)^2 (sqrt(2)L)^sigma.

This is a pointwise generator statement for the simultaneous difference
jump, not a claim that the joint two-copy generator has only single-coordinate
jumps. No such claim is needed for a test depending only on V_1-V_2.
The independent Gaussian marks are essential; correlated marks could cancel
the difference and do not satisfy this calculation.

## CPC2. The CPL logarithmic collision source survives common events

Use H_e and Phi_e from `critical_pair_log_entropy_20261025b.md`. Conditional
on the common clock path before the event, let f(x,dv) be the common
one-copy phase law. At the event its velocity law is updated by P_q, and
the entropy is evaluated on the updated law, rather than merely taking
its first variation. Since the two copies have independent Gaussian marks
conditional on q,

    Phi_e(P_q f)-Phi_e(f)
       =m E_(pi tensor pi) E_[G_1,G_2]
           [H_e(V_1-V_2+Z_1-Z_2)-H_e(V_1-V_2)].    (CPC2.1)

Collisions preserve the conditional spatial mass m. Integrate q against
the actual clock intensity and apply CPC1.3 and CPL3:

    clock collision drift of Phi_e
       <=-c lambda_pair m E log_+(1/(e+|V_1-V_2|))+C m. (CPC2.2)

If a positive spatial convolution is used first, condition independently
on the two source positions when drawing the two copies. CPC1.1 holds
uniformly for every such source map, so its positive mixtures satisfy
the same estimate. No commutation of a raw coefficient through a convolution
is assumed.

## CPC3. Bounded common-clock killing and pressure

The clean reference law is BCK's process in
`bounded_clock_killing_20261025b.md`, killed at the first common q>1
event. This event is measurable with respect to the common clock, so the
conditional iid interpretation is retained exactly. Its finite killing
rate and the removed-q>1 collision change CPC2.2 by at most C m, uniformly
in e, because 0<=Phi_e<=m/sigma and a conditional full velocity update also
preserves mass and obeys this bound. An infinitesimal independent-particle
killing formula is not substituted for this common finite event.

BCK's conditional pair pressure budget applies: the two retained increments
are conditionally independent and symmetric given q and the source state,
so their difference has mean zero. The actual linear velocity-pair test
therefore retains its zero collision drift. Finite retained-clock expectation
and the uniform Lipschitz map bound supply the required second moments.

Combining that pressure budget with CPC2.2 and CPL5 shows the following
precise conditional implication: a uniform upper bound for the expected
signed physical transport of the conditional-law Phi_e, uniform in e and
the spatial smoothing scale, implies a uniform conditional-clock averaged
spatial LlogL bound. Convexity of m log(1+m) then bounds the averaged physical
spatial law as well. BCK's common-large-clock renewal would restore the full
comparison law.

The needed signed transport bound is not supplied here. It must include
the same bounded starting velocities, initial time offsets, horizons and
actual cutoff families as the occupation bridge. This note simplifies the
collision side of the common-clock route to two copies; it does not close
that route or resolve the target.
