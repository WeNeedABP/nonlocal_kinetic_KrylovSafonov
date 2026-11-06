# The un-killed characteristic entropy identity without a first velocity moment

Version CEA1, 2026-10-24. Written by `/root/theorem_interface`; complete auxiliary candidate, separate review pending. This supplies an explicit weak-to-characteristic justification of the un-killed SVE entropy rectangle for every `0<sigma<2`. It does not estimate its mixed flux for the unrestricted kernel class. Previously frozen SVE and GP proofs are not changed.

Use the Gaussian `S_h`, `M_h`, and `B_h` of GP1, and the Bessel probability density

    j_4(v)=(1+|v|) exp(-|v|)/4.

Their exact identities and normalizations are those in `smooth_velocity_entropy.md`, frozen `3253de03ad11673a6fbecbe7ab49e7a863259454`, and `gaussian_potential_entropy.md`, frozen `1250a73807037f7152c27bba472effe6ada60165`.

## CEA1 — Class and conclusion

Work in one spatial dimension. Let `0<sigma<2` and let `mu_t`, `0<=t<=T`, be the actual un-killed law of a globally defined kinetic process

    dX_t=V_t dt,

whose even increment coefficient is between `lambda` and `Lambda`, equals `lambda` below one positive velocity-increment cutoff, and is otherwise arbitrary Borel in time, position, velocity, and increment. The process is the full additive lambda-stable driver interlaced with the accepted finite residual proposals. The initial probability law is arbitrary and independent of its future driving noises. Neither its first moment nor the first moment of the stable velocity is assumed finite.

Put `p_h=S_h J_4 mu_t`, `0<h<=1`, and

    Psi(u)=(1+u) log(1+u),   H(p)=integral Psi(p),
    R_v=(1-partial_vv)^(-1).

Then, for every `0<epsilon<1`,

    integral_0^T H(p_epsilon(t)) dt
       <= C_(sigma,Lambda,c)(1+T)
          +4 integral_0^T integral_epsilon^1 integral
               partial_v R_v p_h * partial_x log(1+p_h) dz dh dt.
                                                               (CEA1.1)

All terms on each fixed positive auxiliary rectangle are well defined. The inequality is uniform in the cutoff, initial law, and full coefficient complexity. It is conditional only in the sense that the signed mixed flux remains on its right side. This note treats no killing or singular source measure.

## CEA2 — The smoothed equation has an L1 right side

Write `G_h=S_h J_4`, regarded as a probability convolution kernel on phase space. Since `|j_4''|<=j_4`,

    ||delta_w^2 G_h||_1
       <= min(w^2 ||partial_vv G_h||_1,4||G_h||_1)
       <= min(w^2,4).

For a probability measure `mu_t`, the smoothed original collision term is the L1 function

    C_h(t,z)=(1/2) integral mu_t(dy) integral
       k(t,y,w) delta_w^2 G_h(z-y) |w|^(-1-sigma) dw.

Consequently

    ||C_h(t)||_1 <= C_sigma Lambda.                    (CEA2.1)

This uses evenness at the original base `y`, not any symmetry between the two base points. The bound is uniform in `h`; the analogous L-infinity bound is finite for each fixed `h`. Tonelli also shows that the integral of `C_h` is zero.

The exact weak equation is

    T p_h = F_h,
    F_h=C_h+(M_h-c partial_vv)p_h
                    -4 partial_x partial_v R_v p_h,
    T=partial_t+v partial_x.                           (CEA2.2)

For each fixed `h>0`,

    ||F_h(t)||_1 <= C_(h,sigma,Lambda,c),               (CEA2.3)

uniformly in time and the prior. Indeed all Gaussian derivatives have finite L1 norms, `R_v` is a probability convolution, and `mu_t` has mass one. No factor of the original velocity appears in this bound.

Here is a direct distributional justification of the commutator, including the noncompact convolution. The actual forward equation follows from stopped Dynkin for compact smooth tests. Convolving such a test with `G_h` produces a smooth test whose derivatives decay at least exponentially in velocity and Gaussianly in position (with constants allowed to depend on `h` and the original test). In particular `v partial_x` of that convolved test is bounded and tends to zero at infinity. Compact cutoffs therefore approximate it in the norms needed by transport and the even collision operator: the latter is bounded by a constant times the supremum norm plus the supremum of its second velocity derivative. This passes the weak equation using only the mass of `mu_t`, without a first velocity moment.

The velocity moment of the convolution kernel is absolutely integrable with all derivatives needed here. For the Gaussian part, whose covariance is

    c [[h^3/6,-h^2/3],[-h^2/3,h]],

