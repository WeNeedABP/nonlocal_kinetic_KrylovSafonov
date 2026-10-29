# Radial projection regularity pays the rank trace for free kinetic laws

Date: 2026-10-28. Author: /root/l1_quantile.
Status: new conditional positive criterion; independent audit requested.
This concerns constant-velocity laws. It does not replace an actual
stable law by free transport or infer the extra energy premise from L1.

## FRE1. Statement

Let J be a bounded open time interval and let mu_0,mu_1 be finite
nonnegative measures on phase space R^2 with coordinates z=(a,v).
Assume their velocities lie in a common bounded interval [-B,B], and
consider the genuine free paths

    X_t(z)=a+t v,   V_t(z)=v.

Suppose both spatial occupations on J have ordinary L1 densities rho_i
and are segregated:

    dt (a+t v)_#mu_i = rho_i(t,x)dt dx,
    rho_0 rho_1=0 almost everywhere.                  (FRE1.1)

Assume in addition that mu_1 is compactly supported and has finite
s-energy for some 1<s<2:

    I_s(mu_1)=integral integral |z-z'|^(-s)
                                  mu_1(dz)mu_1(dz')<infinity. (FRE1.2)

Then, for mu_0-almost every observed phase point z, the cross-CDF

    R_z(t)=mu_1{(b,w):b+t w<=a+t v}

is locally absolutely continuous and constant on J. More strongly,
mu_0 tensor mu_1 gives zero mass to pairs whose free paths change their
spatial order at a time in J.

The same conclusions hold if mu_1 is a countable sum of compact finite
measures each satisfying (FRE1.2), with the exponent allowed to vary
between summands. Restricting either initial measure to a Borel subset
preserves (FRE1.1), so the criterion also applies to such subpopulations.

## FRE2. Precisely imported primary theorem

The one external input is Tuomas Orponen, "On the dimension and
smoothness of radial projections", Analysis & PDE 12 (2019), 1273--1294,
DOI 10.2140/apde.2019.12.1273, Theorem 1.11. The published statement and
its proof setup were read directly at

https://msp.org/apde/2019/12-5/apde-v12-n5-p06-s.pdf

The earlier six-page proof was also read in full:
https://arxiv.org/pdf/1709.04653 (Theorem 1.3).

The planar conclusion used here is: a compact measure nu of finite
s-energy, 1<s<2, has absolutely continuous radial projection from every
centre outside its support except a set of Hausdorff dimension at most
2-s. The proof below explicitly handles the outside-support restriction.
No endpoint s=1 statement is imported.

## FRE3. Good observed centres, including centres inside the support

Choose one deterministic t_* in J for which the spatial projection of
mu_0 has a density; such a time exists by (FRE1.1). If E is a Borel set
of Hausdorff dimension strictly less than one, its Lipschitz projection
{a+t_*v:(a,v) in E} has one-dimensional Lebesgue measure zero. Thus

    mu_0(E)=0 whenever dim_H E<1.                    (FRE3.1)

For each closed ball K with rational centre and rational radius,
apply Orponen's theorem to nu_K=1_K mu_1. It retains finite s-energy.
The bad radial centres outside K have dimension at most 2-s<1, hence
zero mu_0 mass. Take the union over this countable collection of balls.

For an observed point z outside that union, every restriction nu_K with
z outside K has an AC radial projection from z. Such balls cover every
point of R^2 except z. The measure mu_1 has no atom at z, by finite
energy. Decompose mu_1 into countably many disjoint restrictions covered
by these balls. The entire radial projection from z is consequently
absolutely continuous. This proves the assertion for mu_0-almost every
z even if z belongs to the topological support of mu_1.

The same conclusion holds for every Borel restriction of mu_1: its
radial image is dominated by the already absolutely continuous image.

## FRE4. Crossing time is a smooth chart of the radial direction

Fix such a good observed z=(a,v). For a reference point z'=(b,w) with
w!=v, its crossing time with the observed line is

    tau(z,z')=(b-a)/(v-w).                            (FRE4.1)

On the unit direction circle this is the ratio -e_a/e_v. On directions
corresponding to a compact time interval inside J, e_v is bounded away
from zero. The ratio is smooth on each of the two resulting arcs, with
nonvanishing derivative. Therefore the pushforward of the radial
projection under this chart is an AC measure in time.

For w=v and b!=a the relative order never changes. The diagonal point
z'=z has zero mu_1 mass. Each remaining reference line contributes a
single step to R_z(t), with sign sign(v-w) and step time tau. Hence its
distributional derivative is a signed measure dominated in absolute
value by the AC crossing-time measure. Its total variation on J is at
most mu_1(R^2). The actual cumulative expression R_z therefore has a
locally AC version. There are no atoms in its crossing-time measure,
so that version agrees with the displayed cumulative expression at
every time. The same argument applies to any reference submeasure.

This step pays the conditional time trace itself, not merely its total
crossing mass.

## FRE5. Segregation makes the now-AC trace constant

Let H_1(t,x)=mu_1{b+t w<=x}. Bounded reference velocities imply the
pointwise cone comparison

    H_1(t,x-B|h|)<=H_1(t+h,x)<=H_1(t,x+B|h|).

For almost every t, the CDF H_1(t,.) is absolutely continuous. At almost
every spatial point where rho_1(t,x)=0 its ordinary spatial derivative
exists and equals zero. By segregation and absolute continuity of the
observed occupation, almost every observed path is at such a point for
almost every t. Since |X_(t+h)-X_t|<=B|h|, the cone comparison gives

    |R_z(t+h)-R_z(t)|
      <=H_1(t,X_t+2B|h|)-H_1(t,X_t-2B|h|)=o(|h|).

Thus R_z'(t)=0 almost everywhere along almost every observed path.
The absolute continuity proved in FRE4 now makes R_z constant. No
product rho_0 rho_1 is estimated in L1, and no unjustified Sobolev
chain rule is inserted along a distinguished line.

## FRE6. Remove cancellation between opposite crossing directions

Constancy of the full cross-CDF alone could conceal cancellations.
For each pair of rational numbers q<r, restrict the observed measure
to {v>=r} and the reference measure to {w<=q}. All preceding hypotheses
remain valid. The corresponding cross-CDF is nondecreasing, because
every relative velocity is positive. Its constancy therefore says
that the restricted independent pair assigns no mass to crossings in
J. Interchanging the velocity inequalities handles negative relative
velocity. A countable union over rational q<r covers every pair with
different velocities. Equal-velocity pairs cannot change order.
This proves the final assertion in FRE1.

## FRE7. Scope and the next obligation

The energy assumption is an additional phase-space condition. It is
not obtained here from ordinary spatial L1 occupation, all-time
atomlessness, martingality, or the Dini label budget. Its strict
supercritical exponent is used exactly to make the radial exceptional
set have dimension less than one. The critical phase-dimension regime
remains open in this argument.

One useful sufficient version is a countable finite-energy decomposition:
if the lower local dimension of mu_1 is strictly larger than one at
mu_1-almost every point, restrict to compact pieces on which
mu_1(B(z,r))<=C r^(1+epsilon) for all sufficiently small r. The elementary
layer-cake formula then gives finite I_s on each piece for
1<s<1+epsilon. Countably many epsilon, C, and scale thresholds cover the
measure. This observation still does not establish that dimensional
premise for the research law.

The actual stable process has curved, randomly changing trajectories.
Its crossing time is not the radial projection (FRE4.1) of one fixed
initial phase point. Replacing it by that free formula without paying
the accumulated jump effects would invalidate the proof. The present
criterion identifies a genuinely paid free-law trace mechanism and
the precise geometric step that would need a new actual-source analogue.
