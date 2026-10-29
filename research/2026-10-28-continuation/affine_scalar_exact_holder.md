# Exact Holder estimate when the coefficient has one affine spacetime argument

Date: 2026-10-28. Author: `/root/coupling`.
Status: complete proper-class candidate, independent interface audit
requested. Uses the repository's audited sharp-failure/martingale/label
reduction, the NDF theorem, and the separately audited vector-clock
estimate VCF. This does not resolve unrestricted spacetime dependence.

## ASC1. Statement and normalization

Retain the complete authoritative problem in `../../launch_message.txt`,
with all its definitions, classical-solution convention, exterior values,
bounded source, and requested interior estimate. Add the following extra
hypothesis: for fixed real a and b in R^d there is a Borel kernel kappa
such that, almost everywhere at equation bases and increments,

    K(t,x,v,v+w)=kappa(a t+b dot x,v,w).                  (ASC1.1)

The same increment-evenness and stable bounds hold. Then the exact
target's positive Euclidean Holder exponent and estimate hold with
constants depending only on d,s,lambda,Lambda, independent of a,b,kappa.
No numerical exponent is obtained by this compactness proof.

If b=0, this is the position-independent theorem XIH. If b!=0, rotate
space, velocity and increments together so b/|b| is the first coordinate
direction, and absorb the factor |b| into kappa's first argument. The
coefficient then has the form

    k(x1+c t,v,w),       c=a/|b|.                         (ASC1.2)

Under a kinetic dilation by r and a Galilean shift with velocity v0,
the new affine argument, after absorbing its scalar factor into k, is

    x1+c_r t,       c_r=(c+v0,1)/r.                     (ASC1.3)

Translations add only a constant to the first argument. Thus this
enlarged class is invariant under all sharp-failure rescalings, although
c_r can diverge. Rotations used to normalize different b's preserve
the target's balls, structural bounds, and norms. Treating unbounded
c_r is essential; autonomy by itself is not Galilean invariant.

## ASC2. The raw original-coefficient diagonal

Assume the asserted structural estimate fails. Use STF, STE, DSC,
ROR, MRP and LSP with the same quantitative inputs as XIH2--4. Retain
the original classical coefficients before each limit. Their global
extensions must be made as functions of the AFFINE coordinate Y=x1+c t
and velocity, with the even baseline outside the needed region. Do not
repair equation/source exceptional sets by changing coefficients on
arbitrary (t,x) sets: finite-interlacing phase absolute continuity pays
these sets, exactly as TBI/ROR and XIH3.

Small-increment replacement and removal of LSP's one fixed even finite
channel J(w) preserve (ASC1.2). Construct the finite-interlacing laws with
the separately marked J driver. The marked-count passage and

    Q_j=exp(qT)1_(N_j(T)=0) P_j

are exactly XIH4. Thus for each sharpness parameter alpha the LSP
residual law Q_alpha is a weak limit of actual residual finite-
interlacing Markov laws Q_(alpha,j) with affine coefficients. LSP then
gives Q_alpha converging, as alpha tends to zero, to an actual conservative
stable law Q with a nontrivial immutable spatial tag

    I=chi(t,X_t),        dt times Q almost everywhere.     (ASC2.1)

Choose a diagonal j(alpha) approximating Q_alpha in a metric for weak
convergence of tagged path laws. Denote its raw laws by Q_n and its
affine parameters by c_n. Then Q_n converges to the SAME final Q.
Only Q_n is claimed to be Markov and to have affine coefficients.
The limit Q retains the actual stable characteristics by the already
audited relaxed-control passage; no affine or Markov identification of
its coefficient is used. Pass to a subsequence so either c_n tends to
a finite c, or |c_n| tends to infinity.

Use the sign convention X'=V for the clock argument. The backward
realization X'=-V is changed to it by replacing velocity by -V, which
preserves evenness, stable bounds, and the affine coefficient class.

## ASC3. Common initial boxes and clock-law continuity

Fix an interior deterministic time t0. Actual tagged full phase support
(TFS), applied under either initial tag, gives positive mass in the SAME
arbitrarily small phase box around any prescribed finite (x_*,v_*).
Choose its boundaries with zero Q mass. Since V has no fixed-time jumps
and X is continuous, tagged state convergence allows restriction of Q_n
and Q to this common box at t0. These are unnormalized sublaws; their
positive limiting masses suffice. Initial conditioning preserves the
actual future characteristics. The raw restricted laws use their same
Markov continuation from the known starting state.

