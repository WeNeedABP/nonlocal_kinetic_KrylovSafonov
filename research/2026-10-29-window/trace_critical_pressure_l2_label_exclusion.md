# Critical inverse pressure already excludes the one-dimensional label through spatial L2

Date: 2026-10-29. Author: /root/receiver_trace.
Status: written conditional theorem; independent audit requested.
The source/flux premise is unproved for the unrestricted target.

This combines the actual pair-curvature budget from window a with the
local dual-mass-density exclusion from continuation b. It avoids the
stronger requirement of an Orlicz estimate for the actual rank derivative.

## TCL1. Local criterion

Work with a one-dimensional bounded-jump actual kinetic martingale
X'=V on a finite time interval, with compact initial phase support.
Suppose the small-jump density is bounded above and below by fixed
positive multiples of |w|^(-1-sigma), 0<sigma<2, and is increment-even.
Assume a nontrivial initially measurable binary label I is equal to a
Borel function chi(t,X_t) for dt times probability almost everywhere,
and both tagged spatial laws have full support at almost every time.
These are the inherited bounded-jump LSP/support premises.

Let p_s,j_s,P_s be Gaussian convolutions in x of the actual unweighted
spatial moments and set

    theta_s=P_s/p_s-(j_s/p_s)^2,       r_s=p_s^2/theta_s.

The actual pair-curvature estimate gives

    sup_s integral_J integral_R p_s^2 theta_s dx dt <= A_J<infinity (TCL1.1)

