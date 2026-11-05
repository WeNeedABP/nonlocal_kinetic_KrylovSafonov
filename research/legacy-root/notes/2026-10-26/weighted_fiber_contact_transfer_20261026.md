# Actual-law fiber contacts: a double-good-annulus improvement and weighted transfer

Date: 2026-10-26. Author: `/root/flatness_all_dimensions`.
Status: written auxiliary proof, author checked; independent review requested.
The unrestricted target remains unresolved. The negative transport budget
isolated below is an explicit unproved input for the FWP application.

Write sigma=2s and theta=sigma/(d+sigma). All velocity balls and actual
source velocities below lie in fixed admitted compact subsets of B_1.
Use the repository's local C1(t,x)/C2(v), compact-continuous derivative
classical domain and essential norms. The kernel is increment-even and
has exactly the target stable upper and lower bounds.

## WFC1. Removing the additive contact-penalty loss in FCU

Fix (t,x), v_*, a receiving radius r_0>0, and a C2 penalty P with
||D_v^2P||<=C_P on B_(r_0)(v_*). Suppose the upper velocity contact
comparison holds throughout that ball:

    f(t,x,v)-aP(v) <= f(t,x,v_*)-aP(v_*),    a>=0.

Let g_* be any real number and assume

    int_(B_(r_0)(v_*)) |f(t,x,v)-g_*|dv <=epsilon.

Set D=(f(t,x,v_*)-g_*)_+ and b=T f(t,x,v_*), where T=partial_t+v dot D_x.
Then

    D <= Cepsilon
       + Cepsilon^theta (M+H+a+(-b)_+)^(1-theta).       (WFC1.1)

Here M=||f||_infinity, H=||h||_infinity; C depends only on the structural
parameters, fixed r_0, and C_P. There is NO standalone Ca term. Only the
Hessian of P is used. A full spacetime upper contact is unnecessary when
b is defined directly from the classical solution at the selected velocity.
The lower-contact statement follows by applying this result to -f.

Proof. If epsilon=0, continuity on the receiving ball gives D=0. If
D<=Cepsilon, the conclusion is immediate. Otherwise set

    r=(A_d epsilon/D)^(1/d)<r_0/4,

where A_d is a sufficiently large fixed dimensional constant. In the
annulus A_r={r<|w|<2r}, each of the two bad sets

    f(v_*+w)>g_*+D/2,       f(v_*-w)>g_*+D/2

has measure at most 2epsilon/D. Their union has measure at most
4epsilon/D. Choose A_d so this is at most half the annulus volume.
Consequently a fixed positive fraction of A_r is DOUBLE GOOD: on it

    delta_w^2 f(v_*) = f(v_*+w)+f(v_*-w)-2f(v_*) <=-D. (WFC1.2)

This favorable mirror is justified by the union bound; it is not assumed
from one favorable receiving point. Everywhere in |w|<r_0 the two contact
inequalities give

    delta_w^2 f(v_*) <=a delta_w^2 P(v_*)<=C_P a|w|^2. (WFC1.3)

Increment evenness permits the exact centered-second-difference formula.
Using the lower ellipticity bound on the double-good set and the upper
bound for positive contributions,

    L_(|w|<r_0) f(v_*)
       <=Ca-c D r^(-sigma)
       =Ca-c D^(1+sigma/d)epsilon^(-sigma/d).           (WFC1.4)

No estimate of a linear penalty term is needed. Add the tail bound CM
and the source bound H. The continuous extremal-operator repair of FCU2
gives the pointwise classical inequality with essential norms, hence

    c D^(1+sigma/d)epsilon^(-sigma/d)
       <=C(M+H+a)-b <=C'(M+H+a+(-b)_+).

Rearrangement proves WFC1.1. This is a strengthening of FCU1.2, not a
withdrawal of that weaker valid bound.

## WFC2. An integrated contact estimate on the actual occupation law

