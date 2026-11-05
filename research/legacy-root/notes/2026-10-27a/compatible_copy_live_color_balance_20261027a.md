# Live solution colors for the compatible stable copy

Date: 2026-10-27. Author: `/root/actual_evolution`.
Status: complete auxiliary candidate, with the mixed-term identity independently
obtained by `/root/physical_winners` during this continuation. A separate
reconstruction of this written statement is requested. This note closes the
source and jump-energy interface for a conservative actual law; it does not
claim the missing endpoint or stopping argument, or the exact target theorem.

The copy is SCP, `compatible_stable_copy_sublinear_passive_budget_20261027a.md`,
frozen `131b045e7960c4b7100443e9d5e3cf2ba87f9755`. Its independent review is
`compatible_stable_copy_independent_audit_20261027a.md`. All operators below
use the same physical stable normalization; no conversion of ellipticity
constants is hidden in the notation.

## LCB1. Actual law, color, and exact quantities

Fix `0<sigma<2`, dimension `d`, and `0<lambda<=Lambda`. Let `Z_t=(X_t,V_t)`
be an EXISTING conservative kinetic jump law, `0<=t<=T`, with `X'=V`, no
continuous velocity martingale, zero symmetric-truncation velocity drift,
and jump compensator

    K_t(Z_(t-),w) dw dt,
    K_t(z,w)=K_t(z,-w),
    lambda |w|^(-d-sigma)<=K_t(z,w)<=Lambda |w|^(-d-sigma).

Write `rho_t` for its probability law. A deterministic bounded classical
color `F(t,z)` takes values in `[0,1]` and obeys

    (partial_t+v.grad_x+L_K)F=g.

It is sufficient, more generally, that the corresponding Itô decomposition
holds along this actual law, with drift `g(t,Z_t)` and jump increments
`delta_w F=F(t,z+(0,w))-F(t,z)`. Assume the finite budgets

    G=int_0^T int |g(t,z)| rho_t(dz) dt < infinity,
    A=int_0^T int rho_t(dz) int K_t(z,w)|delta_w F|^2 dw dt < infinity.
                                                               (LCB1.1)

The statements concern this actual law. They do not manufacture existence
or uniqueness for arbitrary Borel kernels. In particular they apply to the
smooth finite-adaptive laws already used in TVA and the CSO reduction.

Let `k_h` be the probability copy in SCP, with positive reference Lévy
measure `R_h` satisfying

    partial_h k_h+v.grad_x k_h=L_(R_h)k_h.

Define, for `h>0`,

    p(t,h,o)=int k_h(o-z)rho_t(dz),
    q(t,h,o)=int F(t,z)k_h(o-z)rho_t(dz),
    m=q/p,                    M(t)=int F(t,z)rho_t(dz),
    E(t,h)=int p(t,h,o)(m(t,h,o)-M(t))^2 do.

The copy has positive density, so the quotient is everywhere defined;
`0<=m<=1`. Write `P_h a(z)=int k_h(o-z)a(o)do`. Reflection symmetry of
`k_h` makes this also its usual convolution notation.

The passive current retains the pre-jump color and old posterior:

    T(t,h)=int rho_t(dz) int K_t(z,w)
       int k_h(o-z){2 F(t,z)[m(o+(0,w))-m(o)]
                         -[m(o+(0,w))^2-m(o)^2]} do dw. (LCB1.2)

All small jumps use symmetric truncation. This is exactly SCP's full
physical current after integrating its Gaussian mark representation; it
is representation independent. Define also

    D_R(t,h)=int p(o) int [m(o+u)-m(o)]^2 R_h(du) do,
    C(t,h)=int rho_t(dz) int K_t(z,w) delta_w F
                         [P_h m(z+(0,w))-P_hm(z)] dw,
    S(t,h)=int g(t,z)[P_hm(z)-M(t)]rho_t(dz).
                                                               (LCB1.3)

## LCB2. Exact live-color balance, including the cross term

In distributions on `0<t<T`, `h>0`, and in integrated form on every
positive-horizon rectangle,

    (partial_t+partial_h)E(t,h)
                     =T(t,h)-D_R(t,h)+2 C(t,h)+2 S(t,h). (LCB2.1)

Here is a direct derivation. For every smooth test function `psi`, the
jump product formula gives

    d/dt int F psi d rho_t
      =int F(v.grad_x+L_K)psi d rho_t
          +int g psi d rho_t
          +int rho_t(dz) int K_t(z,w) delta_wF delta_wpsi dw.
                                                               (LCB2.2)

The last term is essential. The evolved solution color is not an
immutable attached label. The same formula follows directly from the
semimartingale product rule; its cross term is absolutely integrable by
Cauchy--Schwarz on every compact test class and (LCB1.1).

Convolving (LCB2.2) and the uncolored forward equation with `k_h`, and
using SCP's physical compatibility, gives the two linear identities

    (partial_t+partial_h+v_o.grad_(x_o))p
                                         =C_K[rho]+L_(R_h)p,
    (partial_t+partial_h+v_o.grad_(x_o))q
                       =C_K[F rho]+L_(R_h)q+J_F+P_h(g rho),

where the first two `C_K` terms are the actual frozen-color outgoing
currents and

    J_F(o)=int rho_t(dz) int K_t(z,w) delta_w F
                        [k_h(o-z-(0,w))-k_h(o-z)]dw.    (LCB2.3)

