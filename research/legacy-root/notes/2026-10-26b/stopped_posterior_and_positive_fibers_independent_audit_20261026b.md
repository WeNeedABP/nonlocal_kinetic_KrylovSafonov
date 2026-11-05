# Independent audit of stopped posterior energy and positive live fibers

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the final auxiliary statements below**.

Frozen sources:

- `stopped_record_posterior_energy_20261026b.md` (SPE), author
  `/root/alternative_analysis`, Git blob
  `42e8cdb0b4034dbeb510aa53923073a3a79aae5b`.
- `killed_sci_positive_velocity_fibers_20261026b.md` (KPF), author
  `/root`, Git blob `ac1276d10faea5a79182ebfb2f8aa728c9651f07`.

Both complete files were read. The reviewer had independently checked
the direct Pythagoras restriction before the SPE candidate appeared;
that conditional reconstruction is saved separately as
`absorbed_posterior_energy_independent_reconstruction_20261026b.md`.
The direct finite-channel strategy was supplied by the SPE author.
The reviewer did not author KPF and independently reconstructed both
its finite-channel positivity proof and SPE's alternative nonzero-jump
proof. Previously audited OPE/SCI/DAC are the construction inputs.

## One precision correction found and repaired

The first SPE version used R(0)-R(r)=E Var(I|W_r) without explicitly
saying that its two initial phase atoms were distinct. That equality
requires the initial phase to determine I. The amended frozen file
now says DISTINCT and writes the stopped time t_*-(r wedge rho)
unambiguously. No other substantive repair was required in this audit.

## KPF: positivity and receiving support

The support is exactly the reachable spatial ball times the entire
open velocity ball, up to null sets. On every alive path the velocity
integral has norm strictly below Rt; starting strictly inside supplies
a positive initial interval with a strict speed margin. The last
PROPOSED-event argument gives absolute continuity of the full SCI law,
and domination then gives it for the killed law.

The reserved finite additive density c 1_(|w|<4R) is genuinely dominated
by half of the stable baseline, including near zero. The remaining
even Levy measure has a positive small-supremum event: suppress its
finite large-jump part and apply the L2 maximal bound to a sufficiently
small compensated part. The two parts are independent and symmetry
removes the finite truncation drift. This works for the entire range
0<sigma<2 and requires no tail first moment.

For an arbitrary target in the displayed reachable set, choose first
and last plateau durations small enough that the intermediate velocity
is strictly inside B_R. The two jump endpoint map has determinant
|r_2-r_1|^d. Small time windows, a small target neighborhood and a small
remaining-noise supremum preserve all velocity and mark margins. The
uniform finite mark density is positive even if a nominal jump vanishes,
so the proof contains no hidden exclusion of those targets. Conditional
on times/noise, the invertible affine map gives a positive killed density
on an open target neighborhood. A countable cover gives the asserted
a.e. positivity. The independent event of no residual PROPOSALS
transfers it to the actual SCI law, with a possibly epsilon-dependent
positive factor that is never used quantitatively.

Consequently a live velocity-jump channel keeps position in the same
union of reachable balls and has a phase density entirely inside the
positive velocity fibers. Its receiving measure is absolutely continuous
with respect to p_r. This is precisely the required support statement;
no bound on its Radon--Nikodym derivative is inferred.

SPE's alternative proof is also valid: varying the two interior jump
times avoids a zero nominal increment except at the single simultaneous
degenerate phase target, which is null. Its final small-jump threshold
can be chosen below the already reserved nonzero jump neighborhoods.
KPF's finite uniform channel avoids that exception altogether.

## SPE: absorbed observation and exact energy calculation

1. The record contains actual exit time/prestate/poststate/mark and no I.
   It is a valid absorbing Markov state because the common original
   phase kernel is independent of I. The actual stopped solution is a
   deterministic predictor of that record, including velocity overshoots
   and nonjump exits. Thus conditional-mean optimality really pays total
   information loss by delta, with no separate probability-of-exit term.
   The deterministic cap is not treated as a geometric exit.

2. The geometry R T below the starting spatial margin keeps all live
   paths and their velocity-exit locations in the original solution
   region. Only velocity killing is used in the density/support proof.
   The original physical kernel/SCI consistency and stopped Dynkin
   budgets are not replaced by an artificial boundary condition.

3. Killed L1 continuity follows by comparing with the full transition,
   splitting any fixed input into an interior part and a small boundary
   layer, and using the uniform short-time stable maximal estimate on
   the former. Signed inputs follow by domination. The normalized
   no-annulus background has the same property by its O(d) operator
   difference. This argument needs no time continuity of k.

4. Continuing unused ghost clock marks after absorption retains the
   constant annular Poisson rate without changing the observed record.
   The live no-event kernels are substochastic, not survival-normalized.
   Their exact-one-event interlace carries the attached initial labels
   1, eta_r, eta_r^2 unchanged. Start/end alive excludes every path
   absorbed before, at or after that event. The displayed exponential
   weight and lambda_A factor are therefore correct.

5. The common dense-input Bochner Lebesgue-point argument gives L1
   limits of all three endpoint densities. Right continuity of the
   alive p,q gives ratio convergence on {p_r>0}. KPF's receiving absolute
   continuity is exactly what permits passing that ratio through the
   limiting endpoint density. The bounds 0<=b_d,c_d<=a_d and L1
   convergence control every replacement; no uniform denominator is
   needed. The limiting adjoint expression is exactly the square of
   the live posterior jump, with coefficient one.

6. The proof restricts a nonnegative part of the FULL finite-step
   Pythagoras identity. It never differentiates a newly formed singular
   dead-record measure. Monotonicity makes the remaining singular BV
   loss favorable. Annular exhaustion leaves the absorbed law and
   posterior fixed, and monotone convergence yields the full interior
   physical jump kernel. Sending the lower time to zero is legitimate
   for the singular initial atoms.

## Final scope

For each fixed SCI approximation and the stated velocity stopping,
the canonical live posterior satisfies the full INTERIOR estimate

    integral_0^T p_r(z) K_r(z,w) 1_(v+w in B_R)
                      |eta_r(z+(0,w))-eta_r(z)|^2 <= delta.

The coefficient is one; there is no cutoff-dependent constant or
exit-probability floor in this budget. Its law is subprobability while
alive, with the full information observer including absorbed records.
Exit jumps are deliberately excluded from the coercive interior form.

The result does not imply the same bound for the unrecorded continuing
phase observer, spatial overlap of the two live populations, a uniform
receiving density estimate, or the target Holder theorem. Those scope
restrictions are stated correctly in both frozen candidates.
