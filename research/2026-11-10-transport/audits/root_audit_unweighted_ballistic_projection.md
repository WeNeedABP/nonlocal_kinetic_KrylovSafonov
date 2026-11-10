# Scoped audit: unweighted ballistic projection (BPS)

Date: 2026-11-10 UTC. Reviewer: /root.

CANDIDATE_VERSION: notes/unweighted_ballistic_projection_native_faces_and_scalar_current.md, Git blob d636cb0366a843dbf1820ea8e55afec6abc6eed7.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.** This is an independent written reconstruction, not formal verification or a resolution of the target.

## Scope and inputs

The source was read in full. Its inputs are the actual DCA first-source cohort, its ordinary/receiving posterior energy, the full original increment-even row in [lambda,Lambda], and a fixed positive continuous Student birth receiver. The per-birth-time color masses and spatial moments are essential for the coarse face. The reviewed version states the receiver premise explicitly; the previous version is preserved.

DCA source e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646, NDC source 8051538753ced208baf029f70db0987ca50bc181, CFR source 02185e35f4e597933a3e33d227b5e1d211bf8cdb, and NOC source 560e5bbde0ca2be5cb3c47d942c5b3647661ec6f were inspected during this run. Their common Hunt family, immutable tag, true-exit accounting, and native receiving energy remain inherited premises; this audit does not replace their construction.

## Reconstructed estimates

1. For |v| <= R, the ratio r_b(v') |v'-v|^(d+sigma) is at most C(1+R)^(d+sigma). Thus epsilon_R 1_{|v|<=R} r_b(v') is a genuine part of the actual compensator. It need not be even by itself, since it is used only to restrict a nonnegative energy, not as a replacement physical generator.

2. Under its incoming joint measure, conditioning the true tag first on (s,x,v) removes the cross term in the squared prediction error. The incoming variance contributes at most r(M_c), and the receiving square is bounded by epsilon_R^(-1) times the original energy. The receiving value is the original trace at v', as required. The optimum after the product receiver is the risk of the restricted spatial marginal. This proves BPS5--6 without identifying two different posteriors.

3. The original even row gives the conditional maximal tail P(sup |V_t-V_0| > r) <= min(1,C t r^(-sigma)). One separates marks larger than r/2, uses their compensator upper bound, and applies the square-integrable martingale inequality to the remaining compensated jumps. All annular compensator drifts vanish by increment evenness. Integration supplies every beta-moment with 0<beta<sigma. Adding the removed tail changes the risk by at most its mass. Balancing R^(d+sigma) D and R^(-beta) proves BPS8--9, with constants independent of the native prelimit. No first moment is used.

4. The cancellation d[X_c+(L-c)V_c]=(L-c)dV_c is a pathwise integration-by-parts identity. It precedes any expectation, so it is legal also when sigma<=1. Symmetric annular cancellation permits the rescaled mark generator on bounded smooth spatial tests. The conditional row remains even and stable-comparable after the change j=tau w, although it is not a common scalar Markov row for the two colors.

5. At the fine face, convergence in probability of the focal position and of the independent noise permits bounded continuous approximations to a fixed optimal spatial decoder. This gives the stated upper semicontinuity of the risk, in the correct direction. Its age integral is paid by BPS9. At the coarse face, positive-floor stable convolution is continuous in total variation under weak convergence of the input translations. The birth-strip moment bound puts a fixed amount of each color in a fixed ball. The positive continuous Student receiver then gives a common density lower bound on a fixed output ball, uniformly for L in the compact positive interval. The observed birth coordinate is retained throughout. Further independent convolution cannot lower Bayes risk.

## Fragile step: sign and conditioning of the full current

For output posterior u, the derivative of homogeneous binary risk with respect to the color-i density is (i-u)^2. Increasing tau adds the independent stable copy at rate A0 tau^sigma and reverses the actual focal evolution at rate tau^sigma. For an actual jump j,

    -[(I-u(y+j))^2-(I-u(y))^2]
       = 2(I-u(y)) Delta_j u - |Delta_j u|^2.

Conditioning under the actual copied prior gives Cov(I,q|s,O=y) in the first term and E[q|s,O=y] in the second. The independent copy contributes +A0 |Delta_j u|^2. This recovers precisely BPS18, including the complete negative coefficient qbar-A0 >= lambda-A0.

At every positive tau-floor, the stable density has integrable symmetric second differences with norm bounded by C min(1,|j|^2 h^(-2/sigma)). Their mark integral is C/h. Multiplication by tau^sigma gives the locally integrable C/tau density-evolution bound. Positive-floor relative score bounds give the corresponding finite paired risk terms. Cutoffs can therefore be removed on compact positive age intervals. This does not assert an integrable bound down to tau=0.

## What this audit does not prove

The critical C R/tau upper bound is insufficient for the fine-to-coarse contradiction. There is no assertion of a common scalar Markov closure, an integrable Osgood clock, or a uniformly positive density at a prescribed terminal time. The archive's terminal-singularity examples are cited only as warnings; their constructions are not newly audited here. NOC applies conditionally if a full-current estimate with its stated integrable clocks and vanishing native error is proved.

The new result is an unweighted spatial native-risk estimate and an exact scalar current with both endpoint faces. The original uniform Hölder problem remains unresolved.
