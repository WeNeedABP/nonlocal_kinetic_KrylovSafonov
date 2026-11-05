# Exact energy geometry for one-sided kinetic stable copies

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete auxiliary candidate, self-checked; independent reconstruction
requested. No unrestricted regularity theorem follows from this note. The
passive-current estimates for SCP's two-sided elliptic copy have NOT been
transferred to the one-sided copies below.

This note answers a precise issue in
`compatible_stable_copy_sublinear_passive_budget_20261027a.md` (SCP):
can its reference generator be compared to the auxiliary derivative and
the physical vertical generator without a density-comparison error?
A different, one-sided angular profile gives an exact measure comparison.

## OSC1. Copies, normalization, and distributional derivatives

First work in one spatial and one velocity dimension. Fix 0<sigma<2,
R>1, and a nonincreasing absolutely continuous function a on [0,infinity)
such that

    a(r)=A>0 for 0<=r<=1,
    a(r)=0 for r>=R,
    a'(r)<=0 on (1,R).

For example, use a smooth monotone cutoff between 1 and R. Extend a
by zero to r<0; its upward jump of height A at zero is intentional.
Let the symmetric Levy measure N_h^+ have density

    n_h^+(x,v)=|v|^(-2-sigma) a(x/(h v)),       h>0.

Values on v=0 do not affect this absolutely continuous measure.
Symmetry is under simultaneous reversal (x,v)->(-x,-v). Its angular
support is the union of the two sectors with 0<x/v<Rh. It is a valid
symmetric sigma-stable Levy measure: homogeneity has degree -2-sigma,
and its finite angular density is not concentrated on a line. Let
k_h^+ denote its stable probability density. The characteristic exponent
is positive on the unit frequency circle, hence at least c|xi|^sigma.
Fourier inversion gives a smooth density. Positivity everywhere can
also be seen by retaining two independent small angular sectors with
nonparallel directions and their opposite sectors, together with the
remaining independent jumps. Only the probability law and its generators
are needed for the comparisons below.