Let 0<=g<=1 be either f or 1-f for a normalized solution. Let mu be a
positive finite measure of mass at most one on (t,x,V), with actual
source velocities V in a fixed admitted ball. For each record choose a
measurable upper velocity-contact selection v_*=v_*(t,x,V) and a penalty
as in WFC1, with common r_0, a, and Hessian bound. All receiving contact
balls are contained in one fixed bounded admitted velocity box B_rec.
Assume only that the actual measures in the following integrals exist.

Define

    A = int g(t,x,V) dmu,
    E = int Gamma_K(g)(t,x,V) dmu,
    B = int [-Tg(t,x,v_*(t,x,V))]_+ dmu,
    Z = A+sqrt(E).

Then

    int g(t,x,v_*) dmu
       <=C Z + C Z^theta (1+H+a+B)^(1-theta).          (WFC2.1)

This is a same-position, actual-law weighted statement. It makes no
uniform fiber-flatness assertion and changes neither positions nor clock.

Proof. On the fixed source/receiving range the target lower bound gives
K(t,x,V,u)>=k_*>0. Therefore

    epsilon_f(t,x):=int_(B_rec) g(t,x,u)du
       <=|B_rec|g(t,x,V)
          +|B_rec|^(1/2)k_*^(-1/2)Gamma_K(g)(t,x,V)^(1/2).

By Cauchy-Schwarz and mu mass<=1,

    int epsilon_f dmu <=C Z.                          (WFC2.2)

The smaller receiving-ball deficit required by WFC1 is at most epsilon_f.
Use g_*=0 in WFC1, then integrate. Holder's inequality with exponents
1/theta and 1/(1-theta) bounds the nonlinear term by

    (int epsilon_f dmu)^theta
      (int[1+H+a+(-Tg(v_*))_+]dmu)^(1-theta),

which proves WFC2.1. Measures of any fixed bounded mass are handled by
rescaling, with the mass bound included in C.

For an actual hard microscopic cutoff K_eta that vanishes on |u-V|<=eta
and retains the lower bound outside that ball, the same proof holds with

    E=int Gamma_(K_eta)(g)dmu,   Z=A+sqrt(E)+eta^d.      (WFC2.3)

Indeed the deleted receiving ball contributes at most C eta^d because
0<=g<=1; apply the preceding Cauchy-Schwarz argument on its complement.
WFC1 still uses the original full PDE operator at the contact. If the
approximant instead retains a full stable lower baseline, no deleted-ball
term is needed. This distinction prevents substitution of a full-kernel
energy for an actual cutoff energy.

## WFC3. Fixed penalties can force interior contact velocities

The removal of the standalone Ca term is useful here. Given a desired
center c in B_(1/2), let r_v=1/8 and choose v_* maximizing

    g(t,x,v)-(4/r_v^2)|v-c|^2,       |v-c|<=r_v.

Since 0<=g<=1, comparison with v=c forces |v_*-c|<=r_v/2. The contact
therefore has a uniform receiving ball of radius r_v/2 inside the
maximization domain. It satisfies WFC1 with the FIXED structural penalty
coefficient a=4/r_v^2 and P(v)=|v-c|^2. Moreover

    g(t,x,c)<=g(t,x,v_*).

Consequently WFC2 bounds the actual-law mean value at any such chosen
center c, provided the displayed negative transport budget B at the
associated contact selections is controlled. The center may depend
measurably on the actual record; no derivative of the center or argmax
selection is used. A measurable maximizer can be selected from the compact
continuous velocity optimization; alternatively a specified measurable
maximizer is part of the contact input.

For actual FWP records, the possible centers include direction-dependent
centers used in a spatial comparison, while the sampling position remains
the actual X_i. This removes the earlier additive-penalty floor, but not
the need to pay the contact transport term.

## WFC4. Quantitative application to FWP and the exact missing budget

Use an actual pre-observation FWP occupation, with its bounded observation
hazard as time weight, and either coordinate's normalized gap. Its total
mass is structurally bounded, so WFC2 applies after harmless rescaling.
The receiving box and actual source velocities are bounded on the
stopped comparison, giving the k_* used above. The gap A and energy E are
the ACTUAL Q_l quantities, not energies at translated positions.

