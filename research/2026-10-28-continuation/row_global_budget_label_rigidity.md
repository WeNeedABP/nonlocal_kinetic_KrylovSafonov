# Global row square budgets exclude an immutable spatial label

Date: 2026-10-28. Author: `/root/row_budget`.
Status: written auxiliary candidate; separate reconstruction requested.
This is not a proof for unrestricted kernels. Its analytic input is the
saved actual-law entropy theorem EAD, including its stated source checks.

## RGL1. Actual-law statement

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, D<infinity and T>0.
Let X'=V and let V have no continuous martingale part, zero drift under
symmetric truncation, and predictable even jump multiplier k_t(w) in
[lambda,Lambda], relative to nu(dw)=|w|^(-d-sigma)dw. Assume the law is
conservative and has a finite initial beta moment for some
0<beta<min(1,sigma). Suppose there is ONE deterministic even a(w) in
[lambda,Lambda] such that, for dt times P-almost every (t,omega),

    integral |k_t(w)-a(w)|^2 |w|^(-d)dw <= D.       (RGL1.1)

The integral is over ALL nonzero increments. No state-Markov property,
uniqueness in law, or differentiability of the coefficient is assumed.

Then there cannot exist an initial binary variable I with both
probabilities positive and a Borel chi:[0,T] x R^d -> {0,1} satisfying

    I=chi(t,X_t), dt times P-almost everywhere.       (RGL1.2)

The same conclusion holds with X'=-V by reflection. This excludes the
LSP obstruction inside the global-row-budget class. The unrestricted
target does not imply RGL1.1.

## RGL2. Entropy survives actual conditional restart and dilation

Apply EAD with the rank-one factor a(w), b=1, c=a, and remainder
r_t(w)=k_t(w)-a(w). Its actual remainder energy on a horizon H is at
most C H D, since

    min(1,|w|^sigma) nu(dw) <= |w|^(-d)dw.

Conditional state averaging, if needed for EAD's notation, replaces
r by E[r_t(w) | t,X_t,V_t] and does not increase its square budget:
conditional Jensen and Tonelli prove this simultaneously on a countable
exhaustion of increment annuli. The averaged total coefficient retains
the same bounds. Thus EAD gives an actual full-phase occupation density
and its L log L bound. This does not assert endpoint densities.

The same statement applies under a regular conditional law given the
complete past at a deterministic restart time s. The future compensated
smooth-test martingales remain martingales under almost every such
conditional law: verify the identities on rational times and a countable
smooth test core, then disintegrate. The pointwise row constraint persists
by conditional Fubini. No Markov restart assumption is required.

For a kinetic dilation about (s,x0,v0) of velocity radius r, the new
control is k_{s+r^sigma t}(r w) and its baseline is a(r w). The logarithmic
measure is dilation invariant, so the global budget remains D. Starting
in a fixed normalized compact phase box gives one uniform initial moment.
EAD therefore supplies a nondecreasing modulus Omega(q)->0 such that
for any Borel phase-spacetime set A in a normalized finite horizon,

    E integral 1_A(t,Z_t)dt <= Omega(|A|).             (RGL2.1)

This also holds for occupation stopped in the normalized comparison box,
by domination. One explicit choice at small q is

    Omega(q)=C sqrt(q)+C/log(1/q),  Omega(0)=0.