Define the positive auxiliary derivative measure S_h^+=partial_h N_h^+.
Its ordinary density away from the vertical axis is

    s_h^+(x,v)=h^(-1)|v|^(-2-sigma)[-r a'(r)],
    r=x/(h v),

supported where 1<r<R. The jump at r=0 contributes zero to partial_h,
because the boundary x/v=0 does not move with h.

Define the distribution R_h^+=(partial_h+v partial_x)N_h^+.
Its derivative at the jump r=0 is a POSITIVE vertical Levy measure.
With nu_v(dw)=|w|^(-1-sigma)dw and D_0w=(0,w), the exact expression is

    R_h^+=A (D_0)_#nu_v + B_h^+,

where B_h^+ has ordinary density

    b_h^+(x,v)=h^(-1)|v|^(-2-sigma)(1-r)a'(r).

Indeed v partial_x=(1/h)partial_r, while
`delta(x/(hv))=h|v|delta(x)`. Thus its singular contribution is
A|v|^(-1-sigma)delta_0(dx)dv, with no extra factor h and with the
same sign for v positive or negative. On the support of s_h^+,

    b_h^+/s_h^+=1-1/r.

Consequently, as nonnegative Levy measures,

    0<=B_h^+<=(1-1/R) S_h^+,
    0<=R_h^+<=A (D_0)_#nu_v+(1-1/R)S_h^+.              (OSC1.1)

All statements remain true for piecewise smooth cutoffs by distributional
approximation; no signed boundary at r=R remains when a(R)=0.

## OSC2. The reflected copy and a favorable physical direction

Reflect only the spatial coordinate:

    n_h^-(x,v)=n_h^+(-x,v),
    S_h^-=partial_h N_h^-.

Put u=-x/(hv)>0 on its support. The distribution
R_h^-=(partial_h+v partial_x)N_h^- is now SIGNED:

    R_h^-=-A (D_0)_#nu_v+B_h^-,
    b_h^-(x,v)=h^(-1)|v|^(-2-sigma)[-(u+1)a'(u)].

Its ordinary bulk is nonnegative and obeys

    b_h^-/s_h^-=1+1/u >=1+1/R,
    B_h^->=(1+1/R)S_h^-.                              (OSC2.1)

The negative vertical atom is retained; R_h^- is not claimed to be
a Levy measure. Equivalently, the reflected-copy density satisfies

    partial_h k_h^-+v partial_x k_h^-
                       =L_(B_h^-)k_h^- - A L_0 k_h^- . (OSC2.2)

Here L_0 is the vertical stable generator with measure nu_v. This identity
follows by differentiating the Levy exponent and Fourier inversion.
The same calculation gives the plus-copy equation with R_h^+.

Both auxiliary families are genuine increasing-noise channels because
S_h^+ and S_h^- are nonnegative. Thus, for a fixed hidden prior and label,
posterior information decreases with h for either copy, even though
R_h^- in the physical compatibility identity is signed.

## OSC3. Exact posterior energy comparisons, with arbitrary densities

For a probability prior P and bounded label F, define

    p_h=P*k_h, q_h=(FP)*k_h, m_h=q_h/p_h,
    E(h)=integral q_h^2/p_h,
    D_M(p,m)=integral p(z) integral |m(z+y)-m(z)|^2 M(dy)dz.

For either copy, the fixed-prior derivative is

    partial_h E=-D_(S_h)(p_h,m_h).                     (OSC3.1)

This follows by differentiating the perspective q^2/p and using the
common symmetric generator L_(S_h) for p and q. It is valid first under
finite-integral smooth hypotheses and then by truncation whenever the
indicated derivative and energy limits exist. The measure comparisons
from OSC1--2 are pointwise nonnegative integrand comparisons, so they
hold without any assumption that p is comparable to Lebesgue measure:

    D_(R_h^+) <= A D_0+(1-1/R)D_(S_h^+),
    D_(B_h^-) >= (1+1/R)D_(S_h^-).                    (OSC3.2)

No base translation, density mismatch, or Holder norm of a coefficient
enters these inequalities.

## OSC4. Physical entropy inequality for the reflected copy

Let an existing whole-space forward kinetic process have transport
X'=V and velocity generator L_K, where K(z,w) is increment-even and
K>=A |w|^(-1-sigma). Let the bounded current color f satisfy
(partial_t+v partial_x+L_K)f=g. Use the actual law mu_t and the reflected
copy in the preceding posterior construction. All following identities
are in the smooth finite-integral regime; stopped/local extensions are
separate obligations.

Let T_K(t,h) be the exact old-posterior passive current,

    T_K=E_mu integral K(z,w) E_G[
          2 f(z)(m(z+D_0w+G)-m(z+G))
           -(m(z+D_0w+G)^2-m(z+G)^2)] dw,

and let

    C_K=E_mu integral K(z,w) [f(z+D_0w)-f(z)]
                              E_G[m(z+D_0w+G)-m(z+G)]dw,
    S_g=E_mu[g(z) E_G m(z+G)].

The live-color calculation gives

    (partial_t+partial_h)E=T_K-D_(B_h^-)+A D_0
                                                +2 C_K+2 S_g.

Because the constant A part of the physical kernel has passive current
T_A=-A D_0, it cancels the explicitly retained vertical term. Subtract
(osc3.1) and use OSC3.2 to obtain

    partial_t E <= T_(K-A) -(1/R)D_(S_h^-)+2 C_K+2 S_g. (OSC4.1)

This is the exact favorable directed inequality. Its right side still
contains the full state-dependent residual passive current. The current
uses the same old posterior and actual hidden law; it cannot be replaced
by an independent convolution.

Integrating 0<h<H and then 0<t<T, with J_H(t)=integral_0^H E(t,h)dh,
gives, whenever the small-h limit identifies the current color,

    (1/R) integral_0^T [E(t,0)-E(t,H)]dt
       <=J_H(0)-J_H(T)
          +integral_0^T integral_0^H T_(K-A) dhdt
          +2 integral_0^T integral_0^H (C_K+S_g)dhdt.   (OSC4.2)

All four edges of this finite rectangle are present. E(t,0)=E_mu f^2
for continuous colors, while E(t,H) is the copied posterior second
moment. No implication to the target is made until the passive current,
live-color terms, local stopping, and relevant endpoint information are
paid under the actual hypotheses.

## OSC5. Every dimension by directional averaging, and the unproved bridge

For d>1 use a directional average, not independent coordinate-plane
copies. Normalize the symmetric angular measure dtheta so that

    integral dtheta integral_R phi(rho theta)|rho|^(-1-sigma)drho
                        =integral_R^d phi(w)|w|^(-d-sigma)dw.

Define N_h^+ by its action on nonnegative test functions:

    integral Phi dN_h^+
      =integral_0^(hR) a(r/h)dr
          integral dtheta integral_R
              Phi(r rho theta,rho theta)|rho|^(-1-sigma)drho.

Its characteristic exponent, with the corresponding harmless scalar
normalization c_sigma, is

    Psi_h^+(xi,eta)=c_sigma integral_0^(hR)
                                      a(r/h)|eta+r xi|^sigma dr.

The interval of positive a makes this exponent positive away from zero;
compactness on the unit frequency sphere gives Fourier nondegeneracy.
Its kinetic scaling is the same as in one plane. Differentiation in h
and integration by parts in r prove exactly OSC1.1, with the vertical
atom now A times the FULL isotropic d-dimensional stable measure. In
distributional terms, transport v.dot.grad_x differentiates the test
along r, and the boundary at r=0 is its vertical value. Reflection of x
proves OSC2.1 in every dimension. The ratio comparisons are still the
scalar identities 1-1/r and 1+1/r before averaging directions.

Thus OSC3--4 apply in every d>=1 with the isotropic vertical generator
L_0, provided the physical kernel dominates its A multiple. No axis-
supported physical component is being carved from a diffuse kernel.

SCP's full elliptic copy had uniform polynomial likelihood ratios and
a controlled band score. The present one-sided copy has a spectral
measure supported in a wedge. Its Fourier nondegeneracy does not by
itself prove SCP's pointwise likelihood estimates. Hence neither SCP's
sublinear passive bound nor UCP's linear-in-variance bound has yet been
asserted for this copy. Establishing a valid all-current passive bound
and using the correct endpoint direction are the next exact tasks.
