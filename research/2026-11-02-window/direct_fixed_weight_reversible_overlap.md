# Fixed velocity weight: positivity, compactness, and killed-law overlap

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: substantive proper-class closure candidate. WRP2--WRP6 below are
proved in the displayed weighted energy/evolution interface. WRP7--WRP8
also require the actual contractive evolution and smoothing construction
specified in WRP1; that construction is being checked separately in
`root_rough_velocity_weight_smoothing.md`. This is not a proof for a
merely increment-even kernel without the extra detailed-balance weight.

The new point is an elementary positivity argument for an actual killed
density, followed by strong compactness of such densities. It produces
overlap at the SAME physical time and location. It does not replace an
actual source law by an independent receiving process.

## WRP1. Exact subclass and the evolution interface

Write sigma=2s, 0<s<1. In addition to the original ellipticity and
increment-even hypotheses, suppose there is ONE positive finite Borel
function omega(v), independent of both t and x, such that

 omega(v)K(t,x,v,v')=omega(v')K(t,x,v',v)             (WRP1.1)

for almost every tuple. Put

 J(t,x,v,v')=omega(v)K(t,x,v,v').

Thus J is symmetric in its two velocities and is also even in its
increment at every receiving row. A particular subclass is

 K(t,x,v,v+w)=B(v)J0(t,x,w),                         (WRP1.2)

where B is Borel and bounded above and below, and J0 is any measurable
increment-even stable-comparable density, with arbitrary joint t,x,w
dependence. No factorization of J0 between t,x,w is required.

There is no additional uncontrolled weight ratio. Fix one typical
(t,x), then one typical v_* in (WRP1.1). Original ellipticity gives

 lambda/Lambda <= omega(v)/omega(v_*) <= Lambda/lambda

for almost every v. Renormalize omega(v_*)=1. In what follows omega_0,
omega_1 denote these two controlled bounds. Hence J has stable lower
and upper bounds controlled by the original d,s,lambda,Lambda.

For a symmetric conductance J let

 L_J u(v)=PV integral [u(v')-u(v)]J(v,v')dv'.

The equation is

 omega(v)(partial_t+v.grad_x)f=L_J f+omega h.        (WRP1.3)

The positive whole-space evolution acts contractively in every
L^p(omega(v)dx dv). Its adjoint in this fixed measure has the opposite
transport sign and the SAME collision form. Stop actual laws on leaving
D=Omega_x x V, where Omega_x and V are balls. The surviving laws are
subprobabilities and are dominated by the whole laws. Throughout the
proof their initial laws have bounded densities relative to omega dx dv,
with mass one and support in a fixed inner compact. No uniform bound
on the INITIAL density is required.

The interface needed below is the following, always for actual
operators for the displayed coefficients:

* Whole evolution and its adjoint exist, satisfy the equation, the
  energy identity/inequality, composition, positivity, and L^p
  contractions.
* After every positive duration the whole kernels, relative to omega
  dx dv, obey a structural L^infinity bound. Therefore surviving laws
  from ANY initial probability density have the same positive-age
  bound, independently of that initial density's Linfinity norm.
* Surviving densities from each bounded initial density are local
  energy solutions of the adjoint equation, as supplied by their
  finite-jump stopped approximations. A smooth compactly supported
  cutoff phi obeys the evolution identity with the original generator.
  Classical stopped comparison holds for these actual initial laws.

No global hard-killed composition law, restart energy identity, or
kinetic boundary-trace uniqueness is assumed. Uniform local energy
after positive age follows from WRP5's Caccioppoli argument below.
Shrinking absolutely continuous initial laws to points uses continuity
of the original classical solution, rather than a point-row assertion
at an exceptional starting state.

## WRP2. Renormalization in the rough fixed weight

Consider a bounded nonnegative energy solution p of

 omega(v)(partial_r+eps v.grad_x)p=L_J p,            (WRP2.1)

where eps is either sign. For a killed solution extend p by zero outside
V; tests in t,x are compactly supported in the interior of its spatial
domain. On positive time subintervals assume

 p in L^2_{r,x} H^s_v locally,
 T_eps(omega p) in L^2_{r,x} H^{-s}_v locally.

For any C^2 function beta with bounded first and second derivatives on
the range of p, beta(0)=0, one has

 omega T_eps beta(p)-L_J beta(p)
   = - integral [beta(p')-beta(p)-beta'(p)(p'-p)]J dv'. (WRP2.2)

The right side is locally integrable: the Taylor remainder is bounded
by C_beta |p'-p|^2, and the nonlocal tail is bounded after localization.

Here is a chain-rule justification which does not differentiate omega
or any coefficient. Mollify p in r,x only, inside a buffered patch.
The transport operator and multiplication by omega commute with this
mollification. The mollified right side converges in L^2 H^{-s}; the
mollified p converges in L^2 H^s. Test the mollified equation by
beta'(p_mollified) times a smooth compactly supported test. Composition
by a smooth Lipschitz function is continuous in H^s for 0<s<1 on the
bounded range, so the dual pairings converge. The ordinary r,x chain
rule applies before passage to the limit. The symmetric bilinear form
then gives (WRP2.2), first with truncated jumps and then by the Taylor
remainder bound. This also proves the local version for killed p.

For concave beta the right side of (WRP2.2) is NONNEGATIVE. This sign is
used twice below, with different beta functions.

## WRP3. The zero set of a nonnegative density has entire velocity fibers

Fix a positive-time interior patch and 0<delta<1. Use

 beta_delta(z)=delta log(1+z/delta), z>=0.

Extend it smoothly outside the range of p if needed. It is concave,
beta_delta(0)=0, beta_delta'(0)=1, and beta_delta(z) tends uniformly
to zero on every fixed bounded interval. Thus the left side of
(WRP2.2), tested against a fixed smooth nonnegative interior test, tends
to zero. For the collision part this follows either from the energy
form or directly by symmetry and the original row-even cancellation:
L_J applied to a smooth test is bounded by its paired second difference
near zero and an integrable tail.

At a source velocity where p(v)=0, the nonnegative integrand on the
right side is

 p(v')-delta log(1+p(v')/delta) -> p(v').

Fatou's lemma consequently gives

 1_{p(r,x,v)=0} integral p(r,x,v')J(r,x,v,v')dv'=0   (WRP3.1)

for almost every interior (r,x,v). Positivity of J implies that, for
almost every (r,x), either p(r,x,v)>0 for almost every v in V, or
p(r,x,v)=0 for almost every v in V. Indeed, a zero set of positive
velocity measure contains a typical source in (WRP3.1), which forces
the entire extended velocity row to vanish.

Therefore, inside V,

             1_{p(r,x,v)>0}=q(r,x), q in {0,1}.     (WRP3.2)

No continuity of p, of omega, or of J was used. This is a statement
about almost-everywhere positivity, not only topological support.

## WRP4. Positivity propagates along a genuine velocity cone

Now use the concave functions

 b_delta(z)=log(1+z/delta)/log(1/delta),
                   0<delta<exp(-1).

They are uniformly bounded on the fixed bounded range of p and tend
pointwise to 1_{p>0}. Their nonnegative remainder in (WRP2.2) gives the
distributional inequality

            omega T_eps b_delta(p)-L_J b_delta(p)>=0.

To pass to the limit, move L_J onto the smooth test using symmetry.
The row-even hypothesis bounds that test generator by a second
velocity difference, uniformly in the velocity variable. Dominated
convergence is therefore available; no uniform H^s bound for
b_delta(p) is asserted or needed.

For a killed density, b_delta(p) tends to q(r,x)1_V(v). On every
V0 compactly contained in V, the limiting inequality is

 omega(v)(partial_r+eps v.grad_x)q
       +kappa_J(r,x,v)q >=0,
 kappa_J(r,x,v)=integral_{v' outside V}J(r,x,v,v')dv'. (WRP4.1)

The killing rate is bounded on V0 by a structural C, including the
factor 1/omega_0. Thus for every v in a ball V0, in the distributional
sense on interior r,x patches,

             (partial_r+eps v.grad_x)q>=-Cq.        (WRP4.2)

Initially this holds for almost every v. The distribution is affine
and continuous in v for each fixed r,x test, so it holds throughout the
ball, after taking a countable dense set of tests.

Along a straight characteristic contained in Omega_x, (WRP4.2) gives

 q(r+h,x+eps h v)>=exp(-Ch)q(r,x)                   (WRP4.3)

for almost every admissible (r,h,x). Since q is binary, positive q on
the right forces q=1 on the left. Integrating this relation over v in
B_R subset V0 shows the following concrete propagation statement:
if q is positive on a set of positive measure in a time-space source
box I_src x B_a, then q=1 almost everywhere in a later target box
I_tar x B_b whenever

 R inf{r_tar-r_src:r_tar in I_tar,r_src in I_src}>a+b, (WRP4.4)

and the straight segments stay in Omega_x. Balls inside a convex
Omega_x have this last property. The assertion follows by changing
variables v=(x_tar-x_src)/(eps(r_tar-r_src)) in (WRP4.3) and Fubini;
all source points then belong to the admissible velocity cone.

For the whole-space evolution one can let V0 increase to all
velocities. Then q is independent of x and nondecreasing in r. A
nonzero density is consequently positive almost everywhere at every
later positive time, in the almost-everywhere time sense.

## WRP5. Strong compactness for varying weights and reversible rows

First, the interface in WRP1 gives the required UNIFORM positive-age
energy even when initial density norms grow. If p is a surviving
energy solution bounded by M on a positive-age strip, test its equation
with p times a smooth squared cutoff chi, compactly supported in a
slightly larger time-space-velocity patch. The exact algebra is

 (p'-p)(p' chi'^2-p chi^2)
       =(p' chi'-p chi)^2-p p'(chi'-chi)^2.

Transport differentiation falls only on the cutoff. The error on the
right is bounded by M^2 times the finite stable cutoff energy. A time
cutoff vanishing before the positive-age strip avoids an initial trace
term. Consequently the energy of chi p on the smaller patch is bounded
by C M^2, independently of the original initial density. This test is
legitimate because each individual stopped approximation limit already
has energy for its own bounded initial density; the estimate then
improves that bound uniformly. It does not infer energy from an
arbitrary bounded distributional solution.

Consider a sequence of bounded energy solutions p_n with weights
omega_n between the same positive bounds, row-even symmetric
conductances J_n between the same stable bounds, and fixed transport
sign. Assume uniform local L^2 and collision-energy bounds. Then

 T_eps(omega_n p_n)=L_{J_n}p_n

is uniformly bounded in local L^2_{r,x}H^{-s}_v by the symmetric form
and Cauchy--Schwarz. Velocity averaging gives compactness in r,x of
all smooth velocity moments of omega_n p_n.

For clarity, the reconstruction step really recovers p_n, although
omega_n need not have any velocity regularity. On a fixed velocity
compact choose a smooth partition phi_l at scale eta and set

 m_(n,l)(r,x)= integral omega_n phi_l p_n dv
                         / integral omega_n phi_l dv,
 R_(n,eta)p_n=sum_l phi_l m_(n,l).

Each denominator lies between two controlled positive multiples of
eta^d. Fractional Poincare and the weight bounds give

 ||p_n-R_(n,eta)p_n||_2^2
       <=C eta^(2s) integral [p_n]_(H^s_v)^2.       (WRP5.1)

One can verify this directly by Jensen under the probability measure
omega_n phi_l dv / integral omega_n phi_l: on each cell pair
|v-v'|<=C eta, so its unweighted variance is bounded by eta^(2s)
times the fractional energy. Finite overlap gives the displayed sum.
For each fixed eta the finitely many averaged numerators are compact
in L^2_{r,x}; the denominators are bounded scalars and cause no loss of
compactness. Let eta tend to zero. Thus p_n is strongly compact in
local L^2 of all variables. This is also a direct consequence of RWS's
quantitative version.

After subsequences, omega_n converges weak-star to omega, J_n converges
weak-star relative to the stable measure to a symmetric row-even J,
and p_n converges strongly locally to p. The equation passes to the
limit. A useful precise justification for the singular collision is
to split at |v-v'|=eta. On the small part its pairing with a smooth
test is bounded by

 C (collision energy)^(1/2) eta^(1-s),

uniformly in n. On the complement, strong convergence of p_n and
weak-star convergence of J_n suffice. For killed laws extended by
zero outside fixed bounded V, no unknown exterior product remains.
Uniform L^infinity bounds away from initial time extend local strong
convergence to the whole bounded spatial/velocity domain by exhaustion.

The limit is therefore an actual bounded nonnegative energy solution
in the same subclass, with the same killed velocity extension, to
which WRP2--WRP4 apply.

## WRP6. Initial nonzero mass is retained in a controlled source box

Take any initial probability density, bounded relative to omega dx dv
and supported in a sufficiently small compact phase ball in D. Choose
one smooth cutoff phi, 0<=phi<=1, equal to one on that starting compact, supported in a slightly larger central box
B_a x B_b compactly inside D. Row-even ellipticity gives

            |(+eps v.grad_x+L_K)phi|<=C_phi

on D; the stable collision bound uses the smooth second difference
and the tail. The actual row evolution identity and subprobability
mass give, for every sufficiently small r>0,

 integral phi(z')p(r,z')omega(v')dz'>=1-C_phi r.     (WRP6.1)

Thus for r in a fixed short interval [delta,2delta] this integral is
at least 1/2. The same assertion holds under varying coefficients,
weights, and all such initial probability densities. In particular its
constant does not depend on their initial Linfinity or L2 norms.

In a strong-compactness limit, omega_n p_n converges weakly to omega p,
so the source-box mass stays positive. This verifies the nonzero source
premise in WRP4 without assuming pointwise convergence of row kernels
at their singular initial time.

Choose the starting spatial compact and the cutoff support B_a small
enough, then choose a later target time interval and a central target
ball so that the strict cone inequality (WRP4.4) holds. All choices
are fixed structural constants. The limiting killed density is
positive almost everywhere on that target time-space ball and on all
interior velocities V.

## WRP7. Uniform overlap of two actual killed space-time laws

Choose a small compact family of later starting times t_i, i=0,1,
and arbitrary bounded probability densities supported in the fixed
inner phase compact. Choose one earlier absolute physical-time
interval I. Arrange its age separation from all starts and its spatial
target ball as in WRP6 and WRP4. For each initial law form its ACTUAL
surviving density p_i(t,x,v) on this common interval. Put

 dmu_i=|I|^(-1)p_i(t,x,v)omega(v)dt dx dv.

These are subprobability laws; the factor |I|^(-1) averages independent
choices of an earlier physical time. There is a uniform eta>0 such
that

       integral min(dmu_0/dz,dmu_1/dz) dz >= eta.    (WRP7.1)

Here z denotes the full common physical time-space-velocity variable.

Proof by contradiction: suppose this overlap tends to zero for a
sequence of coefficients, weights, starting times, and initial laws.
After extraction the starting times converge. The whole positive-age
kernel bound and WRP5's local Caccioppoli estimate put both surviving
density sequences in WRP5, including on buffered source intervals for
each start. No compactness of the initial densities themselves is
needed. They therefore
converge strongly in L^2 on the common target box. WRP6 preserves a
nonzero source mass for each limit, and WRP4 makes BOTH limits positive
almost everywhere on the same target box. Their minimum has strictly
positive integral there. Since omega_n>=omega_0 and strong L^2 implies
strong L^1 on this bounded box, this contradicts the vanishing overlap.

The overlap constant is nonexplicit but structural. The proof uses
neither a common density chosen independently of the coefficients nor
only open-set support. Almost-everywhere positivity and strong density
compactness are both essential.

## WRP8. Oscillation contraction and the exact local estimate in this subclass

For a bounded classical solution with 0<=f<=1 on a buffered domain and
|h|<=H, denote its average under one chosen initial probability density
at time t_i by F_i. The actual stopped comparison at any earlier time t
gives, with P_D now denoting expectation under that initial law,

 P_D f(t)-H(t_i-t) <= F_i
 <= P_D f(t)+1-P_D1+H(t_i-t).                       (WRP8.1)

The exterior and inflow values lie between zero and one. This is either
the ordinary killed-process formula or positivity/maximum comparison
for the killed evolution. It does not differentiate a velocity cutoff.
Average (WRP8.1) over the common interval I. For two initial laws,
their shared mass in WRP7 cancels in the difference; the possible
boundary terms are bounded by one minus the respective surviving mass.
Thus |F_0-F_1|<=1-eta+2H T_max, uniformly over the two initial densities.
Concentrate them in shrinking balls about any desired two inner points.
The weight is bounded above and below, and f is classical and continuous,
so their averages tend to those point values. Consequently

       osc_(inner box) f <=1-eta+2H T_max.          (WRP8.2)

No small exit-probability error is required at this step.

There is also a purely analytic way to pay the exterior term in the
subsequent tail iteration, without asking the evolution construction
for a pathwise jump compensator. Kill at velocities |v|<1/2. Suppose
|u|<=1 on the unit local cylinder and |u(t,x,v')|<=1+G(v') for
|v'|>1. Clip u to [-1,1] only at those exterior velocities. At every
prevelocity |v|<1/2 this changes its equation by a source e_G with

 |e_G|<=integral_(|v'|>1) G(v') K(t,x,v,v')dv'
       <=C integral_(|v'|>1) G(v') |v'|^(-d-sigma)dv'.

The interior function and its transport derivative are unchanged.
The killed comparison now has boundary data in [-1,1] and this
additional bounded source. Its time-integrated cost is the same tail
cost used in ASH. This avoids any pointwise velocity-cutoff commutator.

After this contraction, the explicit tail-corrected nested-interval
iteration of `direct_autonomous_scalar_holder_theorem.md`, ASH3--ASH7,
applies with the same proof: its exterior overshoot estimate uses only
the original stable upper bound and even-row maximum control, and the
new contraction supplies its uniform common mass. Rescaling and
Galilean translation preserve a fixed velocity weight (the new weight
is omega(v0+r v)) and preserve detailed balance and the original row
hypotheses. Constants are uniform because of WRP1's normalization.

Consequently, conditional only on completion of the evolution and
smoothing interface in WRP1, the exact requested Euclidean interior
Holder estimate holds for every original kernel which admits a fixed
velocity detailed-balance weight. One obtains some alpha_E>0 depending
only on d,s,lambda,Lambda, with the original ||f||_infinity+||h||_infinity
right side. The Euclidean conversion is alpha_E=alpha/(1+sigma), as
in ASH7.

This is a proper subclass, not the full target. General increment-even
rows need not admit any fixed omega(v). In that case neither the exact
symmetric energy nor the adjoint density compactness used here is
available from the original assumptions.

## WRP9. Paid interface and audit receipt

The evolution/smoothing premise retained in the original candidate above
is now supplied by `root_fixed_weight_reversible_evolution.md`, frozen
blob `b53c796078ddda14d06cb702739a65e017425308`, and the independently
audited RWS estimate. The assembled theorem and independent root audit
are `root_fixed_weight_holder_audit.md`, blob
`e6dfb355b3181f45a1932bc9d7bd26431344fa55`, which reconstructed WRP1--WRP8
with **NO_GAP_FOUND** against this note's pre-receipt blob
`9158433dde90ad5ee1e826454cd39abde0bef1ca`. Thus the conditional wording
in WRP8 now has its displayed premise paid within the fixed-velocity-
weight reversible subclass. The mathematical arguments above are
unchanged by this receipt.

This is a supported proper-class Holder theorem. The increment-even
unrestricted target is still open in this investigation; neither the
fixed weight nor detailed balance is part of its hypotheses. The
source-receiver symmetric case omega=1 already has a known-regime
record in the repository, so no claim of global literature novelty
is made for the present construction.
