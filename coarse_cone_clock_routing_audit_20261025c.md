# Independent audit: coarse-cone clock routing

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen source, provenance, and verdict

The complete reviewed source is `coarse_cone_clock_routing_20261025c.md`,
frozen Git blob `3d9d43aebae0fff275c77ad4981e78c4691cb8cb`, verified from
the local bytes with `git hash-object --no-filters`. The exact kinetic
target in `launch_message.txt` and the already reviewed PWR clock-test
interface provide the comparison scope. No external theorem beyond
elementary Poisson compensation, change of variables for monotone
absolutely continuous curves, and BV variation is required here.

The reviewer reconstructed the actual selected flow, mode-resolved weak
equation, occupation meet estimate, signed BV bounds, and fixed-bin lower
density directly from the frozen source. No confidence verdict was
inherited, no source edit was requested, and no shared checkpoint was
modified.

**Verdict: NO_GAP_FOUND for the exact finite-switch auxiliary example.**
It disproves an inference from the listed coarse data to uniform joint
clock-position overlap. It is not a counterexample for two labels sharing
the same transport fields, for the full stable kinetic process, or for
the original Holder estimate. The use of different transport fields for
the two labels is essential and explicitly disclosed.

## 1. The specified Borel flow exists and is a semigroup

Let k(y) be the unique integer whose half-open cell contains y. This is
a Borel function. In that cell the relative position moves linearly
toward k epsilon with speed r, and remains there after arrival. For every
h>=0 the formula for Phi_h is consequently Borel jointly in (h,y).

The path remains in its original half-open cell at all positive times.
At a left cell endpoint it immediately moves into the assigned cell;
it never crosses its attracting center or enters another cell. Its cell
index is therefore unchanged by Phi_h. Applying the formula twice gives

    Phi_h(Phi_l(y))=Phi_(h+l)(y).

Its time derivative equals b_epsilon at all times except possibly the
single capture time, which does not affect the almost-everywhere ODE.
At the center the prescribed drift is zero. At a repelling cell boundary
the stated choice selects one valid forward branch. The source claims
this particular semiflow, not uniqueness of all discontinuous ODE
solutions, and that is sufficient. The largest distance to the selected
center is epsilon/2, so the maximum capture time is exactly bounded by
epsilon/(2r).

For a fixed mode j and label i, the physical flow from time s and state x
is

    x_t=c_j t+theta_i
          +Phi_(t-s)(x-c_j s-theta_i).

This is a Borel time-inhomogeneous flow with the cocycle property.
Its velocity lies in the displayed positive or negative cone. Interspersing
these flows with a finite number of rate-q Poisson events and independent
fair receiving modes defines the claimed actual piecewise deterministic
Markov law. Its position paths are continuous and absolutely continuous;
the discrete mode paths have finitely many jumps on a finite interval.
Events which reselect the same mode cause no difficulty.

## 2. The mode-resolved transport equation is exact

For a smooth compactly supported pair of tests phi_j(t,x), the pathwise
chain rule between Poisson events gives the drift

    partial_t phi_j+a_(i,j) partial_x phi_j.

At an event, conditional expectation of the increment is

    (phi_++phi_-)/2-phi_j
       =(phi_(-j)-phi_j)/2.

Poisson compensation therefore gives the generator switching rate q/2
between distinct modes. Taking expectations yields exactly

    partial_t p_(i,j)+partial_x(a_(i,j)p_(i,j))
       =(q/2)(p_(i,-j)-p_(i,j)).

This calculation is valid for measure-valued p, including mass on moving
grid lines. The Borel coefficient is evaluated in its explicitly prescribed
representative along the paths; no spatial derivative or Jacobian of the
flow is required. Adding q p_(i,j) to the left gives q rho_i/2 on the right,
as stated. Thus the example retains exact cooperative switching rather
than only a one-sided distributional inequality.

## 3. Concentration on staggered grids and the occupation meet

Following initialization and every Poisson event, at most delta_epsilon
time is spent before reaching the current moving grid. Once captured, the
path stays on that grid until the next event. The union E_i includes the
grids of both modes, so this argument only overestimates time outside E_i.
For every realization,

    integral_0^T 1_(E_i^c)(t,X_t)dt
        <=delta_epsilon(N_T+1).

Taking expectation, E N_T=qT, proves CCR2.1 including its constant.

The same-mode grids of the two labels differ by epsilon/2 modulo epsilon
and are disjoint. Equating opposite-mode grid lines gives
2t in epsilon(Z+1/2). Their intersection is therefore contained in
countably many time slices. The time marginal of either nu_i is exactly
Lebesgue measure on [0,T], since the law is conservative and nu_i is dt
occupation. Consequently both measures assign zero mass to E_0 intersect
E_1.

For any common submeasure m, its mass on E_0 is at most nu_1(E_1^c), and
its mass on E_0^c is at most nu_0(E_0^c). Summing gives

    mass(m)<=2 delta_epsilon(qT+1)
             =epsilon(qT+1)/r.

