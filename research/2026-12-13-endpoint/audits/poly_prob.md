# Probability and matrix audit of All finite ellipticity ratios near order two

**VERDICT NO_GAP_FOUND**

## Scope and version

I read the problem between the target markers in `research/2026-12-13-endpoint/audit_packet.md` (Git blob `9d84396a4b26fd08d55078190bbb9ffed4036c8d`) and all 808 lines of `research/2026-12-13-endpoint/proof/endpoint.tex` dated 13 December 2026. Local hashing gives the requested blob `7653f4d78b71301fa61f129ef9e7995975aae11b` and SHA-256 `d84338348f51b3b50508e6f995c76b42075b616a5df5261438c65641af5efdb5`. References below use those source lines. The packet's separate link to `../../launch_message.txt` was unavailable at that path and its object was unavailable to the local Git reader. My target is the complete text in the packet. I cannot independently certify the transcription.

I checked the probability space, matrix estimates, adaptive geometry, local test, transition counts, exponent budget, and the transfer to the projection and observation arguments. I used the following local sources, with blobs verified from file contents.

| Source under research/ | Git blob | Use |
| --- | --- | --- |
| 2026-12-13-characterization/proof/overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` | §1 and Theorem 1, the annular process construction, and the direction from position overlap to an exponent |
| 2026-12-13-explicit/proof/directional.tex | `7cd2df06801c74e9c5bf5323f1379fde931e310d` | Rule convention, definition of $\beta$, §§6–7 including the proof after (10) |
| 2026-12-13-thresholds/proof/thresholds.tex | `50b7746bb5cd83f07008a261c2822928fb35a93c` | §6 convention for $R_c$ only |

I did not use the separate ratio-dependent result in the packet, other drafts, or earlier reviews. This audit addresses the stated sufficient interval. It does not establish a classification outside it or independently certify unrelated results of the cited papers.

## The most fragile step

The partition depends on the process law and the shifts. The energy $G_j$ even uses the partition at level $j+m$. I tested whether those dependencies break either the face estimates or the martingale estimates.

1. Work on the product of $\mu$ with the independent shifts. For fixed $z$, the parent and $U_j$ are functions of earlier shifts. The new time and velocity fractional coordinates are uniform conditional on that past. Given the new bins, the spatial shift is still uniform and removes the effect of the shear. Hence the conditional law of the whole vector of fractional coordinates is a fixed product law, including on paths through null cells. The minimum face distances are independent across levels in this experiment.
2. Instead fix **all** shifts and sample $z$ from $\mu$. The matrices of every cell and the selection of its grandchildren are deterministic. Thus $G_j$ and $p_j$ are constant on each level-$j$ cell, and the event indicator $I_j$ is known by level $j+2$. All conditional determinant and parity estimates hold in this experiment. No independence of descendants from their ancestors is required. The cells are countably indexed, with Borel dependence on shifts by integration. The interior intersection tests can also be checked on a countable dense set, since the margin condition is open and each full tile is the closure of its interior up to half-open faces.
3. Combine exceptional probabilities by integration and a union bound. In particular, do **not** first condition the Bernoulli estimate on the good energy event. For each parity the unconditional exponential moment of $\sum(I_j-(e-1)p_j)$ is at most one. After both tail estimates and the energy estimate, $\sum I_j\le (1/2+(e-1)/4)\epsilon N<\epsilon N$.
4. The margin set $E$ of lines 376–385 depends on future shifts too. For a fixed partition, summing over failing cells gives mass at most $2\mu(E^c)$ at each level. The joint error through level $N$ is bounded by $4D(N+1)^2 b^{-\epsilon N}$ in addition to the pointwise margin error. For every point of $E$ inside such a good cell, changing velocity by $a_N$ changes each ancestral velocity coordinate by at most $b^{-N}$. This leaves every bin center defining the spatial shear fixed. Hence the segment estimate applies with the mass of at least half the cell. Finally the bad event for the intrinsic ball itself is independent of the auxiliary shifts in the sense that it is a function of $z$ alone. Its probability under $\mu$ equals its joint probability. There is no need for one shift sequence or one partition to work for every $N$.

This separation of the two experiments resolves the main possible dependence problem in lines 314–401 and 618–696.

## Flux, matrix estimates and local tests

**Lines 146–184.** Integrating the compensated jump formula gives the two boundary laws divided by three. Taylor's remainder has weight $1-a$, so its radial trace integral is $|\mathbb S^{d-1}|/(2\Delta)$ before multiplying by the upper bound. Keeping all marks of length at most $a$ gives the isotropic lower matrix by angular integration, with the factor $1/d$. The remaining incoming and outgoing measures each cost at most $\Lambda |\mathbb S^{d-1}|/\sigma$. The transport derivative of a compact test is bounded even for a starting law without moments.

**Lines 201–312.** Conditional summation over positive-mass children drops a positive semidefinite measure on null children. This produces the required supermartingale inequality, including the first step since $S(\mathbb R^D)+\delta I\preceq K I$. Congruence reduces the update to powers of one positive matrix. Weighted harmonic and arithmetic bounds therefore apply without assuming $U_j$ and $A_j$ commute. The recursion implies
\[
 \sum_{j=0}^{N-1}\min(Y_j,1/2)+Y_N\le\sum_{j=-1}^{N-1}W_j.
\]
Each tracking failure costs at least $1/2$. Moving weight $t$ to or from the eigenvalue with largest absolute logarithm costs at most $(2d+2)t^2=t/2$ for the chosen $t$. Combining with ordinary weighted AM–GM gives the positive-part exponential bound. The determinant powers telescope to at least $\sqrt{\delta/K}$, leaving a strictly negative exponent since $2\Delta L<t\epsilon/4$.

For variation at lag $m$, retaining the pairs with eigenvalue $1$ in the weighted variance of the square roots gives $1/(4d)$ times the squared Frobenius deviation. Conditional expectation adds the missing trace term with coefficient $1/(2d)$. The resulting factor is at most $1-G_j/(4d)$. Within each residue class start the product with $(\det A_a)^{1/(2d)}$, whose expectation is at most $\sqrt K$. The final factor is at least $\sqrt\delta$. The class tail is at most $\sqrt K e^{-\Delta L N}$, so the sum of energies is at most $12md\Delta L N$ outside the stated exceptions. This argument permits arbitrarily small positive $\Delta$ at a fixed tuple.

**Lines 338–458.** The squared norm of $L_i^{-1}L_j$ uses $U_i^{-1/2}U_j U_i^{-1/2}$ and is at most $(e/b)^{j-i}$. The common point of the tiles bounds the velocity-center difference, hence the shear. The face count has exponential moment at most $1+8(e-1)D^2\kappa/(1-e\alpha)$. Even at $D=3$, $40D^2\kappa<\epsilon/2$ follows from $D^9>5120$. The true lower matrix in the preceding margin argument dominates a constant times $b^{-(3/2+2\Delta)\Delta N}I$. On tracked cells the artificial relative error is bounded by $C b^{-(5/2-2\Delta)\Delta N}$, eventually below $\eta$ uniformly in the rule. The separate $B$-error has summed probability at most $B(\mathbb R^D)b^{-\lceil\epsilon N\rceil}/((1-b^{-1})\eta)$.

In the parent chart, multiplying by $h_j$ cancels the time scale and gives the Hessian congruence by $U_j^{-1/2}$. Freezing on descendants costs at most $8ed^2D^2 e^{24} b^{-24}$ apart from the two $\eta$ terms. In $A_j$ coordinates the normalized flux on null descendants sums exactly to $I-\mathbb E_j M$. This is essential. The quadratic remainder of $M-I$ and this extra mass cost at most $G_j$ times the sup norm. The linear term uses the squared mean Hessian bounded by its conditional second moment. The squared operator norm of $U_j^{-1/2}A_j^{1/2}$ is at most $e$, as required.

**Lines 460–616.** The full volume is $h_j^D\det U_j$. A child meeting the parent margin is full because its diameter in that chart is below $\kappa$, and likewise for grandchildren. The inverse one-step coordinate bound $4D b^{3/2}$ includes the time-to-position shear. Thus the support enlargement in grandchild coordinates is at most $32D^2/b$ and the child volume fraction at most $2b^{-1/8}$. The derivative estimates apply to a single convolution of the union, with no factor for the number of selected cells.

The inverse covariance has blocks $(6/l^3,-3/l^2,2/l)H^{-1}$ in upper triangular order. This gives the velocity score covariance $2H^{-1}/l$ and the covariance time cost $4d/l$. The time faces cost $2/\tau$. Pulling the mean error back to disjoint child cubes and summing gives at most $400D^4\alpha\tau^{-3/2}=400\sqrt e D^{-268}$. With the volume term this is below $D^{-30}$.

Pairing the centered score quadratic with any unit Frobenius matrix gives standard deviation at most $\sqrt8 e/l<8/l$. By duality the pointwise Hessian estimate has no extra dimension factor. Multiplication by $\chi$ and $\chi^2\le\chi$ give the factor $\sqrt{M_*}$ in the integrated norm. Small times and cutoff derivatives cost at most $100d b^{-2}+2\tau dD^{32}+20\sqrt d D^{16}\sqrt\tau<D^{-40}$. Also $G_j\le3d$ by expansion. The two commutators and the $b^{-22}b^{13}$ error fit the stated remainder. Young's inequality costs $720000 L^2G_j$ for the square-root term in the final supremum inequality, leaving room for $600LG_j$. This proves the local probability estimate with the advertised constant.

## Exponent and exception budget

The displayed order assumption implies $d\Delta L^3\le 5.4\cdot10^{-14}/D$. Consequently
\[
 D\big(D^{-12}+10^7\cdot12m d\Delta L^3\big)
 \le 3^{-11}+0.00031104 < 1/256.
\]
For transitions $k=0,\ldots,N-1$, remove the first $\lceil\epsilon N\rceil+1$ and last $m$. The remaining parent index $j=k-1$ is in the admissible range. Remove at most $\epsilon N$ failed predictions, $2\epsilon N$ failures of interiority at $j$ or $j+1$, and $\epsilon N$ selected events. This totals at most $5\epsilon N+50\le6\epsilon N$ eventually. The other exceptions already hold simultaneously. Each remaining grandchild was eligible for selection and failed its strict inequality.

For a discarded transition the inverse determinant quotient costs at most $e^d$. The trace maximal estimate and arithmetic matrix mean give $\det U_N/\det U_0\le b^{N/1000}$ outside the stated event. Starting with $\mu(P_0)\le1$, the base-$b$ loss per level is at most
\[
 1/8+6\epsilon(D-1/8)+6d\epsilon/L+1/1000
 \le 1/8+6/64+3/(64L)+1/1000<1/4.
\]
For the intrinsic ball the velocity displacement is at most $b^{-(2\epsilon-2\Delta)N}$, and the time shear contributes at most $\sqrt d b^{-4\epsilon N}$. Both fit the margin. In the exponent conversion $4\epsilon D=1/16$, $3/(4\sigma)\ge3/8$, and $(1+4\epsilon)d\Delta/\sigma<1/16$. The desired strict inequality follows. Geometric interpolation changes constants only. The exceptional decay can be arbitrarily slow as the tuple varies, but for each fixed tuple it gives some $c>0$.

## Projection, launch, and PDE hypotheses

The conditional maximal inequality uses compensation of small symmetric marks and a count of larger marks. It works after selection of a stopping time. A path starting in the slice box remains in the forward portion of the enlarged ball for a time $c_1r^\sigma$ with probability at least half. Integrating this bound justifies the slice estimate without pointwise regularity of the law. The exception costs $O(r^c)$ in the integrated self-mass estimate because a probability is at most one. Choosing $(q-1)Q_0<c$ absorbs this term. Expanding one convolution factor and summing Gaussian annuli yields the claimed $q$-power bound.

In [E], $\sigma\beta=(q-1)/q$. Our $3(q-1)/4$ is smaller for $q<4/3$. The paired Gaussian difference costs $C |w|^2r^{-2}\phi_{2r}$ for $|w|\le r$, while larger translations have total weight $Cr^{-\sigma}$. The transport commutator has the same scale. These estimates give both inputs of (10) with the same exponent. Interpolating the characteristic average between $L^1$ and the squared Fourier slicing bound $Cr$ saves $r^{1-1/q}$, leaving $r^{(q-1)/(4q)}$ with the stronger input. The velocity-test error decays since $pd(1-1/q)<2$. These three restrictions on $q$ permit a common choice above one. Low-frequency equicontinuity follows from bounded transport on the velocity cutoff and integrable paired differences. Tight starts suffice for the global $L^1$ step. No contrast restriction from [E]'s earlier phase argument enters.

The first selected background jump has rate $ch^\sigma$ on bounded pre-states and uniform post-velocity in the prescribed ball by predictable thinning. Earlier selection costs at most $ch^\sigma$, leaving a lower bound on the launch density. After conditioning on a launch and a velocity cube, the future drivers are fresh and the scaled initial distribution is allowed. The event restriction is used by domination with a velocity cutoff. For $r=h^{1/\sigma}$ the factor $(hr)^{-d(q-1)}$ cancels against $\sum p_j^q\le C(hr)^{d(q-1)}$ with bounded spatial overlap. The time integration uses $u=l+ht$ at fixed $t$, hence $du=dl$. The resulting uniform $L^q$ bound permits approximation of each fixed positive-measure set **before** choosing $h$. The actual occupation dominates $ch^{1+\sigma}$ times that submeasure. This gives a positive mass on every such set in every strong limit, without a quantitative lower bound on $q-1$.

Finally, [O] uses the same observed pair $(U,X_U)$, both starts at rest, and the same rule. The class proved here contains its binary tests and is stable under the boosts and kinetic scalings. The direction needed in [O] uses $A^2\le CP$ and $\beta_*\ge cP$. Its localization clips essential bounds, truncates the excess after pairing the small jumps, and obtains a Borel rule for a continuous residual interval. This does not impose an annular cutoff on the PDE. The local classical convention of [O] is explicitly retained. The assertion covers every finite positive ratio at the specified orders with constants allowed to depend on the tuple. This is precisely the infinite critical-ratio case in [T].

**Issues.** I found no mathematical gap in the audited implication. The absent separate problem-source file limits the independent provenance check described above. It does not affect the comparison with the target in the packet.