its velocity moment is `c h^2 partial_x S_h/3-c h partial_v S_h`. The Bessel part satisfies `v j_4=-4 partial_v R_v j_4`. Taking the spatial derivative of these kernel moments gives precisely `(M_h-c partial_vv)p_h-4 partial_x partial_v R_v p_h`. This verifies CEA2.2, including its signs, in distributions.

The phase density `p_h(t)` is continuous in L1 in physical time, after using the actual law's natural time representative. One way to see this is stochastic continuity of the actual process and continuity of translation in L1 for the fixed kernel `G_h`:

    ||p_h(t)-p_h(s)||_1
       <= E ||G_h(.-Z_t)-G_h(.-Z_s)||_1 -> 0.

The bound inside the expectation is at most two. Thus no moment assumption is hidden in this continuity assertion either.

## CEA3 — Weak transport becomes an L1 characteristic equation

On a fixed bounded physical interval define

    p_tilde(t,x,v)=p_h(t,x+t v,v),
    F_tilde(t,x,v)=F_h(t,x+t v,v).

The coordinate change has determinant one and is an L1 isometry. Testing CEA2.2 with a compact smooth test transported by this map is legitimate: on a bounded time interval the inverse image of a compact set in `(x,v)` is still compact. It gives

    partial_t p_tilde=F_tilde

in distributions. Because `F_tilde` is Bochner integrable in L1 by CEA2.3 and `p_tilde` has the initial L1 trace, this identity implies the L1 Duhamel formula

    p_tilde(t)=p_tilde(0)+integral_0^t F_tilde(r) dr.    (CEA3.1)

For example, subtract the right side and test against a countable dense set of compact test functions; its distributional time derivative is zero and its initial trace is zero. The L1-continuous representative then gives equality at every physical time. This is the step that replaces an unjustified integration of `v p_h` over the whole phase space.

Uniformly in physical time, `0<=p_h<=C_c h^(-2)`. On this bounded range `Psi` has bounded derivative and `Psi(0)=0`. The ordinary L1 Sobolev chain rule applied to CEA3.1 therefore gives

    d/dt H(p_h(t)) = integral Psi'(p_h) F_h             (CEA3.2)

for almost every physical time. Equivalently, the scalar chain rule can first be applied for almost every phase point to the characteristic absolutely continuous representative and then integrated; `|Psi'(p_tilde) F_tilde|` is integrable. The phase-space Jacobian is one, so the entropy in CEA3.2 is the original entropy. This proof does not require `v partial_x p_h` or `v p_h` separately to belong to L1.

## CEA4 — Entropy terms and the auxiliary rectangle

All integrations by parts below are justified at fixed positive `h` by the L1 kernel derivative bounds, boundedness of `Psi'(p_h)`, and Gaussian Fisher bounds. Ordinary phase-space cutoffs remove boundary terms; transport has already been handled by CEA3 and creates no additional boundary integral.

The original collision contribution is the SVE2 pairing. If

    Q_h=S_h J_4 log(1+p_h),

then `||partial_vv Q_h||_infinity<=2` and
`0<=Q_h<=log(1+C_c h^(-2))`. Its centered second differences give

    |integral log(1+p_h) C_h|
       <=C_(sigma,Lambda,c)(1+|log h|).                (CEA4.1)

The constant part of `Psi'` has zero collision contribution. The same is true for the Gaussian diffusion and Bessel mixed derivative terms. For

    E_D(p)=integral (grad p)^T D(grad p)/(1+p),

the entropy identity becomes

    d/dt H(p_h)+E_(M_h)(p_h)
      = integral log(1+p_h) C_h
        +c integral |partial_v p_h|^2/(1+p_h)
        +4 integral partial_v R_v p_h * partial_x log(1+p_h).
                                                               (CEA4.2)

Since `|partial_v p_h|<=p_h`, the positive vertical term is at most `c`. At fixed physical time the auxiliary flow satisfies `partial_h p_h=B_h p_h`, so

    partial_h H(p_h)=-E_(B_h)(p_h),  B_h<=M_h.

Thus the integral of the physical diffusion energy over `epsilon<h<1` is at least `H(p_epsilon)-H(p_1)`. The latter coarse entropy is uniformly bounded. The initial entropy obeys

    H(p_h(0))<=1+log(1+C_c h^(-2)),

which is integrable in `h` even for an arbitrary singular initial law. Integrate CEA4.2 in physical time and auxiliary time, retain the nonnegative terminal entropy, and use CEA4.1. This proves CEA1.1 for every `0<sigma<2`.

The actual lower ellipticity has only supplied the specified actual process; this entropy calculation itself uses its upper bound and increment evenness. The still unpaid mixed flux contains the spatial regularization problem. A separate, uniform estimate for that flux is necessary before any projected-occupation or Hölder conclusion is made.
