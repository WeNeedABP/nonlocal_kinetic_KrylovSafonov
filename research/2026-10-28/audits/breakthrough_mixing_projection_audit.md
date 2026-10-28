# Independent audit of the compact-limit mixing reduction

Date: 27 October 2026.

## Verdict

**No gap found in the compactness, lifting, or hierarchical-coupling arguments of `work/breakthrough_mixing.md`, conditional on the stated CSO and LNM inputs.** In particular, LNM genuinely applies to arbitrary positive same-time subcouplings; it is not restricted to coadapted path couplings. Its constants stay uniform over the couplings constructed in the note.

This audit read the complete source versions

- `canonical_same_clock_overlap_reduction_20261027a.md`, blob `04968ccba7b34aa3f147df2648ad9d970a3085e4`;
- `logarithmic_near_meeting_budget_20261027a.md`, blob `984b9a4fe173fcb33546a62e9c9fc709963c1ac1`.

They were fetched at commit `055480d0f65a62d408e1dc4648bffb9277e7092a`. This does not re-audit every upstream ingredient used to derive CSO from failure of the original Hölder theorem.

## 1. Arbitrary timewise subcouplings are within LNM's stated scope

CSO supplies one receiver mean $m_n(t,x)\in[0,1]$ and two actual occupations with

$$

 \int m_n\,d\nu_n^0+
 \int(1-m_n)\,d\nu_n^1\le D\alpha_n.

$$

If a positive measure $\gamma_n(dt,dx,dy)$ has first and second marginals dominated by those occupations, nonnegativity immediately gives

$$

 \int[m_n(t,x)+1-m_n(t,y)]\,d\gamma_n\le D\alpha_n.

$$

There is no conditioning or signed term in this step. In addition, $\gamma_n(1)\le T$, since either occupation has mass at most $T$. LNM1 therefore applies with the same

$$

 C_0=D+(L+E)T

$$

to every such choice of $\gamma_n$. This includes the transport-plan lifting and the hierarchical matching in the new note. No cost depending on a number of cells, on a disintegration, or on a pathwise coupling enters.

The sharp spatial modulus is required on the one fixed receiving compact at every observation time. CSO explicitly includes that compact in its joint TVA/TRC approximation. Its affine normalization and fixed clipping produce only an $O(\alpha_n)$ modulus loss. A modulus constant fixed above one would not suffice, but it is not substituted here.

## 2. The fixed-mass separation is correctly used

For mass $m>0$, LNM and concavity of $r^{\alpha_n/(1+\sigma)}$ imply

$$

 \int\min(1,|x-y|)\,d\gamma_n
 \ge m\left(1-\frac{C_0\alpha_n}{m}\right)^{(1+\sigma)/\alpha_n}.

$$

For $C_0\alpha_n/m\le1/2$, the lower bound $m\exp[-2(1+\sigma)C_0/m]$ is positive and independent of $n$. In the common-component argument, the limiting common mass need not have a structural lower bound. This is harmless: once that one limiting mass is positive, it is fixed along the subsequence, and the contradiction follows for sufficiently large $n$.

## 3. BV compactness preserves the physical clock

Adding an independent exponential killing time realizes the discount exactly. Every extended projected path travels with speed at most $V_*$ until its single cemetery jump and has metric variation at most $V_*T+1$. Taking expectations bounds the variation of its laws in bounded Wasserstein distance. No bound on an exit intensity is used or needed.

Replacing each law curve on a time interval by its measure-valued average costs at most interval length times that interval's variation. Compactness of the finite family of interval averages and a refining-partition diagonal extraction give strong $L^1$ convergence in time with values in the weak spatial topology.

This is stronger than ordinary weak convergence of spacetime measures. In particular, it rules out losing the clock in the subsequent transport-plan construction.

## 4. Common-component lifting is valid

Let $\lambda=\nu^0\wedge\nu^1$. Because each occupation is dominated by $dt$ in its time marginal, its disintegration satisfies $\lambda_t\le p_t^i$ almost everywhere. The measurable kernels disintegrating near-optimal transport plans from $\bar p_t^i$ to $\bar p_{n,t}^i$ may therefore be applied to $\lambda_t$ on both sides.

The resulting product-over-the-common-source measure has mass $\lambda(1)$. Its two marginals are dominated by the actual extended occupations. Any cemetery leakage costs at least one in one of the transport plans, so the leakage tends to zero. The triangle inequality bounds the live/live transport cost by the sum of the two approximation costs. Restriction to live pairs and scalar reduction to a fixed half-mass retain marginal domination.

All the operations occur at the same $t$. Measurable transport selection on the compact metric space is standard; an approximate finite-partition selection also suffices. The proof therefore establishes the claimed contradiction with LNM without requiring densities or a coadapted path coupling.

## 5. One hierarchical coupling pays all scales

The bottom-up matching construction is correct. After matching the maximum possible mass in each child, each child has residual mass on at most one side. Matching residuals across children can increase agreement in their parent without changing any finer agreement. The final mass is the minimum of the total marginal masses.

For the resulting one coupling, agreement at level $j$ implies distance at most $2^{-j}$. Consequently the number of agreeing levels is bounded by one plus the truncated logarithmic distance divided by $\log2$. This proves the sum bound from one use of LNM. It does not commit the invalid step of summing independently optimized couplings.

To pass the result to the limit, choose dyadic cells with boundaries of zero limiting occupation mass. Boundaries here should be understood **relative to the compact spatial space $K$**; an outer boundary of $K$ need not have zero mass. A shift avoiding the countably many coordinate-marginal atoms gives the required relative boundary property. Almost-everywhere-in-time weak convergence then gives convergence of all cell masses, and dominated convergence passes every fixed finite sum.

## 6. Scope of the conclusion

The arguments prove that every compact projected limit of the canonical failure sequence consists of two nonzero mutually singular occupations, with the stated summable coarse-overlap profile. They do not prove that a common component exists.

Projected compactness alone also does not construct limiting Markov martingale solutions with a common state-only kernel. The note's section 5 correctly distinguishes an averaged forward coefficient from a history-dependent predictable coefficient in pathwise martingale identities. Passing killing conventions to a limiting path law is another issue to retain if that law is used later. None of these extra interfaces is needed for the measure-theoretic compactness and coupling results proved here.

For clarity, introductory descriptions of “limiting uniformly elliptic kinetic laws” should be read subject to that later qualification. A theorem excluding exact spatial separation for an appropriate admissible limiting class would be a new rigidity theorem, not a consequence of the audit.
