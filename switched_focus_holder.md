# Hölder continuity for countably many prescribed kinetic focuses

Version SFH1, written by root on 2026-10-24. Complete proper-subclass
candidate; separate whole-candidate review requested. This is not a
solution of the unrestricted target. It permits arbitrary dimension and
every fractional order, but retains a closed-phase representation on
each time interval and a quantitative packing condition on those intervals.

The new occupation argument below uses the frozen CFO1–CFO6 theorem in
`closed_focus_occupation.md`, Git blob
`89101a60b6afba1373f5c74e6b8c69d73a740373`, whose complete separate review
is `closed_focus_audit.md`, `e1f3881c125b49de9600f0c2d4c68ed6b2ffe37e`.
The actual-kernel comparison and iteration are those of CFH2–CFH4 in
`closed_focus_holder.md`, `9469e7ea3ff07af47f8aba7eb3bd102eaa547081`.
No entropy or Fisher-information conclusion is needed for this proof.

## SFH1 — Exact additional assumptions and theorem

Fix the target parameters d>=1, sigma=2s in(0,2), lambda,Lambda. Fix also
0<theta<1 and A<infinity. Let {I_j} be countably many disjoint open
intervals in (0,1) whose union has full measure. Assume that, for every
interval J contained in (0,1),

    sum_j |J intersect I_j|^theta <= A |J|^theta.       (SFH1.1)

On I_j fix an arbitrary real focus T_j and an arbitrary Borel function
b_j(t,y,z), defined for all y in R^d and all nonzero z in R^d, even in z
and taking values in [lambda,Lambda]. For almost every physical time,
assume the target coefficient has the additional representation

    K(t,x,v,v+w)
      = b_j(t,x+(T_j-t)v,(T_j-t)w)|w|^(-d-sigma)
                   for t in I_j, t!=T_j.             (SFH1.2)

No additional hypothesis on f or h is imposed beyond the explicitly
used classical domain below. At the countable focus times and on the
remaining null set of times, any admissible target coefficient is allowed.

Then the target-shaped interior Euclidean estimate holds with alpha in
(0,1) and C finite depending only on d,s,lambda,Lambda,theta,A. The
constants are independent of the number of intervals, their locations,
their accumulation points, the real focuses, and every measurable
oscillation of the functions b_j. The solution and source may depend on
all variables and need not share any closed-phase structure.

The classical domain is local C1 in (t,x) and C2 in v, with those
derivatives continuous on compact interior sets, as in XH1/CB7. Exterior
receiving values are bounded measurable. Both norms on the right are
essential norms. This proof does not silently extend to an interpretation
of classical solution allowing only conditionally convergent principal
values without the stated local second-difference control.

## SFH2 — One actual cutoff process and a uniform piece estimate

Extend each b_j globally in its phase variable as already assumed, and
define the represented coefficient globally in (x,v) on its interval.
At exceptional times use lambda. For each delta>0 use the single physical
cutoff k_delta=lambda for |w|<delta, and the represented coefficient
otherwise. A full additive lambda-stable driver and an independent
finite proposal process with intensity

    (Lambda-lambda) 1_(|w|>=delta)|w|^(-d-sigma)dw dt

construct one actual process on (0,1), with dX=Vdt. Accept proposals with
probability (k-lambda)/(Lambda-lambda), omitting the residual if the two
ellipticity constants agree. The proposal rate is uniformly finite on
bounded time intervals. There is no restart or limiting concatenation
at accumulation points of the partition. The countable piecewise Borel
coefficient defines the ordinary measurable acceptance recursion.

Start at any deterministic time s and phase point, and fix a later
time s+T<=1 with T<=1. For a Borel projected set E contained in
J x R^d, J=(s,s+T), put

    L_j=|J intersect I_j|,   e_j=|E intersect (I_j x R^d)|,
    D=d(1+sigma)/sigma,    a=1/(D+1).