on every compact time interval J. Suppose there exists one nonempty
open rectangle O=(a,b) times U, compactly interior in time, such that
on every compact subrectangle O' inside O,

    sup_{0<s<s_0} integral_{O' intersect {r_s>=2}}
                     p_s^2 theta_s^(-3/2) dx dt <infinity.       (TCL1.2)

Then the assumed binary label is impossible. In particular, no
logarithmic improvement of (TCL1.2) is necessary for this implication.

The unresolved part is establishing (TCL1.2) from the exact target's
hypotheses. The criterion is not being presented as such an estimate.

## TCL2. Elementary L2 estimate at the critical exponent

Put A=p^2 theta and D=p^2 theta^(-3/2). On r=p^2/theta>=2,

    p^2=A^(3/5) D^(2/5).                                     (TCL2.1)

Thus Holder on any compact rectangle O' gives

    integral_{O' intersect {r_s>=2}} p_s^2
       <= A_J^(3/5)
          [integral_{O' intersect {r_s>=2}}
                      p_s^2 theta_s^(-3/2)]^(2/5).             (TCL2.2)

On r_s<2, use a two-case elementary bound. If p_s<=1 then
p_s^2<=p_s. If p_s>1 then theta_s>p_s^2/2>1/2, so
p_s^2<=2p_s^2 theta_s. Consequently

    integral_{O'} p_s^2
       <= |J|+2A_J+A_J^(3/5)D_(O')^(2/5),                    (TCL2.3)

uniformly in s. No velocity-density premise or pointwise covariance
lower bound is used.

As s decreases to zero, p_s dt dx converges distributionally to
the original time-retaining spatial occupation: test a compact
continuous function and use continuity of spatial convolution.
The local L2 bounds and weak compactness therefore imply that the
original occupation has a density rho in L2_loc(O). Each tagged
occupation is dominated by the total one, so it has a density rho_i
with 0<=rho_i<=rho. Both rho_i belong to L2_loc(O).

The exact singularity from the label means rho_0 rho_1=0 almost
everywhere, but both tagged spatial laws retain full support.
The local mass-density exclusion RLD now gives the contradiction.

## TCL3. Why the bounded-jump version of RLD applies

RLD's proof uses the following stochastic inputs, in addition to its
dual-density/CDF argument:

1. Cadlag velocities and continuous paths X with X'=V.
2. A dt-diffuse compensator for every jump annulus.
3. For every fixed nonempty annulus inside a retained small ball,
   a positive finite lower and upper rate.
4. Divergence of the lower rate on epsilon<|w|<R as epsilon tends to zero.

All hold for the bounded-jump actual law above. The proof that V
cannot coincide over a positive interval with a past-known cadlag
path uses only (2)--(4), and does not use jumps outside the retained
ball. The local staying-event reconstruction and its Borel inverse
are unchanged. Thus bounded-jump suppression does not create a gap
in this application of RLD.

The support premise is stated explicitly. It must be supplied by the
saved bounded-jump support theorem in any target application; it is
not inferred merely from rho in L2.

## TCL4. The exact critical entropy source sufficient for TCL1

Use the same smooth cutoff chi_* as TLP: zero on [0,1], one on
[2,infinity), and 0<=chi_*<=1. Define

    Phi_c(r)=integral_0^r chi_*(z) z^(-1/2) dz,
    H_c=p Phi_c(p^2/theta),
    b_c=(r/theta)Phi_c'(r)=chi_*(r)p theta^(-3/2).

For large r, H_c is comparable to p^2/sqrt(theta), and it is zero
for r<=1. The moment identity from TLP4 applies without alteration:

    partial_t H_c+partial_x(u H_c-b_c C3)
                      =-(b_c)_x C3-b_c a_s,                  (TCL4.1)

where a_s is the convolution of the actual quadratic production and
c p_s<=a_s<=C p_s. Hence on r_s>=2,

    b_c a_s >= c p_s^2 theta_s^(-3/2).                        (TCL4.2)

A global sufficient premise is a uniform initial entropy bound and
a uniform bound for the positive part of the spatially integrated
flux -integral (b_c)_x C3, with the boundary passage justified.

There is also a spatially localized sufficient premise. Let eta be
a fixed nonnegative smooth compact cutoff equal to one on U.
Integrating (TCL4.1) gives exactly

    d/dt integral eta H_c + integral eta b_c a_s
       = integral eta_x(u H_c-b_c C3)
                         -integral eta (b_c)_x C3.             (TCL4.3)

Therefore a uniform bound for

    integral eta H_c(t_0)
      +integral_(t_0,t_1)
          [integral eta_x(u H_c-b_c C3)
                         -integral eta (b_c)_x C3]_+ dt       (TCL4.4)

implies (TCL1.2) on (t_0,t_1) times U. As always, the identity must
first be justified at each smoothing scale and the displayed finite
integrals/boundary passage checked. Neither the flux nor the initial
entropy bound is proved here.

## TCL5. Relation to the earlier criteria and the remaining research action

IPR4 correctly observed that critical inverse pressure by itself
produces only an L1 estimate for q_r and therefore does not directly
pay the product-space uniform-integrability passage CPT. TCL takes
a different already established bridge: critical pressure plus pair
curvature produces ordinary-coordinate L2 mass density, which is
enough for the later RLD theorem. Thus the logarithmic TLP criterion
remains a true stronger trace estimate, but is unnecessary if the goal
is solely to exclude the one-dimensional LSP label.

The threshold is exact for this two-factor interpolation. For the
compression-free entropy family H=p^(1-2a)theta^a, a<0, source
dissipation has the power p^(1-2a)theta^(a-1). Interpolation with
p^2 theta yields spatial exponent

    q=(3-4a)/(2-a).

This equals two at a=-1/2, is below two for -1/2<a<0, and exceeds
two for a<-1/2. No assertion is made that q<2 density is impossible:
the saved Hencl and actual high-Lp diagnostics delimit that shortcut.

The next executable action is an integrated actual-source estimate
for (TCL4.4), or a direct high-r bound (TCL1.2), on even one open
rectangle. The instantaneous sign shortcut is refuted by
trace_pressure_flux_sign_obstruction.md; the same construction
applies to b_c, whose derivative in theta is strictly negative on
the high-r plateau. Any successful estimate must use evolution over
time, not only positive quadratic production at a single time.

Inspected dependencies:

- IPR, research/2026-10-28-window/inverse_pressure_rank_trace_criterion.md,
  1bef2bc4c52807268a3714e3459bfad669186ad8.
- PCT, research/2026-10-28-window/pair_crossing_rank_trace_budget.md,
  4496347fca0cc83cc55134fe1ed5e38ebd7a7ae0.
- RLD, research/2026-10-28-continuation/rank_local_density_exclusion.md,
  b73a9df44e28a7ab6fe24439c0e070482d0aeb7b.
- RFJ, research/2026-10-28-continuation/rank_full_jump_density_criterion.md,
  833ca80b1acf4c14853f2a458fd5cce83cdc6aab.
- TLP, trace_critical_log_pressure_criterion.md, for the general
  compression-free entropy calculation; this note repeats the
  specialization needed for its own conclusion.