The same bound applies to the maximal common measure and to either
clock-bin restriction. No density with respect to dt dx was used. The
position bound follows directly by integrating |a_(i,j)|<=1+r, so the
vanishing overlap is obtained in one fixed bounded spatial range.

## 4. The complete signed BV clock-test family is uniform

On a constant-mode time interval the path is strictly monotone in x and
has at most two affine pieces: one before capture and one after capture.
The absolute speed on every piece is at least 1-r. The change-of-variables
density of its signed clock occupation is psi(t(x))/|speed| on the image
of that piece.

For a whole mode interval the spatial images of its two pieces are
disjoint except for an endpoint. Thus its density is bounded almost
everywhere by ||psi||_infinity/(1-r), even if psi is signed. There are
N_T+1 such intervals. Averaging their densities proves CCR3.1.

On one affine piece, the interior variation of the density is at most
TV(psi restricted to that time interior)/(1-r); orientation reversal in
the negative cone does not change variation. Extending the piece density
by zero costs at most two endpoint jumps, each bounded by
||psi||_infinity/(1-r). There are at most 2(N_T+1) pieces. The variations
on their disjoint time interiors sum to at most TV(psi), so a concrete
bound is

    ||D m_(i,psi)||_TV
      <=[TV(psi)+4(qT+1)||psi||_infinity]/(1-r).

This implies CCR3.2 with a constant depending only on r. Deterministic
jumps of a BV clock test at splitting times cause no missing term:
endpoint values are irrelevant to dt occupation, and the piece endpoint
cost already covers the variation of the zero extensions. BV compactness
or direct averaging of their derivative measures supplies the expected
density and derivative. Finally,

    ||m_(i,psi)||_L1<=integral_0^T |psi(t)|dt
                       <=T||psi||_infinity,

which proves the stated signed L1 bound. There is no factor proportional
to the number of microscopic lattice cells in any of these estimates.

## 5. The fixed-bin lower density and all constants

For T=3 the event has precisely one Poisson event, in a window of length
1/10, with a fair receiving choice of +. Its probability is

    exp(-3q) q (1/10)(1/2)=q exp(-3q)/20.

The law of these events and marks is identical under both labels and is
independent of the position routing.

On any one mode interval, the relative-flow displacement Phi_h(y)-y
has absolute value at most epsilon/2, whether or not capture has already
finished. On the event G there are two nominal flights before any time
t in J. Hence

    X_t=t-2S+e_t,     |e_t|<=epsilon.

Since S belongs to [0.95,1.05] and epsilon<=0.1, at t=1.5 this is at most
1.5-1.9+0.1=-0.3; at t=2.5 it is at least
2.5-2.1-0.1=0.3. The entire bin follows the sole switch, so it stays in
the positive cone with speed between 1-r and 1+r. It crosses every point
of I=[-0.1,0.1]. For every Borel B contained in I, substitution on this
strictly monotone absolutely continuous leg gives

    integral_J 1_B(X_t)dt
       =integral_B 1/a_(i,+)(t(x),x) dx
       >=|B|/(1+r).

This applies to arbitrary Borel sets, not merely intervals or open sets.
Taking expectation on G gives exactly CCR4.2. The constants p, |I|,
|J|, r, and the BV bounds remain fixed as epsilon tends to zero.

## 6. What the example retains and what it does not

It retains two fixed separated velocity cones, the same strictly positive
constant Poisson reset rate and receiving-mode law for both labels, exact
cooperative transport equations, bounded paths, a uniform bounded linear
map from BV clock tests into spatial BV densities, and a common spatial
lower density within a fixed clock bin. Yet its joint clock-position
occupation overlap tends to zero.

The measures nu_i in the statement are dt occupations of the entire
finite-switch paths. They are not asserted to be first-successful-reset
observation laws. A first-reset interpretation would require an additional
observation construction and its own calculation. The source does not
make that stronger identification. The comparison with PWR concerns the
type of BV clock-test information and the finite-bin marginal information.

For these occupation measures, the loss of overlap also excludes an
automatic positive averaged conditional clock affinity on a common
spatial submeasure of fixed positive mass. Indeed disintegrate the two
bin laws and restrict both spatial marginals to the common submeasure
m. The resulting joint measures each have mass kappa=mass(m), are
dominated by the corresponding occupations, and therefore have meet
mass O(epsilon). Their Hellinger affinity is bounded by

    sqrt(meet_mass * (2 kappa-meet_mass)),

by writing the product of the densities as their minimum times their
maximum and applying Cauchy--Schwarz. This tends to zero, and equals
the integral against m of the conditional clock affinities.

The lost microscopic relation is substantial: a_(0,j) and a_(1,j) are
different coefficient fields. The mode j is a coarse label with nominal
velocity c_j, not the full physical kinetic velocity; equality of the
initial position and mode does not assert equality of those actual
label-dependent velocities. There is no common stable velocity jump
kernel, no stable lower bound for infinitely many small jumps, and no
full kinetic moment hierarchy. The construction therefore establishes
only the advertised obstruction to a reduction which discards those
relations. It provides neither a counterexample to common-field cone
transport nor an admissible counterexample to the original target.
