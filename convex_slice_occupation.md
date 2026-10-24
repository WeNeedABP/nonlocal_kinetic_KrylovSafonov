# Full-kernel projected occupation for convex spatial slices

Version CSO1, 2026-10-24. **Complete self-checked corollary candidate; independent review pending.** This is a genuine projected occupation estimate for the entire increment-even stable kernel class, restricted only by the geometry of the receiving set. Each time slice may be a union of at most N convex spatial sets, varying arbitrarily in time. There is no closed-phase coefficient hypothesis.

Dependency: the complete terminal affine slab theorem TAB1–TAB6 in terminal_affine_barrier.md, frozen 6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9, separately reviewed with NO_GAP_FOUND. The only additional geometric ingredient is proved directly below; no ellipsoid theorem is invoked.

## CSO1 — Statement

Let the actual full-kernel kinetic process and its permitted killed version be as in TAB1, from an arbitrary deterministic initial phase point at time s. All constants are independent of its microscopic constant-small-jump cutoff. There are structural exponents
\[
 \beta>0,\qquad \gamma>0,\qquad \beta+\gamma<1,
\]
depending only on d,sigma,lambda,Lambda, such that the following holds.

Let A be a Borel subset of [s,s+T] times R^d, with bounded spatial slices. Suppose every spatial slice A_t is a union of at most N convex Borel sets. Then
\[
 \boxed{\quad
 E\int_s^{s+T}\mathbf1_A(t,X_t)dt
 \le\min\{T,\ C N |A|^\beta T^{1-\beta-\gamma}\},
 \qquad
 \beta=\sigma\alpha/d,\quad\gamma=(1+\sigma)\alpha,
 \quad}                                                   \tag{CSO1.1}
\]
where |A| is (d+1)-dimensional Lebesgue measure and alpha is a sufficiently small structural choice of the TAB exponent. No uniform spatial bound on A_t enters the constant, and no regularity of its time dependence is imposed. In particular for T<=1,
\[
 E\int_s^{s+T}\mathbf1_A(t,X_t)dt\le C N |A|^\beta.        \tag{CSO1.2}
\]
The same estimates hold for stopped occupation. They also hold from any initial probability law by mixture of the deterministic-start bounds. Replacing V by -V preserves the kernel class and gives the same conclusions for backward comparison transport dX=-Vdt.

The fixed finite number N is essential to the asserted conclusion. The target's arbitrary Borel receiving sets need not have such a bound.

## CSO2 — Every bounded convex body has a narrow slab

There is a constant C_d such that every bounded convex Borel set C of positive d-dimensional volume lies in an open slab of half-width at most C_d|C|^(1/d), with some unit normal and center depending on C. A bounded convex null set lies in an affine hyperplane.

Here is an elementary proof. For positive volume, closure(C) is a compact convex body with the same volume as C. To verify the volume equality without a boundary regularity assertion, choose an interior point z. Every contraction z+(1-epsilon)(closure(C)-z) lies in the interior of C. Hence
\[
 (1-\epsilon)^d|\overline C|\le|C|\le|\overline C|,
\]
and let epsilon decrease to zero.

Choose a maximum-volume inscribed simplex with vertices p_0,...,p_d in closure(C); compactness gives existence, and its determinant is nonzero. Put M=[p_1-p_0,...,p_d-p_0]. For any x in closure(C), all its barycentric coordinates relative to this simplex have absolute value at most one. Indeed replacing vertex i by x changes the simplex volume by the absolute value of the i-th barycentric coordinate; maximality bounds that factor by one. In particular
\[
 C\subset p_0+M[-1,1]^d,
 \qquad |\det M|=d!|\mathrm{simplex}|\le d!|C|.
\]
Let e be a unit left singular vector for the smallest singular value s_min of M. For u in [-1,1]^d,
\[
 |e\cdot Mu|\le\sqrt d\,s_{\min}
 \le\sqrt d\,|\det M|^{1/d}
 \le\sqrt d(d!)^{1/d}|C|^{1/d}.
\]
Taking twice this half-width gives an open slab containing C. This proves the claim with C_d=2 sqrt(d)(d!)^(1/d).

If C has zero volume, its affine hull has dimension less than d: otherwise it contains a nondegenerate simplex and has positive volume. Thus it is contained in an affine hyperplane. This treats arbitrary lower-dimensional convex pieces as well.

## CSO3 — Terminal slice bound and time integration

For a fixed elapsed time t>0, apply the spatial terminal slab bound TAB5.2 to the containing slab of a convex piece C. Its direction and center are deterministic choices made for this one fixed set and time. The result is
\[
 P(X_{s+t}\in C)
 \le C|C|^{\sigma\alpha/d}\,t^{-(1+\sigma)\alpha}.        \tag{CSO3.1}
\]
For a null convex piece, use its containing hyperplane and let the slab width tend to zero in TAB5.2; the probability is zero. No receiving density is assumed.

If A_(s+t) is the union of at most N convex pieces C_j, each piece is contained in A_(s+t), so |C_j|<=|A_(s+t)|. The union bound therefore gives
\[
 P(X_{s+t}\in A_{s+t})
 \le C N |A_{s+t}|^\beta t^{-\gamma}.                    \tag{CSO3.2}
\]
The directions and centers need not be selected measurably as functions of time: (CSO3.2) is a pointwise inequality for every deterministic slice, whose right side no longer contains those selections. The left side and the volume function are measurable by the Borel assumption and Tonelli's theorem.

Choose the TAB exponent alpha smaller, if necessary, so that
\[
 \alpha\bigl(1+\sigma+\sigma/d\bigr)<1.
\]
This ensures beta+gamma<1 and beta<1. Holder's inequality in elapsed time gives
\[
 \begin{aligned}
 \int_0^T |A_{s+t}|^\beta t^{-\gamma}dt
 &\le \left(\int_0^T|A_{s+t}|dt\right)^\beta
       \left(\int_0^T t^{-\gamma/(1-\beta)}dt\right)^{1-\beta}\\
 &\le C |A|^\beta T^{1-\beta-\gamma}.
 \end{aligned}
\]
Integrating (CSO3.2), and combining with the trivial bound T, proves (CSO1.1). Survival-restricted terminal estimates in TAB give the same argument for killed occupation. Mixture proves the arbitrary initial-law statement.

For pairwise Lebesgue-disjoint convex pieces, one could improve the factor N by summing their individual volumes before Holder's inequality. The simple factor N above needs no disjointness or overlap regularity.

## Exact scope

The result covers arbitrary deterministic time-dependent convex spatial tubes, and a fixed finite union of such slices, in all dimensions. Their aspect ratios, orientations, locations, and time oscillations are unrestricted. It strengthens a single moving-ball or moving-slab bound into an area/volume estimate on this receiving-set class.

A decomposition into arbitrarily many tiny convex pieces does not yield the unrestricted projected occupation theorem: its factor N can diverge, and summing concave volume powers cannot be replaced by the power of the total volume without an additional argument. No such passage is made here, and the original Holder target remains open.