Ignore zero-length intersections. Each remaining intersection is an
interval, on which the actual initial law is arbitrary. CFO4.4, uniform
in every deterministic initial phase point, holds also for this initial
law by averaging. Its time-occupation consequence CFO5.1 gives, for
every 0<epsilon<=1,

    M_j := E integral_(J intersect I_j) 1_E(t,X_t)dt
          <=3 epsilon+C epsilon^(-D)e_j.              (SFH2.1)

Here the removed layers are relative to that intersection's left
endpoint and the prescribed focus T_j. It is immaterial whether the
focus lies inside the interval. The estimate is conditional on the
actual complete state at the left endpoint and then averaged. Future
drivers after that deterministic time are independent of the past.

Together with M_j<=L_j, optimization yields

    M_j <= C min(L_j,e_j^a).                          (SFH2.2)

For 0<e_j<=1 choose epsilon=e_j^a; for e_j>1 use L_j<=1;
for e_j=0 send epsilon to zero. In particular every projected null set
has zero occupation on every piece. The complement of the intervals
has zero physical-time measure and hence contributes nothing.

## SFH3 — Summation and the normalized occupation modulus

For nonnegative u,v and 0<theta<1,

    min(u,v)<=u^theta v^(1-theta).

Apply this to SFH2.2 and use e_j<=|E|. By Tonelli and SFH1.1,

    E integral_J 1_E(t,X_t)dt
      <= C sum_j L_j^theta e_j^[a(1-theta)]
      <= C A T^theta |E|^[a(1-theta)].                (SFH3.1)

This proof first covers finite |E|; infinite |E| is handled by the
trivial bound T. It also proves that completed Lebesgue representatives
give the same occupation, using the preceding null-set conclusion.
Killing at any exit or other stopping time only decreases the integrand.
One can improve the exponent by using a common removed time-layer
width epsilon on every piece. The union of the initial and focus
layers on piece j has length at most min(L_j,3epsilon), and hence at
most 3 epsilon^(1-theta)L_j^theta. At all remaining times the spatial
density is at most C epsilon^(-D). Therefore

    E integral_J 1_E(t,X_t)dt
      <=3 A epsilon^(1-theta)+C epsilon^(-D)|E|.

For 0<|E|<=A choose epsilon=(|E|/A)^[1/(D+1-theta)]; for
larger sets use the trivial bound one. (The nonempty partition gives
A>=1.) Thus the normalized projected-occupation premise holds with

    Omega(u)=min(1,C A^[D/(D+1-theta)] u^eta),
    eta=(1-theta)/(D+1-theta)>0.                      (SFH3.2)

It is uniform over all deterministic starting times and phase points,
all cutoffs, all admissible pieces and all their accumulation points.
No fixed-time spatial density at a focus is asserted. No uniform
integrability of the full phase-space law is used.

## SFH4 — Reversal, scaling and a.e. source comparison

