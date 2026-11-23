# Independent audit — LFR36 logarithmic receiver reservoir

21 November 2026. Reviewer: `/root/direct_proof`.

**CANDIDATE_VERSION:**
`notes/particle_log_debit_fresh_receiver_reservoir.md`,
Git blob `98452088618a025e8a070ea0b5568c8dba24ccfa`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** A separate worker read the complete
candidate and reconstructed L1--L21, including the global sending kernel,
joint Jensen step and first-event count comparison proposed by the root.
The worker had independently reviewed the realized-HSP/optional interface
while auditing CPH36 and deriving OSD36. The root's earlier review is not
counted as independence for its coauthored inputs. No formal verification
or numerical test is invoked.

**VERDICT: NO_GAP_FOUND in the stated conditional actual-law scope.**
The actual HSP/DHR parent, complete legal time strip, nonnegative cadlag
height with its localized supermartingale property, and native lower
trace remain premises. No target theorem or spatial communication claim
is covered by this verdict.

## 1. The full logarithmic debit

For the local decomposition `dH=dM+A dt-dC`, the ordinary cadlag
semimartingale formula for log(1+H) has precisely the terms in L5.
The continuous quadratic variation is that of M; the increasing C
contributes with the negative sign. Every total height jump contributes

    D_log=(1+H_post)/(1+H_pre)-1
                             -log[(1+H_post)/(1+H_pre)] >=0.

The remainder uses the total actual height increment, including any
height-only jump or a jump correlated with a physical mark. There is
no assumption that HSP's original singular control has the particle's
current state as its argument.

Localization makes the martingale term mean zero. The terminal logarithm
is nonnegative; Fatou then pays each nonnegative debit and proves L6.
For a countable initial-height mixture, prove the localized assertion
on its finite-mean components and sum the original masses. The finite
logarithmic entrance assumption is sufficient and is never promoted
to a finite first entrance-height moment.

## 2. Global physical subkernel and true receiver moment

For u in a fixed bounded receiver support,
`|u-v|<=C_U<v>` gives the uniform subkernel in L8 after decreasing c0
according to the bound on rho. The apparent stable singularity at u=v
does not cause a problem: the selected density is the finite measure
`j(v)rho(u)du`. Its actual acceptance fraction is in [0,1]. Independent
uniforms, revealed only with the actual jump, preserve the original
filtration martingales; conditioning on the complete original path is
used only to compute the independent-mark expectation.

Only the sender factor `(1+H_pre)^(-1)` is inserted. Thus the entire
velocity marginal is the same unweighted rho, for all births or for
first births. The height mark may still depend on u.

The inequality `r<=2(D_log+1)` is exact because
`r-2log r>=2-2log 2>0`. Multiplying by the base thinning probability
p0, summing and taking expectation charges the first term to the full
nonnegative height-jump debit. The remaining constant term is
`2 E integral j(V_t)dt<=2c0 delta`. This verifies L13 and L14,
including finite receiving mean when the parent first moment is infinite.

## 3. Joint logarithmic-rate lower bound

For `W(v)=log<v>`, the paired small-mark Hessian bound is uniform in v,
and the large receiving difference is bounded in absolute value by
`C+log(1+|w|)`. This latter estimate follows in both directions from
`<v+w><=C<v><w>` and its reversed counterpart. Both stable integrals
are finite for every fixed `0<sigma<2`. Localized Dynkin and
nonnegativity therefore give L15, retaining all large jumps.

For each actual age r after S, conditional Jensen applies to the one
joint random variable `log(1+H_(S+r))+m W(V_(S+r))`. No independence
between height and velocity is needed. The two previously proved
logarithmic moment bounds give exactly L16 and the integrated count
lower bound L17. Random S is handled in shifted age, not by inserting
an arbitrary deterministic time into a random interval.

Let tau be the first selected mark and `tau_bar=tau wedge(S+delta)`.
The birth event belongs to `F_(tau_bar)`. The conditional expected
number of further selected marks on that event is at most c0 delta
by the bounded predictable intensity. Hence

    E N=P(N>=1)+E(N-1)_+ <=(1+c0 delta)P(N>=1).

This proves L18 for the adapted rate. No independent Poisson clock
or deterministic intensity is asserted. L19 divides by the actual
positive first-birth mass, bounded below by that expression.

## 4. Future law and multiplicities

The selected first receiver has finite actual mean. Its unchanged future
therefore satisfies the optional estimate L20 with the actual drift
`A E[1_birth theta]`. The globally defined tau_bar is required on the
no-birth event. The nonnegative height maximal estimate gives L21;
strict thresholds followed by a limit also cover a nonattained
supremum or endpoint convention.

The all-mark reservoir sums actual jumps once over a chronological
horizon. A first-event restriction only decreases the paid cost.
Descendant occupations from overlapping generations are a different
sum and cannot be treated as disjoint. The candidate states this
remaining multiplicity obligation explicitly.

The native height conclusion uses only the assumed all-time lower
trace. It is not a uniform-integrability statement for finite-stage
receiving heights or a claim that the product receiving law survives
at positive descendant age. Killed strips also lose live source time;
the unconditional lower rate argument applies only to its stated
conservative legal strip unless that loss is separately paid.
