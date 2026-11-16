# A product-energy label has critical reference scaling

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **PEL26**, version 1.
Status: complete linear-map calibration; independent audit requested.
This is NOT a native harmonic counterexample. Its stationary parent has
the upper-activity property but no positive lower jump activity.

Root suggested paying one physical mark factor by source jump energy.
That is a useful possible interface, but total product-source energy
alone does not furnish an extra positive spatial Sobolev gain. The
following full-tail scaling test makes the missing premise precise.

## 1. Fixed source, full bilinear forcing and energy

Fix 0<sigma<2, a0>0 and a finite horizon H. Let eta be a fixed
bounded continuous Student probability with eta(0)>0. Use the
stationary parent X_s=V_s=0. It satisfies ACP's upper-activity
hypothesis with zero activity, but not a stable lower bound.

Choose a nonzero nonnegative even phi in C_c^infinity, and put
psi=phi*phi, rescaled so that 0<=psi<=1. Then psi is smooth,
compactly supported and nonnegative, while
psihat=|phihat|^2 times a positive constant is nonnegative and
strictly positive near zero.

For 0<r<1 let

    U_r(v)=A_r psi(v/r),       0<A_r<=1.

Define the signed velocity forcing C_r at spatial position zero by

    <C_r,varphi>
       =int dv eta(v)int nu_sigma(dw)
          [U_r(v+w)-U_r(v)]
                         [varphi(0,v+w)-varphi(0,v)].    (PEL1)

The normalized physical stable measure is COMPLETE. Both differences
are retained, so the integral is absolutely convergent for smooth
bounded tests with bounded derivatives. This is a bilinear jump
energy forcing, not the original even coefficient-label map of ACP.

The source energy per unit time is

    E_r=int eta(v)int |U_r(v+w)-U_r(v)|^2 nu_sigma(dw)dv.
                                                           (PEL2)

After v=r z and w=r z', homogeneity gives

    E_r=A_r^2 r^(1-sigma)
         int eta(rz)|psi(z+z')-psi(z)|^2 nu_sigma(dz')dz.

The integral tends to
eta(0) int |Delta psi|^2 nu_sigma(dz')dz, a finite positive number.
For domination, use the compact smooth psi and
int |Delta_z' psi|^2 dz<=C min(|z'|^2,1).
Consequently

    c A_r^2 r^(1-sigma)<=E_r<=C A_r^2 r^(1-sigma)
                                                          (PEL3)

for all sufficiently small r.

## 2. Exact constant-reference output and its kinetic scaling

Let S_h be the same full constant kinetic stable reference as ACP.
Use the time-independent forcing C_r on 0<s<H and set

    F_r(t)=proj_x int_0^t S_(t-s)^* C_r ds.              (PEL4)

At spatial frequency k and age h, the exact Fourier numerator is

    B_r(hk)
      =int eta(v)int [U_r(v+w)-U_r(v)]
          exp(-ihkv)[exp(-ihkw)-1]nu_sigma(dw)dv.

Put

    k=r^(-1-sigma)kappa,      h=r^sigma tau.

