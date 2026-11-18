# A positive frequency of regular coefficient patches suffices

**DPC29 v1, 18 November 2026.** A single earlier open box of small solution oscillation propagates by the unrestricted support estimate. This yields a classical Hölder criterion requiring regular coefficient patches only at a positive lower frequency of dyadic scales. It permits arbitrarily long successive runs of scales with no such patch. An explicit velocity interface has this property and is not uniformly porous.

Use the exact target, \(\sigma=2s\), and the CB7b classical convention. Say that a coefficient class has a uniform local interior estimate if the target's estimate on the normalized cylinder holds for its bounded classical solutions with bounded source, with fixed exponent \(\alpha_P>0\) and constant \(C_P\). A concrete choice throughout is the angularly homogeneous class with arbitrary even \(a(t,x,v,w/|w|)\), or a symmetric measurable mark partition with at most \(N_0\) cells and arbitrary coefficient functions of \(t,x,v\) on those cells. Their existing local estimates are AH and FP. Different certified patches can use different classes and partitions, provided the local constants are uniform.

## Reachable scale condition

Set \(\kappa=1/512\), \(a_*=\min(1/16,(1/8)^{1/\sigma})\), \(0<a\le a_*\). In a parent normalized to \(Q_1(0)\), a certified patch consists of an earlier intrinsic \(Q_{r_P}(t_P,x_P,v_P)\) such that
\[
 -5/8\le t_P\le-1/2,\quad |x_P|,|v_P|\le\kappa,\quad
                         a\le r_P\le a_* .                           \tag{1}
\]
The supplied physical equation on this patch, in its own kinetic units, belongs to a class with the stated local interior estimate. All velocities of the exterior data over its time-space projection are available from the bounded original strip. Its equation cylinder and time-space projection fit strictly inside the parent margins by (1). There is no coefficient restriction in the rest of the parent.

At each target center \(z_0\) use the fixed initial radius \(R=\min(1/4,8^{-1/\sigma})\) of NB2. Let \(\mathcal G(z_0)\) be the positive integers \(n\) for which the physical parent \(Q_{R2^{-n}}(z_0)\) has a certified patch in its own normalized coordinates. Assume uniform constants \(\vartheta>0,C_0<\infty\) give
\[
                \#\{\mathcal G(z_0)\cap[1,n]\}\ge\vartheta n-C_0
                \qquad(n\ge1) .                                     \tag{2}
\]
Then the target's interior Euclidean estimate holds, with exponent and constant depending only on the structural tuple, \(a,\alpha_P,C_P,\vartheta,C_0\). The proof below gives exponent \(\beta\vartheta/(1+\sigma)\) for a structural \(\beta>0\) determined by the single-scale support and patch constants.

## Direct one-scale contraction

Let \(u\) be a normalized bounded classical solution on \(Q_1\), with \(|u|\le1\) on its full velocity strip and source norm at most \(\epsilon_0\le1\). Suppose (1) is present. In its own units the patch source is bounded by one and its data by one. Apply the known local estimate at the slice
\[
 t_S=t_P-r_P^\sigma/4,\quad x_S=x_P+(t_S-t_P)v_P,\quad v_S=v_P .
\]
There is a fixed \(b>0\), depending only on \(\alpha_P,C_P\), such that on \(B_{br_P^{1+\sigma}}(x_S)\times B_{br_P}(v_P)\) at that time the oscillation about the central value is at most \(1/4\). Take \(b\le1/4\) with \(2C_P(2b)^{\alpha_P}\le1/4\). Consequently one of the two signs satisfies \(1\pm u\ge3/4\) throughout this actual open target.

