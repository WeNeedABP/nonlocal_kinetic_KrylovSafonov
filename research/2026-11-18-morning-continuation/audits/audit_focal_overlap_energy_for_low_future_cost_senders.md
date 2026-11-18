# Review of the fractional overlap bound for low-future-cost senders

18 November 2026. Independent written review by /root/audit_geometry.

~~~text
CANDIDATE_VERSION: JOC29 v1, b53a8c1097b9c16db529e13c9cad2c7d1fc3dbab
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate reconstruction of the frozen current, jump accounting and dyadic sum
~~~

**SCOPE_CHECKED_AND_NOT_CHECKED.** Equation (3) bounds one sum over all dyadic radii for the same original sender populations, with their predictable compact and low-future-cost gates. I checked the native state/left-limit versions, the PCL lower bound at postjump states, the bracket payment and the distinction from all compact senders. Removal of the low-cost gate, and the [unrestricted classical estimate](../../../docs/research/TARGET.md), remain open. [Frozen candidate](../notes/root_focal_overlap_energy_for_low_future_cost_senders.md)

## The original potential at ordinary times and actual jumps

At fixed \(\alpha\), classical approximation, horizon \(T\) and finite \(M\), MCF3 defines the deterministic Borel value \(g(v)K_i^T(t,x,v)\) as the conditional remaining integral of the nonnegative complete running cost under the original physical row. Include any revealed birth coordinate in the state. On the actual law of bit \(i\), write \(N_t=E_i[A_{t_f}\mid\mathcal F_t]\) and use the càdlàg version \(U_t=N_t-A_t\). The integral \(A\) is continuous and bounded by \(CM\) since \(g,b_i^T\) are bounded and \(\int ds/(T-s)=M-z_0\). Thus \(0\le U\le CM\), \(U_{t_f}=0\), and the square formula between \(t_0\) and \(t_f\) gives exactly
\[
 E_i([N]_{t_f}-[N]_{t_0})
   =2E_i\int U_{t-}\,dA_t-E_i U_{t_0}^2
   \le CM E_i A_{t_f}.
\]
Every actual physical jump contributes \((\Delta U)^2=(\Delta N)^2\) to the left side. Any other martingale energy stays available in this upper bound.

There are two different version requirements. At each deterministic time the Markov conditional expectation identifies \(U_t\) with the stated Borel state value almost surely. Càdlàg paths give equality with \(U_{t-}\) for ordinary \(dt\,dP_i\)-almost every sender. For a postvalue at an actual jump one needs the conditional continuation **at that jump time**. The native smooth common family can restart there. NLA1 identifies its full original row with GSM's \(q_s\), and GSM sections 4.2–4.3 construct it by a time-inhomogeneous pathwise-unique small-jump strong flow interlaced with independent finite-rate proposals. Conditional on the stopping time and the actual state with its retained tag, the fresh driving increments implement exactly that original continuation. This yields \(U_\tau=g(V_\tau)K_i^T(\tau,X_\tau,V_\tau)\) at each successive mark on a finite annulus. Countably many annuli cover all physical jumps. This argument does not require phase continuity of the sharp classifier or value. The gate and sender in the squared increment use the predictable \(U_{t-}\), so the resulting nonnegative cost of a proposed mark is predictable as a function of \((t,\omega,w)\) and is eligible for compensation. Deterministic-time Markov identities alone would not justify substituting an arbitrary version at jump times.

## MOST_FRAGILE_STEP_RECONSTRUCTED

PCL13 uses equal raw focal outputs, opposite immutable bits, the same original MCF continuation with its full bad-level and displacement costs, and \(z\) in PCL's prescribed finite prefix. For the selected marks \(|w|\le1\), both post-ground values exceed a fixed \(g_*>0\) on the prehistory compact enlarged by one velocity unit. Nonnegativity of \(K_i^T\) converts PCL13 into the lower bound \(U_0^{\rm post}+U_1^{\rm post}\ge L(t)\). The two predictable source values sum to at most \(L(t)/2\). Consequently
\[
 (\Delta U_0)^2+(\Delta U_1)^2
 \ \ge\ (\Delta U_0+\Delta U_1)^2/2\ \ge\ L(t)^2/8 .
\]
This is a pair of actual one-particle mark costs. It requires no shared evolution after receipt.

