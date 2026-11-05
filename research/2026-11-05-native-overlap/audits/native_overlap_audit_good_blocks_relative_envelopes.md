# Independent audit of fixed good blocks and relative native envelopes

Date: 2026-11-05. Auditor: `/root/native_overlap`.

CANDIDATE_VERSION:
`../notes/receiving_geometry_good_blocks_relative_envelopes.md`, exact
Git blob `3232220eba729bd41ffaa164cce58ae9296ce864`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Independent mathematical reconstruction by the separate native-overlap
agent. The auditor did not author the candidate; it did author the cited
GMT minimum-budget input, whose separate parent audit is recorded in
`root_audit_global_minimum_time_budget.md`. This is written LLM scrutiny,
not formal verification.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## Scope checked

I checked the finite-block/subsequence quantifiers, the common actual
prelimit time, natural velocity scaling, corrected CFE initialization,
the selected NET ledger with exact scalar-minimum increments, the
Bihari estimate, and the receiving-average scaling. I also checked that
the conclusion retains separate spatial/velocity centers, finite
receiving radii before the native limit, absolute logarithmic heights,
and the complete limiting minimum-defect measure.

The candidate proves no endpoint coverage, common spatial occupation,
collision trace, or target Hölder theorem. This audit does not supply
any of those missing conclusions.

## 1. Fixed block selection

The cumulative two-color defect bound is

\[
 \int_0^{4^N}(r_{j,0}+r_{j,1})\,dt\le C_0+C_1N
\]

after `N` and the horizon are fixed and the native index pays the
source error. With `R_0=4(C_0+C_1+1)`, fewer than `N/4` geometric
blocks can have mass greater than `R_0`. For `N>2K+2`, this leaves
at least one good block with index at least `K`.

There are finitely many candidate block indices at this stage, so an
infinite subsequence chooses the same index. Thus its `T` is fixed
before the remaining native limit. This does not exchange a growing
native horizon with alpha. The candidate explicitly distinguishes
separate fixed-block subsequences from an additional all-horizon
diagonal. The same counting with the full limiting defect measures
is valid after handling boundary atoms as stated.

## 2. Common-time receiver initialization

The sum of the two nonnegative defect densities has mass at most
`R_0` on `[T,4T]`. Therefore its value is at most `2R_0/T` on a
subset of `[T,2T]` of measure at least `T/2`. Both global minima are
differentiable outside one null set. This gives a common actual time
for both colors; it is stronger than selecting unrelated recovery
times.

Let `Q=T^(1/sigma)`. At the minimum source, the inherited receiver
inequality and `nu(q)>=((R+1)Q)^(-d-sigma)` on the fixed receiving
ball imply

\[
 \int_{|u|<R+1}[h_j(s,x,v+Qu)-m_j(s)]\,du
 \le Q^{-d}((R+1)Q)^{d+\sigma}
                  \lambda^{-1}\frac{2R_0}{T}
 =2R_0\lambda^{-1}(R+1)^{d+\sigma}.
\]

The cancellation `Q^sigma=T` is exact. This is a local integral of
the original same-fiber receivers. The absolute center may depend
on the fixed block and on the native index; fixed-strip confinement
supplies an encompassing compact before the classical limit.

For `b=B/Q^2`, the quadratic penalty in dimensionless velocity is
`B|u-c|^2`. Averaging over `B_eta(c)` gives
`K_R/(omega_d eta^d)+B eta^2`. Optimizing only when the optimizing
radius is below one gives the displayed constant term plus
`K_R^(2/(d+2)) B^(d/(d+2))`. The correction retained in CFE is
therefore present.

## 3. The fragile scalar-minimum step

This is the part I reconstructed most closely. The profile
`e_j=h_j-m_j(t)` is nonnegative, but `m_j` is only locally Lipschitz
and its derivatives need not have a uniform pointwise bound.
It would be unjustified to apply a smooth-in-time Taylor estimate
to `e_j` with an error uniform in that derivative.

The candidate avoids that step. On a classical Euler free flight,
expand `h_j` only; keep the change
`m_j(t_{k+1})-m_j(t_k)` exactly. Summing gives the exact source
increment

\[
 \int_s^t(a+\varepsilon_j)\,du-[m_j(t)-m_j(s)]
   =\int_s^t r_j(u)\,du\ge0.
\]

The classical mesh errors belong only to `h_j` and its continuous
source cap, and vanish at fixed native index. At a quadratic contact,

\[
 (\delta_q^2h_j)_-=(\delta_q^2e_j)_-
       \le2\min(b|q|^2,D_j).
\]

Its full negative-curvature integral is at most
`C b^(sigma/2) D_j^(1-sigma/2)`. The favorable positive curvature
is retained on a fixed finite receiving radius, exactly as in NET/RTP.
Their essential-source argument bounds any adverse far part by the
actual source excess and does not pass a positive Borel far tail.

Thus the selected Euler/relaxed continuation has the stated ledger.
No such budget is assigned to an arbitrary solution of the convexified
active-velocity inclusion. In a limiting formulation the scalar source
is the entire positive measure `a dt-Dm`, so atoms and singular
continuous losses survive. This distinction is explicitly retained.

## 4. Height, tube, and receiving-average bounds

On `[s,s+T]`, the scalar source mass is at most `R_0`. The integral
Bihari inequality therefore gives

\[
 D(t)\le[(D_0+R_0)^{\sigma/2}
                  +C b^{\sigma/2}(t-s)]^{2/\sigma}.
\]

Because `b^(sigma/2)T=B^(sigma/2)`, this is independent of the fixed
block location `T` for fixed dimensionless `B,R`. The curvature
budget follows by reinserting this bound in the same ledger.
Dividing by `B` and using CFE's sublinear initial height yields the
displayed tube powers; the residual `R_0` term is absorbed for fixed
sufficiently large `B`.

For the receiving average, nonnegativity gives at any active input

\[
 e_j(t,X,u)
 \le(\delta_{u-v}^2h_j(t,X,v))_++2D_j(t).
\]

All relevant displacements are bounded by `Q C_*`. Multiplying the
positive-curvature integral by `(Q C_*)^(d+sigma)` and normalizing
the time/velocity average by `TQ^d` leaves precisely the factor
`Q^sigma/T=1`. This proves GBR13 with the stated constants. There
is no conversion from weakly close laws or unrelated spatial fibers.

## Source checks and unresolved interface

The native receiver identity is GMT/NED at the exact cited versions;
GMT's current blob is `a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`.
The mesh and finite-radius claims use NET
`a2df8ab8a4492258f59e4dff574ade80b5dc83b0` and corrected RTP
`4a656ef93b518a429a7f19045ce1d8b5c58e53ec`. I checked those source
statements in the repository. The receiving-average inequality above
was reconstructed directly and needs no additional uninspected lemma.

The candidate's final qualifications are necessary. Its absolute
heights still contain the two minima. A common receiving ball with
uniform dimensionless constants requires a separately paid initial
center bound. Even after such a bound, selected endpoint tubes and
bounded receiving averages do not prove overlap or coverage. The
present audit approves only the bounded relative-envelope interface.
