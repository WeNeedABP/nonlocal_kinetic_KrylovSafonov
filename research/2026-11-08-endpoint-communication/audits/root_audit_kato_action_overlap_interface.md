# Root audit: Kato action and the stopped common-occupation interface

Date: 2026-11-09 UTC. Reviewer: `/root`.
Candidate: `notes/common_core_kato_action_overlap.md`.
Frozen candidate blob: `2a13744f476899e5960f238adb97df4578149c9b`.

**NO_GAP_FOUND in the stated conditional overlap transfer.** The Kato
likelihood method is inherited from KQH, not new in this window. The
candidate explicitly reconciles that provenance and only refits the
constants and the CCA/GFE/SGC actual-law interface. No unrestricted
native action premise is established.

I checked the two likelihood powers directly. For p=2 the exact
quadratic remainder is (r-1)^2(r^2+2r+3); for p=-1 it is
(r-1)^2(2/r+1/r^2). The single B=M^2+2M+3 bounds both on
[M^{-1},M]. The doubled-power factorization followed by
Cauchy--Schwarz gives reference moments E_Q L^2 and E_Q L^{-1}
bounded by sqrt(K), with the expectation on the correct law.

On finite annuli the likelihood is an ordinary martingale. The full
reference action has finite expectation, so the compensated log
integral converges in L2 and its quadratic remainder in L1. The
uniform second moment gives uniform integrability, and the logarithm
has a finite real limit, giving strict positivity and mean one.
Conditioning on the initial seed or tag preserves their law. The
same estimates apply under stopping with the incoming alive flag,
including the exit-causing jump. The changed core compensation has
an absolutely integrable first-moment correction by action times
the finite core second moment, and its vector integral vanishes by
evenness. Thus the new law has the exact required row and transport
path identity; uniqueness of a martingale problem is not used.

The lower event domination is in the correct direction:
Q(F)^2<=sqrt(K)P(F), using E_P L^{-2}=E_Q L^{-1}.
Adjoining a uniform observation time preserves it. For a common
reference occupation submeasure eta of mass q, a Hahn partition of
the two actual measures gives minimum mass at least
K^{-1/2}[eta(D)^2+eta(D^c)^2]>=K^{-1/2}q^2/2.
Multiplication by the actual time length ell gives the unnormalized
constant. No pointwise density lower bound is inferred from this.

The Khasminskii expansion uses a uniform restart or equivalent
conditional bound, not merely a bound under the two seed laws.
Its ordered-time conditioning gives (1-B eta_A(h))^{-1} on each
short interval and the displayed product on a finite partition.
The note also permits a non-Markov reference satisfying the full
exponential premise directly; it does not infer the restart property
for an arbitrary relaxed history-dependent row.

For the example, radial integration of the cutoff annulus gives
exactly the stated multiple of rho^{-sigma}U. The full stable
velocity measure dominates the truncated velocity measure times
its compound-Poisson no-jump mass, proving the truncated density
bound before using it. Splitting |v|^{-gamma} at t^{1/sigma} then
gives C(1+t^{-gamma/sigma}) uniformly in the initial velocity.
The bounded arbitrary spatial multiplier is harmless, and stopping
reduces the nonnegative action. This supplies a proper subclass of
reference exponential actions while leaving the original profile
inequality and the reference overlap as separate hypotheses.

The concluding limitations are necessary and retained. Neither the
row-action example nor the change of law manufactures the CCA
profiles or their original full-row source inequality. The native
unrestricted bridge and the exact target remain unresolved.
