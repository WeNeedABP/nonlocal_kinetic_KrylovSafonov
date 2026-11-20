# An all-order Bessel matrix potential and its exact scale flow

Date: 2026-11-19. Author: /root/regularisation_challenge.
Status: auxiliary extension and exact identities; self-reconstructed, independent audit pending.
No unrestricted Hölder theorem or projected occupation estimate is claimed.

## 1. Relation to the saved investigation

This note combines, rather than replaces, two previously established mechanisms:

- PMP, research/2026-10-30-second-window/clock_exact_positive_matrix_potential.md,
  blob acee395e411e60a62718f520ee30ed6fba4bf6bd; matching audit
  bridge_audit_positive_matrix_potential.md, blob
  67ae95dbd4d8a7ecded1efb551f3891bc588ea97.
- BP, research/legacy-root/notes/undated/bessel_potential_bridge.md,
  final blob ec1a7315d199f68aac831d57d81caf6d6eebdcc7; matching audit
  bessel_potential_audit.md, blob da6402670b536ada0853b09dd0af48b334193ce1.

PMP gives an all-dimensional, all-order positive finite matrix potential.
BP gives an exact Bessel transport commutator in d=1 and sigma>1.
The extension below supplies one exact Bessel observation for EVERY
d>=1 and 0<sigma<2, with a finite signed original-law remainder.
It does not remove the original/observed mass mismatch.

The load-bearing Stein identity was also read and reconstructed from SDK,
clock_bounded_stein_dilation_kernel.md, blob
793d9e87978f113b1b146d3c265e72f5d867919b, and its matching audit
bridge_audit_bounded_stein_kernel.md, blob
192eabd7d1e1e48e5b386a8c8e237c979fb6e82b. The construction below needs only
SDK's kernel identity, not any claimed stochastic bridge realization.

## 2. Parameters and the modified Gaussian mixture

Write sigma=2s, a=sigma/2 in (0,1), and b=1-a in (0,1).
Let G_Q be the centered Gaussian density of covariance Q I_d, with
Fourier transform exp(-Q|eta|^2/2). Choose c=c(d,sigma)>0 so that

    |w|^(-d-sigma) = c integral_0^infinity Q^(-1-a) G_Q(w) dQ.       (B1)

Fix m>0 and set

    q_m(Q)=exp(-mQ)(1+mQ/a).                                     (B2)

This weight is positive. It is not bounded by one, so its complement
must not be called a positive jump channel. Nevertheless,

    B_a := integral_0^infinity
       |1-exp(-u)(1+u/a)| u^(-1-a) du < infinity.                  (B3)

Near zero the numerator is O_a(u); at infinity it is bounded.
Consequently the signed remainder kernel

    R_(k,m)(w)
      = c k(w) integral_0^infinity
           Q^(-1-a)(1-q_m(Q)) G_Q(w)dQ                            (B4)

satisfies, for every measurable even lambda<=k<=Lambda,

    integral |R_(k,m)(w)|dw <= Lambda c m^a B_a.                   (B5)

This bound follows by Tonelli on the absolute mixture, before any
cancellation in w. The remainder is an even finite signed kernel.
Its backward action is the ordinary finite integral
integral [phi(v+w)-phi(v)]R_(k,m)(w)dw.

For the unweighted mixture alone there is a useful exact cancellation:

    integral_0^infinity
       [1-exp(-u)(1+u/a)] u^(-1-a)du = 0.                         (B6)

Indeed integration by parts gives
integral (1-exp(-u))u^(-1-a)du=Gamma(1-a)/a, equal to the
subtracted integral. Equation (B6) does not imply zero total remainder
rate after multiplication by an arbitrary departure-dependent k(w).

## 3. A common Bessel scalar potential

For each frozen row and variance Q use precisely SDK's normalized tilt

    p_(k,Q)(z)=k(sqrt(Q)z)G_1(z)/a_k(Q),
    a_k(Q)=integral k(w)G_Q(w)dw.

Fix SDK's choices uniformly over the structural tilt interval.
Its even symmetric Stein matrix tau_(k,Q) has

    ell I <= tau_(k,Q) <= L I,

where ell,L depend only on d,lambda,Lambda, and

    div(tau p)=-z p.

Define

    J_m(w)=c integral_0^infinity Q^(-a)q_m(Q)
                        integral_0^1 G_(Qu)(w)du dQ,             (B7)

    N_(k,m)(w)=c integral_0^infinity Q^(-a)q_m(Q)
      integral_0^1 tau_(k,Q)(w/sqrt(Qu))
                    k(w/sqrt(u))G_(Qu)(w)du dQ.                 (B8)

The scalar kernel is explicitly

    J_m(w)=(c/a) integral_0^infinity r^(-a)exp(-mr)G_r(w)dr.       (B9)

To check (B9), put r=Qu in (B7), and use

    integral_r^infinity Q^(-1-a)exp(-mQ)(1+mQ/a)dQ
                     = r^(-a)exp(-mr)/a.

Its mass and normalized Fourier multiplier are

    Z_m = (c/a)Gamma(b)m^(-b),
    Psi_m=J_m/Z_m,
    Psi_m_hat(eta)=(1+|eta|^2/(2m))^(-b).                       (B10)

Thus Psi_m is a probability Bessel convolution of order 2-sigma.
It has a positive density, finite moments of every order, and covariance
(b/m)I_d. No restriction d+sigma>2 is needed.

Positivity under the common mixture gives

    lambda ell J_m I <= N_(k,m) <= Lambda L J_m I.               (B11)

The bound is receiving-kernel domination with the row frozen at its
original departure. It is not source-receiver symmetry.

## 4. Exact original generator and forward equation