Choose a dyadic \(\rho>0\) with \(\rho\le\kappa,\ \rho^\sigma\le1/8\). From any point of \(Q_\rho\) there is a uniformly supported backward flight to that open box at \(t_S\). Its elapsed time lies in \([3/8,3/4]\). For example keep the endpoint velocities for the first and last \(T/8\) of the flight and take cruise velocities \(v_c+e/8,v_c-e/8\) for the two middle \(3T/8\) portions, with a fixed unit vector \(e\). The displacement determines \(v_c\); (1) and the late starting bounds give \(|v_c|\le 10\kappa\). The three velocity jumps are therefore separated from zero, their times are uniformly separated, and the deterministic path stays within position and velocity balls of radius \(1/2\). The target half-widths are bounded below in terms of \(a,b\). CB2's finite-annulus support calculation now gives a probability \(p>0\), uniform in all actual admissible rows, entrance locations and late points, of staying in the interior comparison box and landing in that open receiver at the fixed time.

Use CB7b's \(g=1\pm u+H(t+1)\), \(H=\|h\|_\infty\), and its nonnegative compact-velocity cutoff \(G\) which equals \(g\) throughout the above interior support path and target. The essential-source representative and finite inner-cutoff approximation give a genuine stopped comparison for \(G+o(1)(t+1)\). Here any CB7b extremal comparison row suffices, since the interval-wide conclusion on the receiving box was already obtained for the supplied original equation. The support bound is uniform for that comparison row. Every other stopped value, including velocity overshoots, is nonnegative. Thus \(1\pm u\ge3p/4-H\) on \(Q_\rho\) on taking the fixed-test approximation limit. Choose \(\epsilon_0\le p/4\); with \(\delta=p/4\),
\[
                   \operatorname{osc}_{Q_\rho}u\le2(1-\delta).       \tag{3}
\]
This contraction uses only the one patch in the parent where (3) is invoked. No smaller high-set cylinder, or favorable patch at intervening scales, is needed in this step.

## Nonlocal tails with missing contractions

Write \(r=\rho/2=2^{-\ell}\). Choose \(0<\beta<\min(1,\sigma)\) so that \(\theta=r^\beta\ge1-\delta\) and NB2's tail bound
\[
 2^{d+\sigma+1}\Lambda|\mathbb S^{d-1}|
       [r^{-\beta}/(\sigma-\beta)-1/\sigma]\le\epsilon_0/2
\]
holds. Fix one residue \(j_0\in\{0,\ldots,\ell-1\}\) and start the NB2 induction at physical radius \(S=R2^{-j_0}\). At index \(k\), its parent radius is \(S r^k\), and the clipped half-scale on which (3) could be invoked has physical radius
\[
                   S r^k/2=R2^{-(j_0+1+k\ell)} .
\]
Let \(N_k\) be the number of indices \(i<k\) for which \(j_0+1+i\ell\in\mathcal G(z_0)\). Use nested intervals with half-width \(A_k=\theta^{N_k}\), starting at \([-1,1]\). At a bad index keep the previous interval; its continued containment on the smaller cylinder follows by inclusion.

At every index, normalized by its own interval center and \(A_k\), the source from the original equation is bounded by \((\epsilon_0/2)r^{\sigma k}/A_k\le\epsilon_0/2\) after NB2's original global normalization. For \(j\le k\) we have \(A_j/A_k\le r^{-\beta(k-j)}\). This is precisely the estimate of earlier intervals used in NB2's full-velocity envelope, so the rescaled function is bounded by \(2r^{-\beta}\max(1,|v|)^\beta-1\) on the required full velocity strip. The contribution of clipping at \([-1,1]\) is at most the displayed tail bound for \(|v|<1/2\). The clipped function is unchanged in the interior parent and has source at most \(\epsilon_0\) on \(Q_{1/2}\), including the actual far receiving values.

At a good index rescale this half-cylinder to unit size. Its physical kernel still has the certified local form on the chosen patch, and the clipped solution is classical at all its equation points and bounded across its entire velocity strip. Apply (3); in the old normalized variables the result is on \(Q_{\rho/2}=Q_r\) and has oscillation at most \(2\theta\). An interval of half-width \(\theta A_k\) nested in the old interval can contain those values. This completes the induction without multiplying the amplitude at a bad scale.