Then

    B_r(hk)=A_r r^(1-sigma) Bcal_r(tau kappa),

    Bcal_r(zeta)=int eta(rz)int [psi(z+z')-psi(z)]
               exp(-i zeta z)[exp(-i zeta z')-1]
                                           nu_sigma(dz')dz.   (PEL5)

At every fixed zeta,

    Bcal_r(zeta)->2 eta(0)|zeta|^sigma psihat(zeta).       (PEL6)

This is the symmetric Dirichlet identity:
int Delta psi Delta exp(-i zeta z)
=-2 int psi L_0 exp(-i zeta z)
=2|zeta|^sigma psihat(zeta).

The passage is dominated. Indeed
int |Delta_z' psi| dz<=C min(|z'|,1), while
|exp(-i zeta z')-1|<=min(|zeta||z'|,2).
The small-mark product is O(|z'|^2), and the whole large tail
is integrable. For all r the resulting bound is at most
C(1+|zeta|), sufficient for the damped age integral below.

The reference damping becomes exactly

    exp[-a0 |kappa|^sigma tau^(1+sigma)/(1+sigma)].

Since dh=r^sigma d tau, PEL4 yields

    Fhat_r(t,r^(-1-sigma)kappa)/(A_r r)
      =int_0^(t/r^sigma)
          exp[-a0 |kappa|^sigma tau^(1+sigma)/(1+sigma)]
                                      Bcal_r(tau kappa)d tau.  (PEL7)

For any fixed 0<t_0<H, dominated convergence in (tau,kappa,t)
on kappa in [1,2], t in [t_0,H] gives convergence in L2 of
the right side to

    H(kappa)=2 eta(0)int_0^infinity
          exp[-a0 |kappa|^sigma tau^(1+sigma)/(1+sigma)]
                     |tau kappa|^sigma psihat(tau kappa)d tau.
                                                           (PEL8)

This function is strictly positive on [1,2]. For a uniform
lower bound, restrict tau to one fixed small positive interval
where psihat(tau kappa) is uniformly positive for every
kappa in [1,2]. The full integral is nonnegative.

Thus the output has the lower bound

    int_(t_0)^H dt int_1^2
      |Fhat_r(t,r^(-1-sigma)kappa)|^2 d kappa
                                 >=c A_r^2 r^2.            (PEL9)

No pointwise sign of the finite-r Student numerator is needed:
L2 convergence to the strictly positive limiting profile suffices.

## 3. Total energy is critical, not a positive-gain norm

The frequency block in PEL9 has size N_r=r^(-1-sigma).
Changing variables dk=r^(-1-sigma)d kappa gives

    ||P_(N_r) F_r||_(L2_(t,x))
          >=c A_r r^((1-sigma)/2)
          >=c' sqrt(E_r).                              (PEL10)

The total source energy on [0,H] is H E_r, so its fixed horizon
factor does not alter the conclusion. In particular, for every
alpha>0,

    ||P_(N_r) F_r||_2/[sqrt(E_r) N_r^(-alpha)]
                                                     ->infinity. (PEL11)

Therefore an estimate with a positive block gain multiplied ONLY
by the square root of total product-source energy cannot hold in
this wider upper-activity linear-map class.

For sigma>1, choose A_r=r^((sigma-1)/2). Then E_r stays between
two fixed positive constants while ||U_r||_infinity tends to zero,
and PEL10 stays bounded below. At sigma=1 choose fixed A_r.
For sigma<1 one may also choose fixed A_r; E_r and the output
both tend to zero at the same square-root rate, still violating
every proposed extra positive power in PEL11.

This does not preclude bounds involving BOTH a stronger
velocity-fiber energy envelope and a bounded amplitude, a
different energy exponent, or a genuine harmonic chronological
cancellation. Those are additional hypotheses or conclusions.

## 4. Exact relation to the native task

The source velocity is product and smooth; all physical tails
are present, and the reference propagation is exact.
Nevertheless U_r is not asserted harmonic for the native row,
there is no native two-color fixed-horizon construction, and
the stationary parent lacks the target's positive lower
activity. The test is consequently not a counterexample to
a more restrictive actual-parent/native theorem.

Its implication for the proposed half-mark Cauchy argument is
limited and precise: paying int|Delta U|^2 nu by a single total
source-energy number does not automatically preserve the
near-cone product-mass factor used in ACP. In an L2-only estimate,
concentration in a velocity interval of width r costs its
inverse Jacobian; PEL3--10 realize the resulting critical scale.

The native counted future bracket is also not, by itself,
a bound on this instantaneous product-source energy. The
actual receiving trace and old-prior chronology would still
have to be identified before using such an interface.

## Provenance

- ACP26 v1, f0afb7629eabfd7e0014ac1c54461452e41fb347:
  actual-parent full-product reference estimate, whose near cone
  uses the bounded product receiver and label.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  NLA18--22: actual/count-weighted future bracket and the
  explicit warning about instantaneous receiving work.
- FBC, f365163bbcd0e11eee275c8eab692cdbf229a6d2:
  distinct old-prior and true receiving-prior terms.

Root proposed the energy-labelled variant after the actual
parent-clock estimate. The full-tail scaling calibration above
tests precisely the total-energy-only form, not every possible
native use of the bilinear forcing.
