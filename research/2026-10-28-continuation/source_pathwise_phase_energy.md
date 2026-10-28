# The supercritical phase-energy estimate also holds along almost every path

Date: 2026-10-28. Author: /root/l1_quantile.
Status: complete strengthening of SPE; independent audit requested.
Input: source_supercritical_phase_energy.md, frozen Git blob
949229a264af502508ae6230ff7a87a02d079adf.

## PPE1. Statement

Assume exactly SPE1, in particular 1<sigma<2, and write

    alpha=sigma-1+1/sigma>1,
    L_omega=integral_0^T delta_(X_t(omega),V_t(omega)) dt.

For every 0<c<C<infinity and every 0<q<alpha,

    E I_q(1_{c<=v<=C} L_omega) < infinity.                (PPE1.1)

The same holds on negative velocity bands. Consequently, almost surely,
the individual phase-path occupation L_omega is carried by a countable
union of compact pieces whose restrictions have finite q-energy, for
any one fixed 1<q<alpha. It therefore annihilates every phase set of
Hausdorff dimension at most one. The null-set conclusion holds for
each realized occupation measure, and hence simultaneously for all
such sets, even sets chosen after observing that path.

This statement concerns occupation time on the phase path, not its
entire image. It does not exclude isolated visits to a low-dimensional
set or assert a fixed-time phase density.

## PPE2. Conditional form of the SPE estimate

The proof of SPE2--5 works conditionally after any deterministic time
s (indeed any stopping time), with exactly the same structural
constants and remaining horizon bounded by T. It gives, for every
F_s-measurable finite phase center Z=(Z_x,Z_v),

    E[integral_s^T 1_{c<=V_t<=C}
             1_{|(X_t,V_t)-Z|<r}dt | F_s]
        <= A r^alpha,                    0<r<=1.        (PPE2.1)

To check the two additional points relative to the frozen source:

* The inner/outer velocity excursion construction can be restarted
  at s, including an immediate start if V_s is already in [c,C]. Its
  conditional expected excursion count is bounded by
  2(T+h_0)/h_0, uniformly in the initial state and its conditional law.

* A center known at s remains known at every later stopping time used
  in that construction. Its spatial thresholds define stopping times
  just as deterministic thresholds do. In the velocity estimate,
  eta_r(v)=sqrt((v-Z_v)^2+r^2) is a convex test with a parameter fixed
  before the stopped interval begins. Conditional Ito, or first a
  simple F_s-measurable parameter approximation, gives exactly SPE3.1.
  All derivative and Lipschitz bounds are uniform in Z_v, so that
  approximation is legitimate. No future-dependent center is used.

These are conditional original-law arguments, not claims that an
arbitrary future weighting preserves the compensator.

## PPE3. Pair times and energy

Let nu_omega=1_{c<=v<=C}L_omega and put Z_s=(X_s,V_s). The diagonal
s=t has zero two-dimensional Lebesgue measure. Symmetry, Tonelli, and
(PPE2.1), with the F_s-measurable center Z_s, yield

    E integral nu_omega(dz) nu_omega(B(z,r))
      = 2 E integral_0^T 1_{c<=V_s<=C}
                   integral_s^T 1_{c<=V_t<=C}
                     1_{|Z_t-Z_s|<r}dt ds
      <= 2 A T r^alpha,                    0<r<=1.      (PPE3.1)

Using open rather than closed balls only changes boundary conventions
irrelevant to the layer-cake integral. For r>1 the left side is at
most T^2. Thus

    E I_q(nu_omega)
       = q integral_0^infinity r^(-q-1)
                E integral nu_omega(dz)nu_omega(B(z,r)) dr
       <= 2q A T/(alpha-q)+T^2 < infinity.

This proves (PPE1.1). In particular the random energy is finite almost
surely. Countably many positive and negative bands cover all nonzero
velocities. The time spent at V=0 is zero almost surely: this follows
from MFC, or directly from SPE3 with S=0,D=T,a=0 and r decreasing to
zero. On each compact time interval both X and V are bounded along
each path, so its phase occupation is already carried by a compact
box; alternatively take countably many deterministic compact boxes.

The standard finite-energy null-set property now proves PPE1. No
disintegration of the averaged phase measure into fixed-time laws is
used. The argument gives an expected energy bound for a SINGLE path,
whose two time parameters are dependent; the conditional future
estimate in PPE2 is what pays that dependence.

## PPE4. Relevance and remaining gap

For sigma>1, actual phase paths cannot spend positive time on any
phase carrier of Hausdorff dimension at most one, even if that carrier
is not sigma-finite for H^1. This closes the critical non-sigma-finite
length loophole for individual phase occupation in this order range.
For sigma<1, actual phase paths have bounded variation and finite-
length completions, so an analogous pathwise assertion would be false;
PCD is an averaged-law statement in that different range.

The spatial-label problem still concerns the time-retaining spatial
coordinate and actual curved crossing maps. A Borel monokinetic graph
may have phase dimension greater than one, may vary with time, and
need not be excluded by PPE. No passage from PPE to the free radial
crossing theorem, to weighted pressureless entropy rectifiability,
or to the original Holder estimate is asserted.
