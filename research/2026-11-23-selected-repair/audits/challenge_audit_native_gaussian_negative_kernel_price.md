# Independent audit of GNP37: a native price for one Gaussian current component

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_native_price_for_gaussian_negative_kernel_loss.md`,
exact Git blob `b6b28cd86cb1588329f2412e374e838efedfd715`.
Verdict: **NO_GAP_FOUND in the weighted native packet estimate and the
specified Gaussian negative-density component**. The weighted receiving
cross and full propagation inequality remain open.

I read the complete candidate. I authored NSC37 and independently
derived its inverse-clock extension NSW37 before reading this candidate.
I read and audited the full CPC37 source
`8ca4704a3cc448a36695251a4299af281a84eb4e`, audit
`1845b1ebd49f7dde488a9f4fa95615109420a042`; the full GSC37, ACP37,
and CFC/RTO sources were also read in this research run. This audit
checks the new packet/current identification, not a propagation of
confidence from their status labels.

## Actual weighted measure and all receivers

The covariance-weighted pair measure has total mass at most E g^beta_s.
At fixed covariance its exact one-slot marginal is mu_tilde k_N;
bounding k_N by its Gaussian gives the same sender's polynomial noise
moment times its own J_i. The remaining factor is
h E[g^beta_s Q^beta_s], finite by the literal CFC positive and inverse
moments. No action weighted by the other posterior particle is used.

For the spatial logarithmic loss, the conditional exponential moment
of both squared posterior noises is uniform. Multiplication by g^beta_s
leaves a finite exponential moment of Q plus those noises, because
E[g^beta_s exp(cQ)] is finite by Holder. This is not an exponential
moment of gQ. Jensen twice gives the stated mass times log-log loss.
A soft packet density a_N in [0,1] is allowed by exactly the same
finite-measure argument; no indicator restriction is needed. This
verifies G3--G5 and their uniformity in the actual native stage.

The covariance must be returned to the same-time physical chart for
the r_v and r_x norms used by NSC. The directional precision kappa
is invariant under that common chart change. With that inherited
NSC convention, G5 has exactly the factor h, not a free-coordinate
position norm with the wrong age power.

## Exact old binary decision and affine transfer

At fixed output, expand the two binary cases. The loss at I=0 is
r_1^2, and at I=1 it is r_0^2. Multiplying by their probabilities and
source-conditional omega averages gives

    p r_0 r_1 [r_1 E(omega|I=0,y)+r_0 E(omega|I=1,y)],

which is exactly the ordered-pair expression G6. The packet multiplier
lies in [0,1] since r_0+r_1=1. Its dependence on the actual source,
selected row and observer is retained. There is no replacement by
independent physical particles.

For G7, the difference of the two squared centered losses is bounded
by twice the absolute source contrast error plus twice its posterior
mean. Integrating against k_N omega_N gives at most four times
m_N int|xi-chi|dmu. ACP's exact error D/(2H) and m_N<=1 yield the
displayed 2 int Ddmu/H. The actual covariance precision average then
costs C int Ddmu/(Hh), because the prior and D are independent of N.
This bounded-score comparison does not need PGR's Hessian log loss.

## Which Gaussian current has actually been identified

CPC applies to the declared q0 and small fixed observer intensity,
with every stable mark and the literal capped copy. Divide the negative
part of its Gaussian density current by C_0 kappa^sigma K to define
omega in [0,1]. Multiplying by the actual weight w gives precisely
C_0 kappa^sigma k omega. Thus G9--G10 are the negative contribution
of THAT Gaussian density term, paired with the actual old affine
decision. No covariance monotonicity of K itself is presumed.

The other product terms K B_q(w)+Gamma_q(K,w) are algebraically
different. GNP explicitly keeps them outside the statement. Its source
threshold in G11 also keeps the actual height and log-log losses; it
does not assume every possible first zero lies in an absorbable age
regime. No correction to the frozen candidate is requested.
