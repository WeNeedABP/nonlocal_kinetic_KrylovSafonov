# A terminal weight preserves the global product-energy trace

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **GWT26**, version 1.
Status: complete conditional theorem; independent audit requested.
Dimension one, every 0<sigma<2. The exact instantaneous product-source
energy premise of GPE26 remains. No actual-propagator replacement is made.

This companion preserves GPE26 v1, blob
6116391306d809bcd4ca9ca05af353da2af6afb2. It adds a terminal velocity
weight, including the native Student ground, to the GLOBAL L2 trace.
Only the Fourier L1 norm of that weight is needed. Its sigma-th Fourier
moment is unnecessary for this energy-labelled statement.

## 1. The weighted reference potential

Let S_h be GPE's constant kinetic stable semigroup, with generator
v partial_x+a0 L_0 and symbol(L_0)=-|zeta|^sigma. Let g be bounded with

    G0=(2 pi)^(-1/2) int_R |ghat(xi)|d xi < infinity,

where Fourier transforms are unitary. For f smooth and compactly
supported in (0,H) times R, extended by zero in time, put

    psi_(f,g)(s,x,v)=int_0^infinity
                       S_h[g(v)f(s+h,x)](x,v)dh.             (GWT1)

For ANY measurable real function x_s,

    int_0^H ds int_R dv Gamma_0 psi_(f,g)(s,x_s,v)
                    <= C_sigma a0^(-1) G0^2 ||f||_2^2.       (GWT2)

The constant is independent of H, x_s and g except through G0.
For the ordinary unweighted test g=1, use GPE directly; alternatively
the proof below permits a finite Fourier measure, with its total
variation replacing G0.

## 2. Exact shifted transform and stable damping

First fix one terminal velocity mode exp(i xi v). Denote its
potential by psi_xi. The exact semigroup formula and the velocity
Fourier transform give

    psihat_(xi,v)(s,x,zeta)
      =int_0^infinity h^(-1) exp[i(zeta-xi)x/h]
          exp[-a0 h J_sigma(xi,zeta)]
                          fhat_x(s+h,(zeta-xi)/h)dh,

    J_sigma(xi,zeta)=int_0^1 |(1-r)xi+r zeta|^sigma dr.        (GWT3)

There are structural positive c_sigma,C_sigma such that

    c_sigma(|xi|^sigma+|zeta|^sigma)
      <=J_sigma(xi,zeta)
      <=C_sigma(|xi|^sigma+|zeta|^sigma).                    (GWT4)

To verify the lower bound, normalize |xi|^sigma+|zeta|^sigma=1.
The integral is continuous on the resulting compact set. If it were
zero, the affine function (1-r)xi+r zeta would vanish almost everywhere,
hence at both endpoints; this contradicts the normalization. Scaling
gives GWT4. No differentiability at an affine zero is used.

Discard the phase and replace the damping by the lower bound in
GWT4. It suffices to bound the positive operator

    (T_xi F)(s,zeta)=|zeta|^(sigma/2) int_0^infinity h^(-1)
           exp[-c_sigma a0 h(|xi|^sigma+|zeta|^sigma)]
                           F(s+h,(zeta-xi)/h)dh             (GWT5)

uniformly in xi. This retains one common time/frequency input F;
it does not sum separately optimized dyadic estimates.

## 3. A uniform shifted Schur estimate

Use the positive weights

    A(t,k)=|k|^(-1/2),       B_xi(s,zeta)=|zeta-xi|^(-1/2).

The zero sets of these frequencies have Lebesgue measure zero.
Direct integration in h shows

    T_xi A
      =sqrt(pi)(c_sigma a0)^(-1/2)
          [|zeta|^sigma/(|xi|^sigma+|zeta|^sigma)]^(1/2)
                                                  B_xi
      <=C_sigma a0^(-1/2) B_xi.                            (GWT6)

For the transpose, use zeta=xi+h k, with Jacobian h. It gives

    (T_xi^* B_xi)(t,k)
      =|k|^(-1/2) int_0^infinity h^(-1/2)|xi+h k|^(sigma/2)
          exp[-c_sigma a0 h(|xi|^sigma+|xi+h k|^sigma)]dh.
                                                               (GWT7)

The elementary inequalities

    |xi+h k|^(sigma/2)<=C_sigma(|xi|^(sigma/2)
                                      +h^(sigma/2)|k|^(sigma/2)),
    |xi|^sigma+|xi+h k|^sigma
                            >=c_sigma(|xi|^sigma+h^sigma|k|^sigma)

