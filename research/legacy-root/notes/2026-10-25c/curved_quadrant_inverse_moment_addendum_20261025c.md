# Curved quadrant fields retain every subcritical global pair inverse moment

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete short extension of CQG3; independent review requested.
The CQG source remains frozen. This addendum strengthens only its global
velocity-budget calculation, not any actual-law or target conclusion.

## CQA1. Uniform densities of the Morse pushforwards

Use exactly the smooth posterior family in
`curved_quadrant_global_budget_obstruction_20261025c.md`, with
V(a)=2+cos a, r=N^(-kappa), and the six branch-center maps

    F_(N,j,sign)(a)=sign V(a)+r[B(a)+c_j],
    c_j in {-1,0,1}, sign in {-1,1}.

All constants below are independent of sufficiently large N. Each map
has precisely two critical points near 0 and pi. On fixed neighborhoods
of those points its second derivative is bounded away from zero, and
outside those neighborhoods its first derivative is bounded away from
zero. These assertions follow directly from the corresponding bounds
for plus_or_minus cos a and the fixed C2 bound of B times r.

For the pushforward of Lebesgue measure da on the spatial circle, the
one-dimensional change-of-variables formula gives a density that is
uniformly bounded away from the two critical values. Near a critical
point a_*, Taylor's theorem and the nonzero second derivative give

    |F(a)-F(a_*)| comparable to |a-a_*|^2,
    |F'(a)| comparable to |a-a_*|.

Thus its density is bounded by C|v-F(a_*)|^(-1/2) near that critical
value. The monotone branches are finite in number, uniformly in N.
All image intervals lie in one fixed bounded interval. Consequently,
if p_(N,j,sign) denotes this pushforward density, then

    ||p_(N,j,sign)||_Lq <= C_q,       1<=q<2.           (CQA1.1)

The constants do not require distinct branch critical values to be
separated: the estimates are applied to each map first and then summed.

## CQA2. The actual global marginal has uniform Lq, q<2

Every branch weight of CQG is nonnegative and bounded by one. Hence its
weighted center pushforward is dominated by the corresponding unweighted
pushforward used in CQA1. The actual branch density is the convolution
of that weighted measure with the nonnegative probability bump of width
r/N. Young's Lq convolution contraction preserves CQA1.1. Summing the
fixed six branches, with the actual mirror and circle normalization,
therefore gives for the genuine global probability density

    ||rho_bar_N||_Lq <= C_q,             1<=q<2.        (CQA2.1)

This estimate retains the finite bump width. No atomic marginal or limit
measure is substituted. In particular the global positive entropy
integral rho_bar_N log_+(rho_bar_N) is uniformly bounded, by any one
choice 1<q<2 in CQA2.1.

## CQA3. All inverse pair powers below one

Let

    h_N(z)=integral rho_bar_N(v)rho_bar_N(v-z)dv,

the probability density of the difference of two independent global
velocities. For every 1<ell<infinity choose q=2ell/(ell+1), so 1<q<2
and 1+1/ell=2/q. Young's inequality and CQA2.1 yield

    ||h_N||_Lell <= ||rho_bar_N||_Lq^2 <= C_ell.        (CQA3.1)

Given 0<p<1, choose ell>1/(1-p). With ell'=ell/(ell-1), one has
p ell'<1. Holder's inequality on |z|<1 then gives

    integral_(|z|<1)|z|^(-p)h_N(z)dz
       <=[2/(1-p ell')]^(1/ell') ||h_N||_Lell.

On |z|>=1 the integrand is bounded by h_N. Therefore

    integral rho_bar_N(dv)rho_bar_N(dw)|v-w|^(-p)
       <=C_p,                         every 0<p<1,   (CQA3.2)

uniformly in N. This strengthens CQG3.1's p<1/2 bound. For each fixed
N the density is nonzero, smooth and compactly supported, so h_N is
continuous and h_N(0)=||rho_bar_N||_2^2>0. Its pair inverse integral at
p>=1 is infinite. Thus p<1 is the complete subcritical range for these
one-dimensional smooth probability marginals.

## CQA4. Exact implication and limitation

Combined with CQG2 and CQG4, the same instantaneous sequence has a
divergent selected negative quadrant potential, bounded favorable shape
energy and moments, uniform global Lq for every fixed q<2, uniform global
positive entropy, and every fixed global pair inverse moment of order
p<1. Any one finite list of these global quantities remains bounded
along the sequence and cannot repair that snapshot inequality.

The constants depend on the selected q and p; no endpoint uniformity
as q increases to two or p increases to one is claimed. The addendum
does not establish actual physical-time persistence, a phase-area bound,
or a kinetic Holder counterexample. It does not convert a global
velocity budget into a spatially selected posterior budget.