We will kill after t0 on leaving a velocity ball D=B_R(v_*). Choose R
from a small prescribed interval of radii with geometric margins. For
bounded c, put Y_t=X1_t+c t and let tau_y be its UNRESTRICTED first hit
of a prescribed plane y ahead of all starting positions, capped at a
fixed terminal time. This hit does not depend on R. The random quantity

    M_y=sup_(t0<=r<=tau_y)|V_r-v_*|

therefore has at most countably many atoms as a function of the radius.
Fubini in (R,y) permits one radius such that

    Q(M_y=R)=0 for almost every y                       (ASC3.1)

in the plane interval used below, for both tags and the initial box.
Also exclude planes equal to Y at a velocity jump with positive
probability: pathwise there are only countably many such values, so
Fubini excludes a null set of planes. On no-hit paths use the supremum
through the fixed terminal time.

Here is the needed convergence argument, rather than an appeal to
continuity of an unrestricted first hit on every path. If M_y<R and
the ball lies strictly inside {c+v1>0}, Y is strictly increasing up to
arrival and for a short interval afterwards. Uniform convergence of
positions and c_n->c gives convergence of the arrival times; the strict
velocity margin, absence of a jump at arrival, and Skorokhod convergence
give survival for large n. Conversely, if a subsequence of approximants
survives, its arrival times have a subsequential limit tau in a fixed
compact time interval. Uniform Y convergence and the positive lower
clock-speed bound imply that the limiting Y is strictly increasing on
this prefix and hits y at tau. Thus tau is its unrestricted first hit.
Matched Skorokhod velocities keep the limiting V in the CLOSED ball
through every earlier prefix; absence of a jump at arrival gives the
same at tau. Failure of strict limiting survival would therefore force
M_y=R, already excluded by (ASC3.1). This rules out false surviving
approximants, including on no-hit limiting paths.

The retained arrival variables (time and transverse position) consequently
converge for almost every y. Terminal times can be chosen with a buffer:
while alive, c+V1 has a fixed positive lower bound, so every retained
path reaches the prescribed plane before that terminal time.

For divergent c_n, at a fixed physical time t use
M_t=sup_(t0<=r<=t)|V_r| and choose a radius with Q(M_t=R)=0 for almost
every t. Skorokhod convergence and absence of fixed-time jumps give
survival convergence away from this equality. NMC4's deterministic
comparison, coordinatewise as in VCF3, gives convergence of killed
arrival-position measures to the actual fixed-time confined sublaw of Q.
This does not require that first-exit times themselves converge.

## ASC4. Finite c: smooth vector arrivals

Suppose c_n->c is finite. Choose v_*=(1-c)e1 and a small velocity ball
D around it so that, for all large n,

    0<m<c_n+v1<M<infinity,       v in D.

Choose the initial position box around x_* very small. For a plane y
slightly ahead of Y_(t0)=X1_(t0)+c t0, let the arrival vector be

    U_y=(tau_y,X_perp(tau_y)) in R^d.

For the raw law Q_n, inverse spatial-clock substitution gives velocity
generator k_n(y,v,w)/(c_n+v1) and transport

    F_n(v)=(1/(c_n+v1),v_perp/(c_n+v1)).                (ASC4.1)

It is a consistent Markov velocity family in clock y, since the original
kernel depends only on Y and V. On D the stable bounds and the C2 and
inverse-Jacobian bounds for F_n are uniform in n. VCF4 therefore gives
uniform Fourier decay, and hence smooth densities, for the killed U_y
laws. Conditional on the initial state, the elapsed clock length is
bounded below by a fixed positive number for y in a small plane interval.
Initial time and transverse position supply only unit Fourier factors.

By ASC3 the killed arrival measures converge for almost every y. Their
uniform integrable Fourier bounds pass to the limit, so BOTH tagged
killed arrival measures of Q have continuous, indeed smooth, densities
in U at these planes.

Visibility (ASC2.1) transfers to almost every plane without evaluating
an exceptional hitting-time trace. Before killing, dY=(c+V1)dt with
c+V1 bounded above and below. The one-dimensional change of variables
along each strictly increasing path and Fubini give

    I=chi(tau_y,y-c tau_y,X_perp(tau_y))                 (ASC4.2)

for dy times Q almost every retained arrival. Thus at almost every
plane the two smooth arrival densities are mutually singular.

## ASC5. The common open support of the retained arrivals