bound the integral in GWT7 by the sum of

    C |xi|^(sigma/2) int_0^infinity h^(-1/2)
                              exp[-c a0 h |xi|^sigma]dh,

    C |k|^(sigma/2) int_0^infinity h^((sigma-1)/2)
                           exp[-c a0 |k|^sigma h^(1+sigma)]dh.

Each is at most C_sigma a0^(-1/2), by the gamma integral with
parameter 1/2. A term whose displayed frequency is zero is simply
zero; its nonzero-frequency bound is uniform up to that limit.
Thus

    T_xi^*B_xi<=C_sigma a0^(-1/2) A,
    ||T_xi||_(L2 to L2)<=C_sigma a0^(-1/2),                 (GWT8)

uniformly in xi. Positive truncation followed by monotone convergence
justifies the unbounded Schur weights exactly as in GPE.

The full stable energy identity now yields

    ||Gamma_0^(1/2) psi_xi(s,x_s,.)||_(L2_(s,v))
                       <=C_sigma a0^(-1/2)||f||_2,

where this notation means the L2 norm in (s,v,w) of the jump increment
with measure nu_sigma(dw). It does not mean a pointwise linear square
root of Gamma. Minkowski in the Fourier integral for g gives GWT2.
The estimate first holds for finite Fourier sums or integrable Fourier
densities and then by their L1 approximation. The same argument works
for a finite complex Fourier measure.

## 4. The weighted projected bilinear source

Use exactly the parent measure, bounded source gate alpha_s, source
velocity density eta_s, nonnegative row q_s and source energy E_src
from GPE8--9. Thus eta_s q_s<=K, alpha_s<=A_max, and the finite parent
mass is M_parent. Define the SAME full source functional

    <C_s,varphi>=E_parent alpha_s int eta_s(v)q_s(v,w)
                              Delta_w U Delta_w varphi dv nu(dw).

Its terminal-weighted projected reference output is

    F_g(t,dx)=int_R g(v)
                     [int_0^t S_(t-s)^* C_s ds](dx,dv).       (GWT9)

Duality, one Cauchy--Schwarz in the literal source/mark measure,
and GWT2 prove

    ||F_g||_(L2_(t,x))
        <= C_sigma a0^(-1/2) G0
                    (A_max K M_parent E_src)^(1/2).          (GWT10)

The same signed-relative-label extension as GPE holds. Exhausting
the full mark set gives strong L2 convergence, since the omitted
E_src tends to zero. No lower cutoff or tail omission survives.

For the native direct product source, eta_g Q_g=r q g(v+w)/a_*
has the GPE12 bound on the COMPLETE row. Consequently GWT10 permits
a terminal Student g without changing that full source-energy premise.
The Student ground has integrable Fourier transform: for example,
g,g'' in L1 imply a bounded Fourier transform near zero and an
O(|xi|^(-2)) bound at infinity.

## 5. Exact scope and unresolved native interface

GWT10 propagates the declared bilinear source by S_h and then
multiplies by the terminal g. It does not replace an actual natural
transition law by S_h. It also does not identify division of an
arbitrary source distribution by g with the same bilinear form:

    <C/g,varphi>=<C,varphi/g>

contains Delta(varphi/g), so its source algebra must be checked
separately. In particular the ground-conjugated HVR commutator still
has its transport and nonproduct terms, as recorded by WPG26.

The ordinary/count-weighted harmonic entropy work in NLA/NET is
still not the instantaneous receiving-energy trace E_src. A valid
native application must either pay that exact trace, or produce
the bilinear source with a different explicitly paid energy and
verify the corresponding joint source/row domination. The new
result removes terminal-weight frequency loss from that conditional
global-L2 interface; it does not assert the missing trace bound.

## Provenance

- GPE26 v1, 6116391306d809bcd4ca9ca05af353da2af6afb2: unweighted
  global product-energy trace and exact source bookkeeping.
- WAC26 v1, d89891e5ef50ea1f6d5e476b1d2d5b5c760740e1:
  terminal-mode stable damping in the bounded-label, actual-parent
  reference problem. Its stronger Fourier-moment cost is not used
  as a premise here.
- WPG26 v1, 5c5a8185c805bdb999c3d2bec025b4dd2cc00d3e:
  exact natural ground conjugation and retained HVR commutator.
- NLA v2 and HVR v1, as fully cited in GPE: literal native source,
  same-law chronology and the still-open receiving trace.
