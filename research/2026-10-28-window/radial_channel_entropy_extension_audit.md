# Independent audit of the radial-channel entropy criterion

Date: 2026-10-28. Reviewer: `/root/mixed_current`, separate from the author.
CANDIDATE_VERSION: `radial_channel_entropy_extension.md`, frozen blob
`2a76edc3f9e01af8677fdbdc7f11df06e2387a6f`.

PROVENANCE: read the complete source and reconstructed RCH1--RCH7.
The reviewer separately audited LPE's atomic-channel theorem and ARE's
same-smoother residual/communication argument, and read the underlying
AE4 and scalar entropy proofs in full. This audit is mathematical
reconstruction, not formal verification.

SCOPE: the general deterministic radial-channel entropy estimate,
conditional-restart communication, the aperiodic tiling example, and
the exact and approximate independent-block complexity lower bounds.
No varying-geometry classical realization or unrestricted Holder
conclusion is included.

VERDICT: **NO_GAP_FOUND** in the stated scope.

## 1. Disintegration and channel integrability

The shell assumption implies

    int min(1,r^2) kappa_s(dr) <= C_sigma C_s

by dyadic summation, with convergence at zero because sigma<2 and at
infinity because sigma>0. Multiplying the joint measure
mu(ds)kappa_s(dr) by this strictly positive radial weight gives a finite
measure: its total mass is exactly the weighted mass of nu_rad.
Standard Borel disintegration therefore gives the probability kernel
pi_r; cancelling the weight recovers RCH1.3. Zero-cost channels carry
zero measure and can be discarded. All statements are measure identities,
so null radial sets and endpoint conventions cause no extra pointwise
requirements.

The finite measure C_s mu(ds) used for conditional averaging has the
same null sets as mu after removal of zero-cost channels. Thus a bounded
label can be averaged in its separable L2 space. If a representative
changes on a mu-null set, the disintegration shows it changes the
radial reference only for a nu_rad-null set. This pays the potentially
sigma-finite parameter-space interface without an implicit finite mu.

## 2. The shell bound is exactly sufficient for one-label entropy

For a fixed short radius r and direction theta, the randomized two-edge
path has increment density bounded by C r^(-d) on edge lengths between
3r/8 and 5r/8. Integrating this density against kappa_s gives

    C int_[8|q|/5,8|q|/3] r^(-d) kappa_s(dr)
                           <= C C_s |q|^(-d-sigma).

The interval has a fixed ratio and is covered by finitely many dyadic
shells, independently of q and s. This is an actual measure domination,
valid for singular or atomic radial channels. For short marks the
triangular smoother's local vertical density ratio converts the
ordinary endpoint weights to minimum weights. The scalar shear-path
bound then pays the whole short contribution by C C_s F_(B_h).

For every individual long displacement in the jth dyadic shell, the
same common-observation overlap used in AE4 bounds its paired cost by
C(R_h-R_(4*2^(j sigma)h)). The shell mass is at most
C_s h^(-1)2^(-j sigma). The logarithmic h telescoping pays this by
C C_s Delta (log 4+j sigma log 2). The resulting geometric series
converges. Thus RCH2.1 follows for every channel solely from its shell
mass upper bound. No pointwise-density assumption on kappa_s, no
periodicity, and no instantaneous directional comparison is inserted.

## 3. Posterior mixing retains the same actual prior

At each fixed physical time and mark, the posterior reference is the
pi_r average of the posterior labels b_(theta,s,h). Because pi_r is
deterministic and independent of the observation, its displacement is
the average of those displacements. Jensen with the SAME minimum
density weight gives exactly the error inequality in RCH3. Applying
the disintegration and the one-channel bound then costs

    C M^2 int C_s mu(ds),

not a number of parameter labels or the total mass of mu. This is the
essential new generalization of the geometric-channel argument.