The constant is uniform in the control, baseline a, radius r and compact
normalized starting state. After conditioning on I=i, the same conclusion
holds (using the branch's finite initial moment); I is initially known
so conditioning does not alter jump compensators. Uniform estimates after
a compact-state restart do not depend on the branch probability.

## RGL3. Positive-volume spacetime sets are accessible in occupation

We prove the needed form of irreducibility directly. Let E be a Borel
subset of (t1,t2) x R^d, with |E|>0 and 0<t1<t2<T. Starting from ANY
initial law in the class, its actual occupation of E is strictly positive:

    E integral_(t1)^(t2) 1_E(t,X_t)dt > 0.             (RGL3.1)

It suffices to restrict E to a bounded spatial region of positive measure.
Use differentiation by the anisotropic boxes

    C_r=(t0-r^sigma,t0+r^sigma)
                       x B_(r^(1+sigma))(x0).

At almost every point of E, |C_r\E|/|C_r| tends to zero. For completeness,
these boxes form a differentiation basis: dilations have fixed powers
sigma and 1+sigma, equal-radius intersecting boxes engulf one another
after a fixed enlargement, and their volume scales as
r^[sigma+d(1+sigma)]. A greedy disjoint-ball selection gives the usual
weak (1,1) maximal bound, and approximation by continuous functions gives
Lebesgue differentiation. No arbitrary-eccentricity rectangle theorem is
being used.

Fix a density point strictly inside (t1,t2), and choose r small. Put the
velocity center v0=0; this is permitted because E is a position-time set.
Inside C_r choose a fixed proportional early-to-late time subinterval
[s,s+theta r^sigma] and central spatial and velocity balls. Their scaling
constants are fixed before r. There is a structural theta>0 and central
half-ball start region U_r for which the probability of remaining inside
the chosen spatial ball and velocity ball until this horizon is at least
3/4. Here is the elementary estimate: splitting velocity jumps at a fixed
fraction of r bounds the large-jump probability by C theta; the truncated
small-jump maximal L2 bound is C theta r^2. On the complementary event
the velocity error stays within its margin; theta small also keeps the
transport displacement within its margin. All estimates are conditional
on the actual past and use only evenness and the stable upper bound.

The whole successful phase trajectory lies in C_r x B_(C r). Hence,
conditionally on any history with Z_s in U_r,

    E integral_s^(s+theta r^sigma) 1_E(t,X_t)dt
       >= (3/4)theta r^sigma
          - r^sigma Omega(C |C_r\E| / r^[sigma+d(1+sigma)]).
                                                               (RGL3.2)

The error is RGL2.1 applied to (C_r\E) times the fixed normalized velocity
ball; stopping first at the enclosing spatial/velocity boundary only
decreases that error. The lower term uses occupation up to this stopping
time and the event of no exit. Density permits r small enough that the
error is at most theta r^sigma/4. The conditional lower bound is then
theta r^sigma/2.

It remains to enter U_r at the deterministic time s. Choose a compact
set of initial phase states with positive initial probability. The
finite-jump support argument CB2, whose likelihood and small-jump proof
use only predictable elliptic characteristics, gives a strictly positive
probability of Z_s in U_r from this compact set. Its control paths may
use a large bounded ambient box, since the present law is whole-space
and conservative. The constants may depend on r,s and the compact set;
only positivity is needed. Conditioning at s and applying RGL3.2 proves
RGL3.1. This use of CB2 does not invoke a common Markov transition law.

## RGL4. The label contradiction

Condition on I=1. RGL2 gives an absolutely continuous phase occupation on
every positive subinterval. Its spatial projection is absolutely
continuous as well. By RGL1.2 it is carried by E={chi=1}, and its mass on
(t1,t2) x R^d is t2-t1. Therefore E has positive Lebesgue measure there.

Now condition on I=0. This branch obeys the same global-budget class,
without requiring its conditional state-averaged coefficient to equal
that of the other branch. RGL3 implies strictly positive occupation of E.
But RGL1.2 says its occupation of E is zero. This is the contradiction.

The argument uses neither density positivity at a fixed endpoint nor
ordinary-coordinate L2 mass/current densities. Its decisive extra premise
is the restart- and scale-uniform actual entropy furnished by RGL1.1.

## RGL5. Remaining row-window interface

For controls with bounded square mass only on each logarithmic window of
one long finite length, the total budget may be infinite. RGL1 cannot be
applied directly. Increasing-window compactness can retain a global budget
in relaxed actual-control limits; that fact is isolated in the companion
row-window compactness note. To deduce a new classical Holder theorem one
must still construct the sharp failure family inside those original row
classes, or prove a class-preserving constrained viscosity approximation.
The unrestricted TVA used in MRP is not automatically class preserving.

Sources used: entropy_approximation_square_dini.md (EAD),
conditional_holder_bridge.md (CB2 only), and
limiting_spatial_label_partition_20261027a.md (application context).