SDK's weak dilation identity at Q is

    integral phi(v+w)k(w)G_Q(w)dw - a_k(Q)phi(v)
       = (Q/2) integral_0^1 integral
           tau_(k,Q)(w/sqrt(Qu)):D_v^2phi(v+w)
                         k(w/sqrt(u))G_(Qu)(w)dw du.

Multiply by c Q^(-1-a)q_m(Q), and integrate Q.
Bounded Hessian and finite integral Q^(-a)q_m(Q) justify Fubini.
Adding the finite signed complement (B4) gives

    L_k phi(v)
       = (1/2) integral N_(k,m)(w):D_v^2phi(v+w)dw
                           + R_(k,m)phi(v).                    (B12)

This is the original full generator, not a change of physical row.

Let mu be a finite nonnegative actual kinetic population. Histories
can be retained and averaged only at their actual sending phase.
Put g=Psi_m *_v mu. Disintegrating over (t,x), (B11) supplies a
measurable symmetric matrix A with

    lambda ell I <= A <= Lambda L I

and the exact equation

    T mu = (Z_m/2) div_v div_v(A g) + S_m,                       (B13)
    T=partial_t+v.grad_x.

Here S_m is the original source, all true exit/terminal measures, and
the signed finite remainder R^*mu. On any physical time interval I,

    ||R^*mu||_TV(I x phase)
       <=2 Lambda c m^a B_a integral_I mass(mu_t)dt.             (B14)

This estimate has no original velocity moment requirement.
It comes from gain plus loss, not a claim that the remainder is Markov.
Any killing or actual boundary trace already present in the forward
equation remains part of S_m.

## 5. Exact Bessel transport term in all dimensions

Let P_m=(1-Delta_v/(2m))^(-1), a positive probability convolution.
Fourier differentiation of (B10) gives

    F:= (z Psi_m(z))*_v mu = -(b/m) grad_v P_m g.                (B15)

Therefore

    T g = (Z_m/2) div_v div_v Psi_m(A g)
              -(b/m) grad_x.grad_v P_m g + Psi_m S_m.          (B16)

Equivalently, the conjugated transport is

    Psi_m T Psi_m^(-1)
       = T+(b/m)grad_x.grad_v P_m.                              (B17)

Equations (B15)-(B17) are weak identities; they require only moments
of the added Bessel noise, not moments of mu. One may first test
compactly supported smooth functions and use the exponentially decaying
Bessel kernels, or use the posterior-noise formula directly.

For every probability smoothing S on the observed variables,

    integral |S F|^2/(S g) <= (db/m) mass(mu).                   (B18)

This is conditional Jensen applied to the added noise. Quotients are
interpreted relative to the base projection if that projection is
singular; no spatial density is assumed.

The mixed term in (B16) is deterministic and linear in g.
It is nevertheless of the same kinetic high-frequency order as
diffusion. It cannot be dropped or called a bounded lower-order drift.

## 6. An exact Markov scale flow, with its limited use

For this section only, hold the original measure mu FIXED and write
r=1/m. Set

    g_r=(1-r Delta_v/2)^(-b)mu,
    P_r=(1-r Delta_v/2)^(-1).

Differentiation of the Fourier multiplier gives the exact equation

    partial_r g_r=(b/r)(P_r g_r-g_r).                            (B19)

The auxiliary scale generator is a positive convolution-jump generator,
of finite rate b/r on every interval separated from r=0.
If z_r=(1-r Delta_v/2)^(-b)nu for a fixed signed nu with |nu|<=M mu,
both g_r and z_r solve the SAME equation. With theta_r=z_r/g_r,

    d/dr integral z_r^2/g_r
      = -(b/r) integral integral
            g_r(v) P_r(dw) |theta_r(v+w)-theta_r(v)|^2 dv.      (B20)

To verify (B20), differentiate the perspective z^2/g, write each
convolution gain at its original sender, and use the identity

    2 theta_receiver theta_sender
      -theta_receiver^2-theta_sender^2
      =-|theta_receiver-theta_sender|^2.

The integral of the omitted mass term vanishes by conservation.
Finite cutoffs and approximation justify the displayed formula, and
the integrated right side is bounded by M^2 mass(mu).

This finite two-solution dissipation is a possible auxiliary tool.
It does NOT make A=A_r from (B13) a passive fixed label under (B19):
the Stein-mixture numerator itself varies with r. It also provides
velocity regularisation only. A kinetic extension must preserve the
true mixed transport term and the r-dependent numerator/source costs.

## 7. Exact connection to the target and what remains open

If mu has velocity support in a fixed bounded set U and B is a set of
original (t,x) variables, then for every R0>0,

    P(|Z|<=R0) mu(B x U)
       <=g(B x (U+B_(R0))),      Z distributed as Psi_m.         (B21)

Thus joint integrability of g on fixed enlarged velocity strips would
give the required original spatial occupation modulus. It would not
assert the false universal phase integrability of mu.

The unresolved obligation is an estimate on solutions of (B13) or
(B16) that is uniform over all allowed original rows and controls
original (t,x) occupation. In particular, the finite-matrix entropy
argument for a LOCAL kinetic equation cannot replace T mu by T g.
The remaining mixed entropy term is explicit:

    (b/m) integral grad_v P_m g . grad_x log(1+g).

Its coefficient does not establish absorption. A companion diagnostic
shows that even the exact Bessel constraint g=Psi_m mu and bounded
original velocity support do not give a pointwise bound for this
term by velocity entropy/dissipation alone. Actual physical evolution
or a valid combined physical/auxiliary-time argument is necessary.

Reopening test: retain (B13), its finite source, and the exact conjugated
transport while deriving a coercive two-time functional whose derivative
controls projected entropy. A proposed functional must be tested on
the narrow oblique priors from the companion note before being used.