Provided the actual aggregate/count or sequential ratio bounds required
by RTC/RLM have been verified for this FWP construction, those likelihood
theorems supply, for
l=L^(-a), L=log(1/delta), 0<a<1,

    A <=exp[-L/2+o(L)],
    E <=exp[-L/2+o(L)]

for the controlled coordinate, with polynomial count factors absorbed
in o(L). The unchanged coordinate has the stronger original bounds.
The occupation weight is bounded independently of l, so it does not
spoil these estimates. Thus Z<=exp[-L/4+o(L)]. For a hard microscopic
cutoff, first fix l and then choose eta small enough that the eta^d term
in WFC2.3 is negligible at this scale, while retaining the separate actual
classical-test consistency bound. Entropy alone is not being used to
infer a likelihood second moment.

It follows from WFC2 that the mean selected contact gap tends to zero
whenever its negative transport budget satisfies, for example,

    B_l=exp[o(L)].                                    (WFC4.1)

Any fixed polynomial bound in 1/l suffices. More generally the exact
condition is Z_l^theta B_l^(1-theta)->0. No such bound is presently
proved for the required direction-dependent velocity contacts.

The sampled transport is

    Tg(t,x,v_*) = partial_t g(t,x,v_*)
                    +v_* dot D_x g(t,x,v_*),

whereas the actual martingale identity controls g along the actual
velocity V. Replacing v_* by V introduces the unbounded spatial-gradient
term, and differentiating a velocity envelope along the actual path
has the same discrepancy. The actual Gamma budget pays velocity VALUES,
not this transport derivative. Therefore WFC2 does not silently identify
these two budgets or establish the final spatial increment estimate.

The next concrete task is a one-sided, source-specific estimate for B_l
on these actual contact selections, or a contact-selection construction
whose accumulated transport can be paid by the actual martingale identity.
This is a sharper interface than requiring uniform fiber flatness, but
remains an unresolved premise for a full target argument.

### WFC4 addendum: stronger input from physical first-crossing transfer

The subsequently proved and separately audited
`solution_crossing_tag_transfer_20261026.md`, frozen
`dbcf1cf2d2c66c96b5ee5a4b9eb797e272f1f053`, improves the FWP inputs in
the same actual-law setting to

    A<=exp[-L+o(L)],       E<=exp[-L+o(L)],
    Z<=exp[-L/2+o(L)].                                (WFC4.2)

Its physical-gap hypothesis holds for both normalized solution gaps.
The bounded occupation weight follows from its intermediate-time bound;
the actual energy is estimated directly by its stopped square argument.
The aggregate ratio and total-count hypotheses are exactly those already
isolated in the FWP application. SCI's full-baseline implementation keeps
the original lower bound, so Z in this implementation has no eta^d term.
The older likelihood-based estimate above remains valid independently.

Consequently, if a contact construction supplies

    B_l<=exp[b L+o(L)] with 0<=b<sigma/(2d),           (WFC4.3)

then the WFC2 nonlinear term decays at least at rate

    exp[-{theta/2-(1-theta)b}L+o(L)] ->0.

This follows since theta/(1-theta)=sigma/d. Thus a sufficiently small
power of 1/delta in the contact budget would already suffice; a
subexponential bound is a convenient stronger condition, not necessary.
No bound of either kind is proved here. This addendum improves the
quantitative permissible budget without supplying the missing transport
estimate or changing the actual spatial observation record.

## Sources and scope

Complete source inspected: `fiber_contact_upgrade_20261025.md`, Git blob
`4082553df2d24a8f364a9d041cf0308f36b2fc66`. WFC1 uses its essential-norm
repair, with a new double-good-annulus proof replacing the one-sided
good-set/linear-penalty estimate. The fixed-window source and the actual
bounded-total-tag likelihood theorem are used only in the explicitly
conditional WFC4 application. No full-target audit is claimed.