The following construction pays the overlap needed in ASC4. Take an
interior subball D' compactly inside D. The map F in (ASC4.1), with c
in place of c_n, is a local diffeomorphism there. From one known initial
state in the small common phase box, a controlled velocity path can
stay near its initial velocity for an arbitrarily short clock interval,
make one selected jump to any chosen value in D', and remain near that
value until arrival. The actual stable lower bound and the finite tube
construction NDF4 give positive conditional probability of every small
tube around this control, with all velocities inside D.

For a fixed positive clock length l, the principal arrival map of the
constant part is U0+l F(v), v in D'. Its image contains an open ball.
Shrink the common initial phase box, and make the initial transition
interval short, so a smaller open ball O is contained in the reachable
arrival region for EVERY initial state in that box. This follows either
from the inverse function theorem on a compact smaller subball or
directly from the explicit inverse v1=1/F1-c, v_perp=F_perp/F1.
The same holds uniformly for y in a sufficiently small open interval
of planes. All arrivals occur before the fixed terminal-time buffer.

For every nonempty open subset of O and every known initial state,
choose the target velocity in D' by this inverse map, and choose a
sufficiently thin actual tube. The conditional probability is positive;
on compact parameter subboxes it has a positive uniform lower bound.
Integrating over either positive initial tagged sublaw proves that
BOTH retained arrival measures have full support on O. This argument
uses only the actual stable characteristics of Q, not an affine or
Markov coefficient for Q. The geometric clock itself uses c+V1>0.

At a plane where ASC3--4 and label visibility all hold, the two
continuous densities are segregated but both have full support on O.
One density is positive on a nonempty open subball of O; full support
of the other gives a positive point there, and continuity gives an
open set where their product is positive. This contradicts segregation.

## ASC6. Divergent c: smooth confined fixed-time positions

Suppose |c_n|->infinity. Use a common initial phase box near (x_*,0)
and a fixed velocity ball B_R(0), with ample margins. On the raw laws
put z=t+X1/c_n. Its inverse has additive vector variable

    U_z=(c_n tau_z-c_n z,X_perp(tau_z))
       =(-X1(tau_z),X_perp(tau_z)).

VCF3 supplies uniform Fourier decay for this killed vector law, with
constants independent of c_n. The initial spatial-clock value differs
from t0 by O(1/|c_n|), uniformly on the restricted initial compact.
Hence every fixed z>t0 in a small time interval has a uniform positive
elapsed clock length. The arrival-to-fixed-time comparison in NMC4,
used coordinatewise, and ASC3's generic-radius selection show that
these laws converge for almost every z to the actual sublaws

    E_Q[1_(I=i, initial box,
                 sup_(t0<=r<=z)|V_r|<R) delta_(X_z)],

up to the harmless sign in their first coordinate. They have smooth
spatial densities by the uniform Fourier majorant. LSP visibility
makes these sublaws mutually singular at almost every such time.

Both have full support on a common open position ball. Indeed start
from the common tiny phase box, use a selected jump to an interior
velocity in B_(R/4), and retain a thin tube near that velocity for a
fixed short physical interval. Varying this velocity gives an open
ball of reachable positions, common to all initial states after the
initial box is shrunk. All these paths stay strictly inside B_R.
The actual stable tube bound pays positive mass under each tagged
initial sublaw for every open subset of that position ball. Choose a
time where the smooth-density, visibility and radius-continuity
properties all hold. The same continuity/full-support argument as in
ASC5 contradicts segregation.

## ASC7. Conclusion and precise scope

Both parameter subsequences are impossible. Therefore the assumed
failure family cannot exist. The same-time and temporal sharp-failure
bridge yields the exact target estimate under (ASC1.1), with structural
constants. The contradiction accommodates every finite limit of c and
the unbounded case, so no coefficient-covector parameter appears in
those constants.

In dimension one this includes every autonomous kernel k(x,v,w), as
well as arbitrary measurable k(x+ct,v,w) and the position-independent
class k(t,v,w). In higher dimensions it allows one affine scalar
combination of time and position; it does NOT allow arbitrary dependence
on all spatial coordinates, nor additional independent time dependence.
The unrestricted exact target remains open.

The raw diagonal and scalar killed-arrival passage are also independently
set out in `autonomous_one_dimensional_exact_holder.md`, ACH2--6; ASC3
uses the identical compact-arrival proof with a velocity ball and
vector arrival variables.

The reduction sources and their hashes are listed in XIH7. New analytic
dependencies are `coupling_nonlocal_doblin_fourier.md`,
`coupling_uniform_monotone_clock_fourier.md`, and
`coupling_nondegenerate_vector_clock_fourier.md`. This candidate requires
independent review of the original-coefficient diagonal, killed-arrival
passage, tag transfer, and common-support argument before promotion.
