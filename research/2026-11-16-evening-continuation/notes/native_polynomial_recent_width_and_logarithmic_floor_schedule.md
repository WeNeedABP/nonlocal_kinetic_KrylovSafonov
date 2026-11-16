# Polynomial recent widths are compatible with the native fine budget

Date: 2026-11-16 UTC. Author: `/root/native_information`.
Identifier: **PRS26**, version 1.
Status: complete conditional parameter lemma; independent audit requested.
This note pays RATE costs only. It supplies neither the actual source
inequality nor compatibility of a weak spatial test with the HVR loss.

Root pointed out that a polynomial error need not be discarded because
the recent source carries 1/h: GAC requires the logarithmic floor Z to
tend to infinity, with no prescribed speed. The exact GAC/RPI statements
indeed permit the schedule below. The older displayed choice
h=sqrt(alpha)exp(-2Z) was sufficient, not a necessity.

## 1. Exact premises retained from GAC, RPI and HVR

Let d be the deterministic native small parameter (alpha in those
sources), after native errors are sent to zero in their prescribed order.
For EACH d choose all floors and the single recent width before the
classical/exit limit. A finite-stage error C d+e_j is then passed to its
limit at that fixed choice; h is not fitted to a trajectory or profile.

Let G(z)>=1 be the fixed continuous nondecreasing amplification of
GAC5, and suppose its reciprocal integral

    H_G(Z)=int_(z0)^Z dz/G(z) -> infinity.                 (PRS1)

Retain the actual native product coarse face and product fine budget
RPI16 on z0<=z<=c_*/d. For a single deterministic h constant along
each whole characteristic, the relevant uniform estimates are

    ||P_h-R||_(colored TV)<=C h/tau,        h<=tau,
    H_physical(nu_h)<=C B(P_h)+C h/tau^2,
    int_(z0)^Z int_L B(P_h)<=C+C h/tau_min,
    tau_min=exp(-Z).                                    (PRS2)

The harmonic true-variance replacement adds at most C d Z to the
fine integral, and at most C d to the initial coarse face. Its
location-weighted physical error is at most C d Z G(Z), by HVR21's
same-law Tonelli argument. If the older native error measure of
total mass C sqrt(d) is also retained, its worst amplified cost is
C sqrt(d)G(Z).

Assume a NEW error has actually been identified in the needed signed
ledger, with complete norm/measure cost at most

    C h^(-1) d^p [log(e/d)]^A tau_min^(-M),
    p>0, A>=0, M>=0 fixed.                              (PRS3)

The power M may encode a proved finite inverse-copy-scale cost of
the compatible test. PRS3 is a premise, not a consequence of having
a weak spatial bound for a different test or a different propagator.

## 2. One explicit simultaneous choice

Put p0=min(p,1/4), and choose

    b=p0/2,
    c=p0/[8(M+2)],
    epsilon=p0/8,
    h_d=d^b.                                            (PRS4)

Let Z_cross(d) be the first z>=z0 at which G(z)=d^(-epsilon),
or infinity if this level is never attained. For all sufficiently
small d set

    Z_d=min(c log(1/d), Z_cross(d)),
    tau_min=exp(-Z_d).                                  (PRS5)

Both terms in the minimum tend to infinity, since G is finite on
each fixed compact interval. Hence Z_d->infinity, while

    Z_d<=c log(1/d)<=c_*/d,
    G(Z_d)<=d^(-epsilon),
    tau_min>=d^c,
    h_d<=tau_min^2<=tau_min                              (PRS6)

for small d. The stronger h_d<=tau_min^2 follows from 2c<b;
only h_d<=tau_min is needed for the displayed RPI comparison.
The same h_d is used for all horizons and all birth fibers.

## 3. Every stated rate tends to zero

The extra recent fine-budget term is

    h_d/tau_min<=d^(b-c)->0.

The amplified physical error is bounded exactly by

    int_L int_(tau_min)^L G(log(1/tau)) C h_d/tau^2
        <=C G(Z_d)h_d/tau_min
        <=C d^(b-c-epsilon)->0.                         (PRS7)

The harmonic replacement errors are at most

    C d Z_d <=C d log(1/d),
    C d Z_d G(Z_d)<=C d^(1-epsilon)log(1/d),             (PRS8)

and the optional older native measure costs at most
C d^(1/2-epsilon). All vanish with the explicit PRS4 parameters.

After GAC's worst-case amplification, PRS3 costs at most

    C d^(p-b-cM-epsilon)[log(e/d)]^A ->0.                (PRS9)

Indeed b+cM+epsilon<3p0/4<=3p/4, so the exponent is strictly
positive. Any additional fixed finite power of log(1/d) is harmless.
The same calculation pays a finite list of power errors after taking
p to be the smallest positive exponent and M the largest proved
test-loss exponent.

Finally PRS1 and Z_d->infinity imply H_G(Z_d)->infinity. The final
GAC averaging still gives its fine contribution C/H_G(Z_d)->0.
For borderline iterated-log clocks this may be extremely slow,
but it remains a limit. No positive lower growth rate for Z_d is
required by GAC's contradiction.

## 4. Scope of the parameter lemma

The following obligations do NOT follow from this schedule:

- The residual must satisfy the actual source/current measure
  inequality on this SAME h_d-family. In particular its remaining
  nonnegative A-clock must be uniformly tight as GAC requires.
  A hidden 1/h_d contribution to that clock cannot be called fixed.
- HRC's proved reference expression has a spatial L2-density plus
  small-measure error. Applying it to HVR's actual velocity-dependent
  loss requires the missing propagator and test interface. A finite
  number M for that interface must be proved, not presumed.
- The main immutable-bit reset source still needs a favorable bound.
  Merely making U-versus-I replacement errors small does not pay it.
- An error that is only weakly small is not automatically a positive
  error measure in GAC9. Its actual use in the signed ledger must
  be justified before PRS3 is invoked.

What the lemma decides is narrower and useful: a fixed positive
power d^p, even after ONE inverse recent width and a fixed finite
inverse-copy-scale loss, is compatible with the native integrated
fine budget and reciprocal-divergent amplification. The factor 1/h
by itself is therefore not an obstruction to using such an error.

## Exact sources read and checked

- GAC v2, `research/2026-11-10-transport/notes/integrated_fine_budget_and_general_amplification_criterion.md`,
  blob369338011ea2f0a62edd4920776cbb9245f73264, read completely.
  GAC7,9,10--15 supply the divergence, weighted errors and good-horizon
  truncation. GAC11 is one sufficient cap choice, not a fixed speed.
- RPI, `research/2026-11-13-continuation/notes/product_posterior_scores_and_actual_pure_recent_current.md`,
  blobc97e547dc218923932421673fae4909986dfd7c8, read completely.
  RPI3,15,16,18--19 give all h-dependent quantities used in PRS2,7.
- HVR v1, blob39f5d7e13dbbb32466bbae912a7c1c5a05834c14,
  HVR5,9,20--21: the same harmonic-field true-variance errors.
- HRC26 v2, blob0a12c595b610ba8856590a6c7d8e90faf0b50009:
  motivates the concrete power-error question while retaining its
  actual-leg and full-loss-test obligations.

This is a parameter reconciliation of established conditional
interfaces, not a new native source inequality or target theorem.
