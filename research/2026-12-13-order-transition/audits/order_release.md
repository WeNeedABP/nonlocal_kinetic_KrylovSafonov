# Independent mathematical review of Theorem 1

**Verdict — NO_GAP_FOUND.** I found no material issue in the stated theorem or its application to the reproduced problem.

## Version and provenance

On 2026-12-13 I reviewed the argument from scratch using only the following two files under `research/2026-12-13-order-transition/` and mathematical reasoning. I recomputed the SHA-256 digests and the manuscript's Git blob ID from the bytes read.

| Input | SHA-256 |
| --- | --- |
| `proof/order_transition.tex` | `20efcc60ecdc752b4962450d417eed5b374c5bdc49f828142e9409c90489af07` |
| `audit_packet.md` | `c547c40d66e356b203fdd5daeb4e93f047c28a3ac8b35564e4be82b7004a7fc8` |

The manuscript digest and blob `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b` match the packet. I used the marked target as reproduced. I did not independently compare it with the full launch message.

## Checks

- **Parameters and losses.** For $P=1/(2s)$ the strict margin $\min(P,2P-1)>P/2$ is uniform on each allowed compact interval. The recursion follows by using $H\le 2P-1$ for $q_m\le1$ and $H\le P$ above one. The mark bound and $r_j^{-\sigma}=b^j$ give the geometric density bound and finite uniform second moment since $2P>1$. Averaging a short pulse over its phase gives the $O(b^{-h}\log b)$ tail. For long pulses the peak rate instead costs $b^L$, absorbed by the length cutoff. The background bin index shift costs $b^{M+2}$, covered by the choices of $B,\lambda$. The long-length tail exponent $(1-\eta/4)(1+\eta)>1+\eta/2$ survives the union.
- **Feedback.** Conditioning on the design, background and clock times leaves fresh signs and noises symmetric given the past, including at rounding ties. No conditioning on successful resets or realized squares is needed. For fixed offsets distinct selected levels use disjoint rings. Each stopped coordinate crossing under its square cap contributes at least $b^{2\nu p}/(2d)$ to the combined log exponential. This gives the joint bound despite feedback. The subset costs are summable since $2^{-p}b^{2\nu p}$ grows geometrically. For small background bins the two tail ratios grow at least as $b^{2\nu p}$ by $q_M\le P-100\nu$, $2P_->4/3$ and the small fixed $\lambda$.
- **Square iteration.** Each enlarged block has $O(\log b)$ exceptional cycles including clipped periods and their successors. On the others, partial increments control the forecast by integration by parts. Changing periods adds exactly $v_h/r_i-D'$ modulo one. The first pulse costs one factor $b^\nu$ in velocity, and the second perturbs the forecast by $O(\zeta\log b)$. The four run factors multiply. Splitting adjacent cycles by parity gives independent truncated products before inspecting signs. The summed square cost in lattice units is at most $C b^{2\nu}(\log b)^5 b^{1-\min(q,1)+\nu}$ plus the exceptional and negligible noise costs, within the $10\nu$ allowance even for $q>1$. The adjacent and farther prefix bounds then cost $2b^{-P+1/2-\min(q,1)/2+6\nu}$ and $O(b^{-(2P-1)+4\nu})$, sufficient for the next step.
- **Decoding.** Deleting last affected levels puts every retained long correction after both resets. Subtracting its realized flight contribution preserves the estimates on all other realized increments. The sum of rounding weights is at most $2N$ across levels. List entropy costs at most $(1+2\eta)dPn$ in base $b$. Conditional on the true drivers and shared phases, false offsets retain independent uniform torus pairs. The two tests beat that cost by more than $2\eta dPn$ before fixed combinatorial factors. The resulting averaged error absorbs the full $O_b(b^n)$ rate and permits one design for both labels.
- **One classical equation.** Early exit costs $O_b(t_0^2/\delta_n^2)=o(1)$ once. The common decoded multiplier is approximated against the sum of the two stopped occupation measures. Cutting at $r_n^2$ loses $O_b(r_n^{d-\sigma})$. Symmetrization preserves the bounds. In flight coordinates the smooth annular perturbation is bounded in each spatial norm, and centered differences justify differentiation using two additional derivatives. The stopped formula uses bounded transformed tests and charges the entire omitted large-jump rate $c_\lambda<1/8$ per label, requiring no first moment. Both comparisons therefore evaluate the same solution.

## Scope

Time reversal with spatial reflection gives the required transport sign. Continuity moves the gap inside the open time interval. Restriction retains the full velocity exterior, the source vanishes, and the multiplier is even at every sender. Centered differences justify projection, and simultaneous spatial and velocity dilation multiplies the kernel coefficient by $\alpha^{-\sigma}$. The result refutes the general estimate with fixed sufficiently large dimension and ratio throughout each compact interval in $(0,3/4)$, including intervals crossing $1/2$. The argument does not cover arbitrary dimensions or ellipticity ratios and gives no conclusion for $s\ge3/4$.