Testing these equations by the perspective derivatives `-m^2` and
`2m` produces `T`, the symmetric reference dissipation `-D_R`, the
mixed term `2 C`, and the uncentered source `2 int g P_hm d rho`.
The transport integral vanishes. Finally `M'=int g d rho`; subtracting
`(M^2)'` produces the centered source `2 S` in (LCB2.1). No assumption
of source--receiver symmetry for the actual kernel is used.

## LCB3. A universal readout estimate pays every small jump

SCP's bounded total-copy score gives

    |grad_v k_h|<=C h^(-1/sigma) k_h.

Differentiating the quotient, or using the conditional score identity,
therefore gives the PRIOR-UNIFORM pointwise estimate

    |grad_v m|<=C h^(-1/sigma),
    |m(o+(0,w))-m(o)|<=min(1,C|w|h^(-1/sigma)).          (LCB3.1)

It uses only `0<=F<=1`; neither compact support nor a density bound for
`rho_t` is required. Since `K<=Lambda |w|^(-d-sigma)`,

    int rho_t(dz) int K_t(z,w)
               |P_hm(z+(0,w))-P_hm(z)|^2 dw
          <=int rho_t(dz) int K_t(z,w)
                    E_G |m(z+G+(0,w))-m(z+G)|^2 dw
          <=C/h.                                      (LCB3.2)

The first inequality is Jensen under the same independent copy. The
last integral is finite for every `0<sigma<2`: split at
`|w|=h^(1/sigma)` and integrate `min(1,|w|^2/h^(2/sigma))` against the
full stable measure. Thus no microscopic current cutoff is needed.

Writing `a(t)=int rho_t int K|delta_w F|^2`, Cauchy--Schwarz gives

    |C(t,h)|<=C sqrt(a(t)/h),        |S(t,h)|<=int |g|d rho_t.

Consequently, on the entire horizon interval `0<h<H`,

    int_0^T int_0^H |2C+2S| dh dt
                         <=C sqrt(H T A)+2 H G.          (LCB3.3)

This payment is independent of the color's Hölder exponent and of the
smallest adaptive jump scale. The physical error depends on the actual
solution energy A; it is not an unsigned residual of a modified kernel.

## LCB4. Rectangle edges and the exact remaining sign

For `0<h_0<H` and `t_0<t_1`, let `Err` be the integral of `2C+2S` on
that rectangle. Then (LCB2.1) reads

    int_(h_0)^H [E(t_1,h)-E(t_0,h)]dh
       +int_(t_0)^(t_1)[E(t,H)-E(t,h_0)]dt
       =int_(t_0)^(t_1)int_(h_0)^H [T-D_R]dhdt+Err,       (LCB4.1)

with the restriction of the bound (LCB3.3). If `F(t,.)` is bounded and
continuous, its use as a comparison estimator under the copy, which
converges to zero in probability, gives

    E(t,0+)=Var_(rho_t)(F(t,.)).                         (LCB4.2)

The same endpoint follows from a global Hölder extension, in particular
in the sharply normalized profiles used in this research. Dominated
convergence passes its physical-time integral because `E<=1/4`.

For fixed `H` put `J_H(t)=int_0^H E(t,h)dh`. Sending `h_0` to zero in
the integrated identity, when the passive/reference integrals are
finite (or with their combined lower cutoff retained), yields

    J_H(t_1)-J_H(t_0)
       +int_(t_0)^(t_1)[E(t,H)-Var_(rho_t) F]dt
       =int_(t_0)^(t_1)int_0^H [T-D_R]dhdt+Err.          (LCB4.3)

In particular the variance is obtained by adding the NONNEGATIVE
reference dissipation to the right side after rearrangement. Its sign
cannot be dropped to upper-bound that variance. The sublinear frozen
bound for `int |T|dh` in SCP, by itself, does not remove this issue or
supply a small factor multiplying that bound.

## LCB5. Justification and scope

The identities can first be derived with finite symmetric jump cutoffs
and positive horizon `h>=h_0`. The compensated small-jump limits pass in
the cross term by (LCB3.2), (LCB1.1), and Cauchy--Schwarz; the uncolored
and frozen-color terms pass in their centered second-difference form.
This changes no actual law: alternatively apply the same truncated
Itô identities on the existing full law and let the test-generator
cutoff decrease. Smooth approximation of the tests is allowed while
the law itself stays fixed.

The perspective chain rule at positive horizons is justified first
with positive regularization and compact phase cutoffs. The score
bounds give the necessary bounded quotient derivatives. The positive
reference dissipation can be kept truncated and passed by monotone
convergence; the cross term has the integrable majorant in LCB3. The
combined transport commutator is taken before passing spatial cutoffs,
as in SCP. For example cutoffs at `|v|<=2N`, `|x|<=2N^2` have transport
derivative at most `C/N`; the perspective density is at most p, so this
term vanishes without a first velocity moment. Bounded sources are
not needed beyond their stated actual-law L1 budget.

For compactly supported priors with a uniformly bounded equal-time
Hölder color, SCP bounds the passive current absolutely in all h and
hence supplies one part of the needed endpoint passage. Compact support
is not assumed in LCB3, and is NOT silently inferred for a conservative
stable law. A stopping/localization construction must separately account
for the actual exit measure and the resulting color seam. This note
makes no claim that such a boundary has zero cost.

The established advance is (LCB2.1)--(LCB3.3): the full live-color source
and jump-energy correction is paid. The exact unrestricted target still
requires an endpoint argument forcing useful overlap, a localization
with all boundary terms, and an inequality using the source-specific
information to turn the frozen passive bound into the needed small
quantity. No one of these conclusions is asserted from the present
balance alone.