Reflect physical time and velocity by r=t0-t, V=-v, W=-w. The new focus
is T'_j=t0-T_j, since

    x+(T_j-t)v=x+(T'_j-r)V,
    (T_j-t)w=(T'_j-r)W.

The reflected coefficient remains of the form SFH1.2. Interval lengths
and intersection lengths are unchanged, so the packing constant is A.
This proves SFH3 for the backward comparison process as well.

For a Galilean kinetic change with scale rho<=1,

    t=t0+rho^sigma tau,
    x=x0+rho^sigma tau v0+rho^(1+sigma)X,
    v=v0+rho V,  w=rho W,

the new focus is (T_j-t0)/rho^sigma and the phase identity is

    x+(T_j-t)v=x0+(T_j-t0)v0
      +rho^(1+sigma)[X+((T_j-t0)/rho^sigma-tau)V].

The increment has the same common phase scale. These changes are absorbed
in a new b_j with the same ellipticity and evenness. The global cutoff
becomes delta/rho. Both sides of SFH1.1 scale by rho^(-sigma theta),
so A remains unchanged on every rescaled comparison interval whose
original interval is inside (0,1). This is precisely the situation in
the interior iteration.

Choose Borel representatives, symmetrize and clip the b_j if necessary.
Fubini preserves the collision equation at almost every base. For each
fixed cutoff, the full phase-space endpoint law at positive elapsed
time is absolutely continuous: condition on the complete finite proposal
configuration, and after its last proposed time the remaining independent
integrated stable baseline has a joint density. The last proposal is
strictly before the deterministic endpoint almost surely. Averaging
proves the claim even for position-dependent acceptance. Consequently
the full and stopped spacetime occupation avoid the a.e. exceptional
sets of the repaired source equation from every deterministic start.

Use the actual-kernel comparison of CFH3/XH4. In normalized coordinates
put g=1+/-u+H(t+1), with H the essential source bound, and choose a smooth
nonnegative velocity cutoff chi equal to one on all comparison velocities
and supported in the classical region. Since g>=0 globally in velocity,
G=chi g satisfies TG-L_kG>=0 a.e. on comparison bases. On their compact
set the classical second differences give

    |L_(k_delta)G-L_kG|
       <=C(Lambda-lambda)||D_v^2 G||_infinity
                                  delta^(2-sigma)=e_delta ->0.

Thus G_delta=G+e_delta(t+1) is a nonnegative a.e. supersolution for
the actual cutoff process. Qualitative null-set avoidance just proved
and the stopped classical jump formula give comparison from every
interior start. Nonnegative spatial cutoffs equal to one on the geometry
justify the testing globally. Overshoots retain nonnegative values.
The derivative constant depends on the fixed test, but is sent to zero
before taking the uniform conclusion. No extremal kernel is selected;
such a selection need not preserve the prescribed closed-phase pieces.

## SFH5 — Oscillation reduction and Hölder conclusion

The verified CB2–CB5 confinement, open-box support, Markov restart and
large-set hitting argument applies to the actual cutoff process, using
SFH3's uniform modulus and SFH4's supersolution comparison. Its constants
may now depend on theta,A as well as the ellipticity parameters, and
are independent of delta. Let delta decrease to zero for each fixed
test. CB6 then gives the one-scale oscillation reduction for this class.

The nonlocal tail clipping in NB2 changes the source, not the coefficient.
SFH4 proves that every Galilean and kinetic rescaling preserves the
coefficient class and its quantitative packing bound. The NB2 iteration
therefore gives an intrinsic exponent beta0 in(0,min(1,sigma)) and its
ordinary Euclidean conversion alpha=beta0/(1+sigma). The fixed interior
covering yields

    ||f||_(C^alpha((1/2,1) x B_(1/2) x B_(1/2)))
      <=C (||f||_(L^infinity(D))+||h||_(L^infinity(Q))). (SFH5.1)

This is an actual proper-subclass estimate, with constants depending only
on d,s,lambda,Lambda,theta,A. It uses no limiting construction of the
rough full-rate process.

## SFH6 — Examples and limitation

Consecutive intervals decreasing geometrically toward one endpoint,
with lengths L_(j+1)<=r L_j for a fixed r<1, satisfy SFH1.1 with
A=2+(1-r^theta)^(-1). Any test interval meets at most two pieces only
partially; the complete intervening pieces form a geometric sum starting
at a length no larger than the test interval. The same bound covers an
infinite tail ending at the accumulation point. Adding a bounded number
of exterior intervals adds at most that number to A. This includes
countably many independently chosen focus parameters and arbitrary
phase coefficients. No alignment of the focuses with interval endpoints
is required.

For N equal pieces filling a test interval the packing quotient is
N^(1-theta). Thus the theorem does not give uniform constants for
unrestricted increasingly rapid switching. A general target kernel
need not admit any of the displayed closed-phase representations at
all. Neither that obstruction nor the dependence on A is removed here.
The exact unrestricted target, including its original quantifiers,
remains unresolved.