The deterministic correction has zero posterior displacement. The
residual uses the same triangular smoother and original label second
moment, so the h integral charges precisely E_e. The pair inequality
uses full actual ellipticity; no separate reference process is needed.
The fixed-cutoff weak equation and entropy chain rule use bounded full
coefficients and the integrable channel generator norms from Section 1.
The positive entropy rectangle and approximate-identity passage then
give the actual occupation density and entropy asserted in RCH1.

Conditional averaging in current phase retains bounded channel labels
and the reference identity. Initial-event conditioning at a deterministic
restart retains the pointwise bounds; it does not divide the reference
cost by the event probability. Under kinetic scaling,

    kappa_s'(B)=r0^sigma kappa_s(r0 B)

still has marginal nu_rad and the same shell constant C_s. Its conditional
phase kernel is pi_(r0 r). The global logarithmic residual norm is also
unchanged. The audited RCE confinement/density-point/TFS argument thus
applies exactly with these normalized entropy constants. As before,
the removed testing channel is a deterministic correction, not an
extra global logarithmic square charge.

## 4. The aperiodic tiling example meets all channel hypotheses

Within tile [s_n,s_(n+1)), changing variables q=s_n+ell_n phi supplies
the factor ell_n in the atomic channel. Summing tiles proves the radial
measure identity. For a fixed phi, every tile whose selected point lies
in a logarithmic shell of length log 2 lies inside that interval enlarged
by P0 at each end. Since tiles are disjoint, their lengths sum to at most
log 2+2P0. Multiplying by the largest stable radial weight in the shell
gives the claimed shell constant, uniformly in phi.

There is no lower-length premise hidden here; the ordered endpoints
tend to both infinities and the upper length bound is all the argument
uses. The strictly increasing length sequence in the example cannot
repeat under a nonzero integer index shift. A period of the stated
two-level phase field would preserve its upward-jump locations and
therefore impose exactly such a shift on the ordered endpoint sequence.
It follows that this example need not have a nonzero logarithmic
period. The source correctly does not infer that it lies outside every
older factorization class merely from this fact.

## 5. The independent-block lower bound is quantitative and representation-free

For each channel parameter s, orthonormality of the N Rademacher
functions gives the pointwise Bessel bound

    sum_j |E[R_j A_s]|^2 <= E|A_s|^2 <= M^2.

On radial block j, projecting the exact coefficient representation
onto R_j removes both the scalar a0 and any deterministic correction.
It leaves epsilon=int a_j(s)pi_r(ds). Jensen squares this without
changing the radial probability kernel. Integrating against logarithmic
radius dq=r^sigma nu_rad(dr) and disintegrating produces the channel
weight

    int_[exp(b_j),exp(b_j+1)) r^sigma kappa_s(dr)
                                                   <= C_sigma C_s.

Two dyadic shells cover this fixed ratio interval, and the r^sigma
factor cancels their radial scaling. Summation over j followed by
Bessel therefore proves epsilon^2 N<=C_sigma M^2 C_tot. The estimate
holds for ANY admissible representation of the displayed coefficient;
it does not assume the channels were chosen in advance of the example.

For approximate representation, projection onto R_j is an L2 contraction.
The N projected signals on their disjoint unit-log intervals have norm
epsilon sqrt(N), while their reference projections have squared norm
at most C_sigma M^2 C_tot by the preceding calculation. Their difference
has norm at most sqrt(E_tot). The triangle inequality gives exactly
RCH7.6. In particular a relative squared error at most one quarter
still forces linear growth in N. Moving the intervals to arbitrarily
small radii does not change any of these logarithmic norms.

This is a coefficient-complexity obstruction, not a bad classical
solution or an actual-law counterexample. It identifies the limitation
of finite total channel variance and leaves open a solution- or
occupation-sensitive payment. The source preserves that distinction.

ISSUES: no repair requested. The separate varying-channel classical
closure remains outside this analytic audit, as explicitly stated in
RCH6.
