# Independent audit of the Floquet pure-endpoint construction and its row-class corollary

Date: 2026-10-29. Reviewer: `/root`.

**CANDIDATE_VERSIONS**

- FPD, `trace_floquet_digits_pure_dense_endpoints.md`,
  `8350879cc0c1e6c8a60f0c1bdb0469baff87df56`.
- ERH, `trace_pure_endpoints_inside_row_holder_class.md`,
  `3dd65e9694757302373501fa3db49c0e64a420ad`.

**VERDICT: NO_GAP_FOUND**, within the explicitly stated dependency scope.
This is a written independent reconstruction, not formal verification.
FPD proves pure spatial endpoint singularity for an actual unique law.
ERH additionally imports the repository's audited RSH implication;
this audit does not newly prove EAD or all its upstream analytic sources.

## 1. Exact source checks

The complete FPD and ERH files were read. ODF's sign and common-kernel
construction had already been reconstructed in
`root_odd_shell_dense_focus_audit.md`,
`cca96d482a4f367b554b3e425c11048482bf7841`.
CFU, `316e2ecae8f709b4aeb392beafb5d2961febe594`, was read in full again:
its contraction, real-frequency uniqueness, deterministic-time conditional
martingale argument and weak-Feller passage were independently checked.
The separate binary audit of CFU is
`d2fa44746bc303c2d29e8b1b46886acbc3e478db`.

The full RSH theorem and assembly audit were fetched from the repository
and checked against their exact blobs:

- `research/2026-10-28-continuation/row_sliding_window_holder_theorem.md`,
  `9b9bbf3c8db64aa5099f63b8de36b37dce48b4f7`.
- `research/2026-10-28-continuation/row_sliding_window_holder_theorem_audit.md`,
  `db524d3e1b333f7cc5657d7725692e3b8560366a`.

In particular RSH fixes B before selecting its existential L_*(B).
Its conclusion uses the exact saved classical convention and full
receiving-velocity strip. Its assembly audit explicitly retains EAD
and the other imported analytic premises. ERH retains that qualification.

## 2. The microscopic chain is legitimate

The cycle dynamics under a representative shift (2pi k,2pi l) differ
by (2pi k+2pi l u,2pi l). The phase xi+(1-u)eta therefore differs by
2pi(k+l) at every time in that cycle. At its end the phase pair differs
by an integer torus translation. This proves a quotient for the
one-cycle kernel, without claiming fractional-time torus periodicity.

The no-proposal minorization is an ordinary coupling construction:
take the additive reference coefficient a0-epsilon on the unit annulus
and a0 elsewhere, with independent finite residual proposals of
rate 2epsilon nu(annulus). Their absence has positive probability.
The reference contains a full independent positive stable component.
For its integrated two-dimensional phase increment,
the displayed Fourier integral is coercive in all phase frequencies;
hence its density is continuous. Two separated jump-time windows give
full support, with small jumps controlled by their truncated quadratic
variation. Positivity everywhere then follows by convolution of the
two half-interval densities: the positivity sets of each continuous
full-support density are open and dense, and their required translates
intersect in an open set. Periodization has a positive minimum on the
compact torus. This pays the uniform Doeblin constant.

The invariant cosine sign uses exactly ODF's all-order parity argument.
At an integer final cycle time, the selected one-source contribution
during the last cycle has zero frequency after the source and hence
initial characteristic one. All other surviving words at spatial
frequency one have odd length and the same negative sign. No error
term grows with the number of cycles. Mixing then passes that strict
negative mean to the unique cycle invariant probability.

## 3. Mixing a new digit does not assume a factorized incoming law

The rescaling xi=nX, eta=MV, u=(t-a)/tau is exact because
n=M^(1+sigma), tau=M^(-sigma), so n tau=M and tau M^sigma=1.
The new-only law runs L full microscopic cycles when a=t_*-L tau.

Old shells have a finite total proposal rate at each finite recursive
stage. A coupling with the new-only process from the SAME actual state
fails with probability at most C_old L tau. This is a comparison of
two original laws using a coupling, not a substitution of a future
no-proposal conditioned law. Uniform microscopic mixing applies after
conditioning only on the actual past at a.

A fixed old spatial test can be moved from t_* to a at expected error
C_G(L tau)^beta, because the original uniform stable bounds give a
finite beta moment of sup|V|. Its value at a is then an allowed past
test. Thus the new digit decorrelates from each fixed old test, however
singular or dependent its incoming microscopic law may be.

## 4. The diagonal construction and common coefficient are paid

Adding a sufficiently small shell changes every fixed smooth-test
generator by O(M^(sigma-2)). This tends to zero while the shell's
microscopic endpoint effect remains fixed. Actual-path tightness and
the well-posed finite old problem prove preservation of every fixed
finite list of old endpoint tests.

At recursive stage j there are only finitely many mixing and
preservation constraints. The order of choices is valid: choose the
integer number of mixing cycles L first, then choose the new odd n
large enough for all physical-time and preservation requirements.
Arbitrary further frequency separation remains available.

All finite laws have the same initial product and converge to the
one infinite common kernel. The omitted small-shell generator norm
tends to zero, and CFU's unweighted characteristic contraction is
independent of the scale separation. Hence there is actual uniqueness
and convergence of the whole sequence, rather than a changed law at
each focus.

## 5. Pure singularity, residual time set, and limits of that conclusion

The later error after stage j is at most sum_(k>j)2^(-k)=2^(-j).
Tracking both the pair moment and the old mean gives the stated
3delta_j pair error and 5delta_j covariance error. For one assigned
subsequence, the sum of pair errors is finite. Diagonal variances give
an O(1/K) second-moment bound for the average about the same negative
mean m_*.

Dyadic Borel--Cantelli gives that negative limit almost surely under
the actual spatial marginal. Under Lebesgue measure, distinct integer
cosines are orthogonal, and the same dyadic averages tend to zero
almost everywhere. The two limits give a Borel null carrier of FULL
actual mass, proving pure singularity on the real line by periodicity.

The set of singular probabilities is indeed the G_delta described
in FPD8. A nonzero absolutely continuous part cannot place nearly all
its mass on sets of arbitrarily small Lebesgue length. Conversely a
compact high-mass subset of a null carrier has arbitrarily small
finite rational-open covers. Weak continuity of the actual position
marginal therefore makes the full pure-singularity-time set a dense
G_delta when the assigned times are dense.

This does NOT determine that time set's Lebesgue measure. GFD's
non-Rajchman estimate does not apply to all singular measures, which
may be Rajchman. No occupation classifier is obtained.

## 6. The row-class corollary has the right quantifier order

ERH fixes B=2epsilon^2 log2, then imports RSH's L_*(B), then requires
M_(j+1)>4 exp(L_*)M_j during the otherwise unchanged recursion.
A logarithmic radial window of length L_* can meet at most one shell,
since consecutive shells have closest-radius ratio
M_(j+1)/(2M_j)>exp(L_*). The exact squared row integral is bounded by
epsilon^2 integral_(1/M<|w|<2/M)dw/|w|=B, at every physical base.

The deterministic baseline a0 belongs to the allowed ellipticity
interval and is independent of all physical variables. The same
budget holds for finite heads and the infinite kernel. Thus, with
RSH's stated imported analytic premises, these very singular endpoint
examples lie in a uniform proper class of classical Holder estimates.
There is no circular substitution of a budget proportional to L_*.

This is a strong limitation on a candidate counterexample architecture,
not a resolution of the unrestricted target. No assertion identifying
arbitrary Borel semigroup data with classical solutions is needed or
made.