For \(r=r_j(t)\), transform to \(y=F+uw\) on the compact cheap sender submeasure. The lower flat channel has output intensity \(\lambda u^\sigma r^{-d-\sigma}\mu_{i,t}^c(B_r(y))1_K(y)\,dy\,dt\). Matching its smaller color density gives exactly \(\lambda u^\sigma r^{-\sigma} B_c(t,r)dt\) total common mass. Each matched marginal is dominated by its respective flat channel. A lifting on the Borel records can include \(U_{t-}\) among the sender coordinates.

At any fixed nonzero physical \(w\), let \(j_*\) be the largest index with \(u|w|<r_{j_*}\), when one exists. Reverting to the physical \(dw\) density, the **sum** over all scales at this sender is bounded by
\[
 \lambda u^{d+\sigma}\frac{r_{j_*}^{-d-\sigma}}{1-2^{-d-\sigma}}
 \ \le\ \frac{\lambda}{1-2^{-d-\sigma}}|w|^{-d-\sigma}.
\]
The gates and the marginal matching factors only decrease this sum. Thus the simultaneous charge is bounded by one fixed multiple of the full true row. Compensating the predictable squared mark cost, using its identified postjump realization above and then (1), pays the sum with \(CM\sum_i E_i A_{t_f}^i\). Finite truncations and monotone convergence justify (3) even when \(r_0(t)\) has no positive lower bound. The full mark bracket has been spent once. MCF6 permits horizon integration of the original mean costs over its specified interval. The left-limit version can be made jointly measurable in the horizon by taking left limits along deterministic dyadic times of its Borel state values. The fixed-\(\alpha,M\) native residual belongs to the original MCF6 order.

## The gate and the open comparison

For almost every eligible \(t\) with \(uL(t)>0\), summability implies \(r_j^{-\sigma}B_c(t,r_j)\to0\). For the full two compact-gated sender laws, FEF instead gives a lower bound \(cr^\gamma\) when its bounded-start and elapsed-time premises hold with the needed constants on the actual population. Compact initial fibers of positive mass could provide that input if established uniformly. JOC's bracket estimate itself needs no full-space ball supply. Integrating the two omitted ball masses over \(K\) bounds \(B_{\rm all}-B_c\) by \(|B_1|\sum_i P_i(G,U_{t-}>L(t)/4)\). An ordinary bound on \(E_i U_t\) supplies no \(r^\gamma\) factor in this difference. A matching lower bound on the cheap subset or a stronger high-cost payment is still required.

**ISSUES.** No material gap found under the stated original-family and finite-prefix assumptions. The result grants no arbitrary-history Markov restart, no upper bound for the full compact-gated overlap, and no identification of BSH28's outward hinge law with MCF's original classifier law.

**SOURCE_AND_HYPOTHESIS_CHECKS.** I read MCF v1 (6089f1d8d659daccad4dc4132495015b6910bfac, review 745229ee9c4c388957e2c46f64c4c8caa90266bd), PCL v1 (220cbeaefadbd7f3d512ba72298355b5877ae06d, review 4e7c9f6908457bc9836e7c4c2ee49d20c4f96276), FEF29 v1 (b195755a5ba85d219d70d19528dd701c0a9de40b), and the native continuations in NLA v2 (a0b78dd9cf86ae5c47327a3028c7754b878fd8e9) and GSM v2 (56bc611c05c4d75045a0b37a1f0ff2e354fced1a) at their stated use points. The MCF cost, classifier and law remain fixed during the mark matching. This is a written mathematical audit.
