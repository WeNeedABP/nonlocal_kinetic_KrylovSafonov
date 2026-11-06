# Continuous-label spatial flux for position-independent kernels

Version CLS1, 2026-10-24. Written corollary of the reviewed spatial Fisher
estimate; separate review pending. The coefficient is independent of x.
This additional hypothesis is essential to the available proof. No
unrestricted-kernel conclusion is asserted.

Dependencies: FLS1--FLS4 in `finite_label_spatial_gain.md`, frozen blob
`878f9c833ae51078c0323d983532a1ac859bdb07`, reviewed with NO_GAP_FOUND in
`finite_label_spatial_gain_audit.md`, blob
`fc9b93269d56857693e65bbe458459e3d660753f`.

## CLS1 — Statement for an arbitrary independent continuous label

Use the actual un-killed x-independent cutoff laws mu_t from FLS1, with
d=1 and 1<sigma<2, and any initial probability law. Let eta be independent
of that process, with an arbitrary probability distribution J satisfying

    E eta=0,  E eta^2=m<infinity.

The distribution need not have a density. Add eta to the velocity and
then add the independent GP Gaussian S_h. Let p_h(t,z) be the resulting
observation density, and let

    q_h(t,z)=p_h(t,z)E[eta | observed state=z].

Then the following absolute bounds, including absolute value inside the
phase integral, hold:

    integral_0^infinity integral_0^1 integral
         |q_h partial_x p_h|/p_h dz dh dt <=C sqrt(m),  (CLS1.1)

    integral_0^infinity integral_0^1 integral
         |q_h partial_x p_h|/(1+p_h) dz dh dt
                                                    <=C sqrt(m). (CLS1.2)

The constant depends only on sigma,lambda,Lambda,c. It is independent of
the microscopic cutoff, coefficient complexity, initial law, label law
and label variance m. Restricting physical time to any finite interval
preserves the same upper bound. When m=0 the statements are immediate.

## CLS2 — Proof

Conditional Jensen gives the prior-uniform posterior moment estimate

    integral q_h^2/p_h <=E eta^2=m.                     (CLS2.1)

Convolution of the actual joint law with any independent velocity law
preserves the total-variation bound on its third spatial derivative.
Thus the FLS4 nonnegative Fisher interpolation lemma and Gaussian Fisher
contraction give

    sqrt(F_x(p_h(t)))
       <=C min(t^(-1-1/sigma),h^(-3/2)).                (CLS2.2)

This use of FLS4 does not require J to have a smooth density or any
higher moment. The additional S_h convolution supplies the smooth,
strictly positive density to which the Fisher calculation is applied.

Cauchy--Schwarz in the phase variables now gives

    integral |q_h partial_x p_h|/p_h
       <=sqrt(integral q_h^2/p_h) sqrt(F_x(p_h))
       <=C sqrt(m) min(t^(-1-1/sigma),h^(-3/2)).         (CLS2.3)

The same estimate applies to the denominator 1+p_h, since

    integral p_h |partial_x p_h|^2/(1+p_h)^2
       <=integral |partial_x p_h|^2/p_h.

For each h in(0,1), split physical time at
t_x=h^(3sigma/(2sigma+2)). Direct integration yields

    integral_0^infinity min(t^(-1-1/sigma),h^(-3/2))dt
       <=C h^(-3/(2sigma+2)).                          (CLS2.4)

The last power is integrable in h because sigma>1 (indeed the numerical
condition for this final integral alone would be sigma>1/2). This proves
both claims. The proof of the actual spatial derivative estimate still
uses sigma>1, through a velocity-excursion moment of order strictly
between one and sigma; no extension to smaller sigma is claimed here.

## CLS3 — Exact Bessel specialization and scope

For the Bessel probability kernel J_m with multiplier
(1+zeta^2)^(-m/2), eta has mean zero and variance m. Its Stein identity
gives

    q_h=-m partial_v(1-partial_vv)^(-1)p_h.

Consequently CLS1.2 controls, even in absolute value before integrating
phase space, the GP mixed entropy flux

    m partial_v(1-partial_vv)^(-1)p_h
                              *partial_x log(1+p_h).

CLS1.1 similarly controls the ordinary-entropy version. This is a direct
continuous-label estimate; it does not sum binary-label identities and
therefore introduces no omitted cross-covariances between latent bits.

The result is for actual globally defined un-killed laws with x-independent
kernels. The proof makes no assertion for the law killed at a spatial or
velocity boundary: differentiating that killed law in x would introduce
a boundary dependence absent from FLS. It also makes no assertion that
mere stochastic domination of killed by un-killed measures preserves
these nonlinear flux integrals. If global projected occupation is first
deduced by another argument, stopped occupation can of course be bounded
by it, but that separate inference is not needed or claimed here.

For the unrestricted target, x-dependent coefficients invalidate the
SHF Fourier closure underlying CLS2.2. The full mixed-flux problem remains
open outside the stated position-independent subclass.
