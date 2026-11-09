# Root audit: variable smooth source with finite positive clock

Date: 2026-11-09 UTC. Reviewer: `/root`.
Candidate: `notes/variable_smooth_complement_finite_positive_clock.md`.
Frozen candidate blob: `a17ac2810883eba6b28662007a690e74e66a2593`.

**NO_GAP_FOUND in the stated actual-law construction and coercive source
ledger.** This is not an upper bound on the remaining complete current.
The root proposed testing the finite positive clock; the candidate's
construction and proof were supplied by `/root/cohort_decoder`.

The SCS fixed point is used at each incoming history with the COMPLETE
row q, rather than with the old row alone. With H^sigma=r and
R=H/(B_0 log(e/r)^p), its small-core relative error divided by f is
bounded by delta_0 log(e/r)^(-p(2-sigma)). Thus all contraction and
subchannel constants can be fixed uniformly in r. Positivity, total
mass f, and the strict native drift margin are exactly the SCS/MAS
ones; a changing parameter creates no new algebraic premise.

I recomputed the three clocks. The added activity contains
int dr/[r log(e/r)] and diverges. The quadratic clock is bounded by
c_* epsilon^2 int_1^infinity u^(-2)du. The positive information clock
is bounded by c_* epsilon delta_0 int_1^infinity u^(-1-a)du, a>0.
The finite 1/a factor is retained. The terminal quadratic tail in
VSC7 is correct.

For each fixed total time L this is one predictable marking of the
original TSC path, with deterministic count compensator f(L-s)ds.
The compensated square formula gives the exact second moment in
VSC9. The same argument conditional on the immutable tag preserves
both tag masses. Finite quadratic clock gives convergence of the
compensated martingale and summability of the logarithmic correction,
so the terminal likelihood is positive, has mean one, and converges
in L2. The note correctly disclaims a deterministic terminal floor
and does not separate an infinite product from its compensator.
The second-moment tail identity gives VSC10.

Under the tilted law the old source flag has rate (1+omega)h.
The two stated thinnings therefore realize h and omega h on the
actual jumps. The resulting full row is q. The direct native
semimartingale estimate uses its retained curvature margin; it is
not inferred by applying an unbounded density to an old L1 error.

The receiving population G is the true h birth from the same weighted
prior. Its pointwise comparison with P preserves both colors.
The identity Err_G(b)=Risk(G)+int G(b-beta_G)^2, followed by
Risk(G)>=(1-delta)Risk(P), gives VSC13 with exactly the displayed
positive cost and two negative terms. The complete balance is
T_k+S=T_q; S is not added to T_q again.

In (t,L) coordinates D differentiates at fixed L. This proves that
the earlier source protocol contributes no reselection derivative to
the balance for rho. It does NOT remove a derivative from the changing
observation P; the candidate explicitly retains that distinction.
The sign in VSC15 follows from d_tau log(r_I+eta)=T_q/(r_I+eta)
on t=L-tau and integration from fine to coarse horizon.

At coarse horizon one the past tilt is zero. At the terminal fine
boundary, first truncate to an earlier positive protocol floor, use
local L1 continuity of the SCS source density and its contraction in
the positive parameters, then use VSC10 for the omitted terminal
segment. This neither asks for continuity of k in phase nor changes
the actual diagonal law. Direct native estimates and the actual path
limit give the asserted fine predictor error. The diagonal physical
strips are retained. The four-face signed comparison uses the uniform
L2 total-variation bound, including its terminal limit; it does not
bound a positive part.

The unmatched born-current estimate remains C/tau. Differentiating
the changing P would introduce -H'(tau) partial_H E(P), which is not
paid here. These limitations and the original unrestricted target
remain open exactly as stated.