Run these finitely many inductions for all residues. If \(n\ge\ell\), the good dyadic indices from \(1\) to \(n-\ell+1\) are partitioned among the \(\ell\) residues. At least one residue has
\[
  [\,\vartheta(n-\ell+1)-C_0\,]/\ell
\]
such good indices. For an index with actual half-scale exponent \(m\), its next full parent exponent is \(m+\ell-1\le n\). Hence by the time that residue reaches its last radius at least \(R2^{-n}\), every counted contraction has taken effect. Inclusion and the definition \(\theta=2^{-\ell\beta}\) give \(\operatorname{osc}_{Q_{R2^{-n}}}u\le C2^{-\beta\vartheta n}\). Small \(n\) and intermediate radii are covered by boundedness and inclusion. NB2's fixed initial normalization, essential-norm clipping, and ordered two-point physical-to-Euclidean estimate now give the stated exponent.

## A non-uniformly porous velocity interface

Choose a set \(G\) of positive integer digit depths with \(\#(G\cap[1,n])\ge c n-C\) but unbounded gaps. For example take the integer depths in \(\bigcup_{j\ge0}[4^j,\,2\cdot4^j)\). Starting with \([0,1]\), subdivide all surviving dyadic intervals in halves at each depth. At a depth in \(G\) retain only the closed left half, and at other depths retain both closed halves. Let \(F\) be the resulting closed intersection. At each marked depth an entire open right half of every still-surviving parent cell is missing, and a previously removed cell already lies in the complement except possibly its endpoints. During a long unmarked run there are intervals well inside a surviving coarse cell at scales far larger than the next removed intervals: all grid points at the level just before the next marked digit still have one admissible all-zero continuation there, apart from irrelevant outer endpoints. Thus there are intervals in which the largest complementary hole is an arbitrarily small fraction of their length. No uniform porosity constant works.

On every connected component \(I_k\) of \(\mathbb R\setminus F\) in the velocity coordinate \(v_1\), allow an arbitrary fixed two-cell mark partition, varying without restriction with \(k\), with arbitrary measurable phase/time coefficients on its two cells. On \(F\) retain only the original target bounds and evenness. For each target velocity \(v_0\), consider a central first-coordinate interval about \(v_{0,1}\) of length \(\kappa R2^{-n}\). Choose a fixed integer shift \(C_1\) large enough that this interval contains several full dyadic cells of depth \(n+C_1-1\) for every \(n\). Extend the outside of \([0,1]\) as open complement. Whenever \(n+C_1\in G\), this interval contains a complementary gap of length \(\gtrsim2^{-(n+C_1)}\) independent of the center. A fixed smaller velocity ball in that gap, with all transverse coordinates at the parent center, supplies \(r_P\ge a>0\) in parent units, with normalized center velocity at most \(\kappa\). Choose \(t_P=-1/2\), \(x_P=0\) in the parent chart, and shrink \(a\) structurally to fit (1). Throughout this patch the true coefficient has its own fixed two-cell form, so AH/FP's local estimate applies. The depth shift retains (2) with adjusted constants, uniformly at every target center.

The number and the identities of the slab partitions are unrestricted. PWC29's Rademacher choice of their radial selectors also gives unbounded fixed global Hilbert factorization norm here. The result concerns mean frequency of accessible regularity patches of bounded relative size. Neither such frequency nor a bounded global prefix deficit \(C_0\) follows from the full target's assumptions.

Inputs: CB2 and CB7b 2cd23572809bca17986841017590f6810fba2d10, independent audit 459c2645d03de762cdd828034494921b31aad6ec; full-tail iteration NB2 98b0ccf67dd52113fa215e4a5e93707b4d44edf3. The uniform local angular and finite partition results are respectively 62e895a2a7d0db0982908ac9bca8ee460b641e0c (audit 970d13f7606982d9971a533478f544e09ca39ca6) and 53df0f3e5eb3f80d3f826ce9323b18d2f68463dc (finite-partition audit 0967fe109f19d38f504036eaa57b021bc1a1cdd4). PWC29 v1 16daa42d0eba5c66e24f2b37adebf9a5def796b4 provides the separate all-cylinder local reference result.
