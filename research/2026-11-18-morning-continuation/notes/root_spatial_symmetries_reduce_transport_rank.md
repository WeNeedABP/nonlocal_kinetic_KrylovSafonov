# Spatial symmetry removes transport directions at all ellipticity contrasts

**SRA29 v1, 18 November 2026.** Let \(G\) be a compact subgroup of \(O(d)\) acting only on position, let \(E=\{x:Rx=x\ \forall R\in G\}\), and let \(a(t)\in E^\perp\) be \(C^1\) with \(\sup_t|a(t)|\le1/32\). Suppose the original classical solution satisfies
\[
 f(t,a(t)+R y,v)=f(t,a(t)+y,v)
\]
for \(R\in G,\ |y|<7/8,\ |v|<1\). The kernel may be any original measurable increment-even kernel. No norm of \(a'\), and no group-dependent constant, is needed.

1. If \(E=\{0\}\), the **full target estimate holds at every order and contrast** for this solution class, with structural constants. This includes spatial central inversion and spatial radial symmetry about a moving center, separately at every physical velocity. No velocity symmetry of the solution is assumed.
2. If \(\dim E=1\), the full target estimate holds for \(\sigma=2s\le c_d\lambda/\Lambda\), with the same small-order exponent up to a dimensional constant, and arbitrary dependence on the remaining spatial orbit parameters. Examples are single hyperplane-axis rotations or reflections whose common fixed space is a line. This case needs no prior Hölder bound in any transverse spatial direction.
3. More generally the proof identifies an equation with transport in \(\dim E\) spatial variables and diffusion in all \(d\) velocities, on every slice of the transverse variable. Any uniform velocity estimate on those actual reduced equations transfers to the original full target via the velocity-modulus interpolation lemma.

## Remove only a distant velocity tail and pass the essential source

Let \(M=\|f\|_{L^\infty(D)}, H=\|h\|_{L^\infty(Q)}\). Choose a smooth velocity cutoff \(\chi\) equal to one on \(B_{15/16}\) and supported in \(B_{31/32}\). Extend \(\hat f=\chi f\) by zero at other velocities. At \(|v|<7/8\), its paired true action differs from the original action by at most \(CM\), by the positive distance to the changed receiver region and the structural upper tail integral. Put \(H_*=H+CM\). There, almost everywhere and then everywhere,
\[
 \mathcal M^- \hat f-H_*\le (\partial_t+v\cdot\nabla_x)\hat f
                    \le\mathcal M^+\hat f+H_* .                       \tag{1}
\]
Here \(\mathcal M^\pm\) take the pointwise infimum/supremum over even multipliers in the original interval. The classical material derivative is continuous; the compactly supported auxiliary velocity field gives continuous paired extremals locally by the uniform local second-derivative bound and dominated convergence. Hence the almost-everywhere comparison extends to each interior source. The original velocity tail and essential source were paid prior to evaluating (1) on spatial orbits. One may always take top times by continuity.

Write \(F(t,y,v)=\hat f(t,a(t)+y,v)\), on \(|y|<7/8\). Its entire velocity fiber is \(G\)-invariant for each fixed \(t,y\), including all localized exterior values. In (1) the material derivative is \(F_t+(v-a'(t))\cdot\nabla_y F\). Apply (1) at the points \(Ry\). The velocity extremals are identical, and the spatial gradient at \(Ry\) is \(R\nabla_y F\) by the symmetry. With the normalized Haar probability on \(G\),
\[
       \int_G R^{-1}\,dR=P_E .
\]
Indeed the average is the identity on fixed vectors and, by invariance and orthogonality, is the orthogonal projection onto the fixed space. Since \(P_E a'=0\), averaging gives the single pair of inequalities
\[
  \mathcal M^- F-H_*\le F_t+(P_Ev)\cdot\nabla_y F
                       \le\mathcal M^+ F+H_* .                        \tag{2}
\]
In particular the fields at different points of one orbit have been compared with their complete velocity fibers. No invariance of the coefficient or source has entered the calculation.

## Realize the slice comparison and recover the original spatial variables

Fix any \(y_\perp\in E^\perp\) and treat \(G_0(t,z,v)=F(t,z+y_\perp,v)\) as a function on the slice \(z\in E\) with \(|z+y_\perp|<7/8\). Its transport in (2) is \(\partial_t+P_Ev\cdot\nabla_z\), and its full velocity dimension is \(d\). On buffered boxes (2) can be realized by a measurable even row and bounded source: truncate the value \(T_EG_0\) into \([\mathcal M^-G_0,\mathcal M^+G_0]\), pay the difference by a source of absolute value \(\le H_*\), and take the convex blend of the two pointwise minimizing and maximizing even multipliers that realizes the truncated scalar value. These extremizers select respectively \(\lambda,\Lambda\) by the sign of the paired second difference, in opposite orders. At a degenerate interval use either. The resulting row is measurable in all its arguments and obeys the full original stable bounds. This realization is on the slice; no restriction is asserted for the original row.

If \(E=\{0\}\), this is the usual \(d\)-dimensional nonlocal parabolic velocity equation at a fixed spatial parameter, giving a uniform interior velocity Hölder exponent. One may invoke the ordinary parabolic result in VRH, or regard the field and its selected row as independent of all spatial coordinates and apply the repository's full-order position-independent coefficient theorem. [Ordinary parabolic reconstruction](../../2026-11-03-evening/root_audit_reflection_and_velocity_interpolation.md) · [Position-independent coefficient theorem](../../legacy-root/notes/undated/spatially_homogeneous_holder.md)

If \(E\) is a line, lift the slice field to \(d\) spatial variables by making it independent of the coordinates perpendicular to \(E\). Its transport is then exactly \(T_E\) in (2). The lift and selected row satisfy the classical equation on each buffered cylinder, with the entire velocity exterior, and have zero transverse spatial seminorm. [RSO29](root_quantitative_low_order_and_partial_spatial_regularity.md) therefore gives a uniform *same-time velocity* bound of order \(a_0\) on inner subcylinders for \(\sigma\le c_d\lambda/\Lambda\), with \(a_0=c'_d(\lambda/\Lambda)\sigma\) by its fixed-exponent proof and [review](../audits/audit_entropy_quantitative_low_order_and_partial_spatial_regularity.md). The earlier, weaker \(a_0=\sigma^2/64\) also suffices. This uses the kinetic same-time strength in RSO29 before its Euclidean conversion.

For either case these local estimates apply at every original \(|x|,|v|\le3/4,\ 1/4\le t\le1\), with uniform margins. Indeed \(|x-a(t)|\le25/32\), separated from the radius \(7/8\), and the velocity source radius \(7/8\) is separated from \(3/4\). Holding \(y_\perp\) fixed leaves a uniformly buffered interval about the relevant \(z\); local Galilean cylinders and full velocity slices fit with one structural small radius. When \(E=\{0\}\) there is no slice-space boundary. In all cases the possible large motion of \(a(t)\) cancels in (2); the full \(y\)-ball is available over the whole time strip. Local estimates for nearby velocity pairs and boundedness for separated pairs give
\[
 |f(t,x,v)-f(t,x,v')|\le C(M+H)|v-v'|^\gamma
\]
on the buffered region, with \(\gamma>0\) structural, and \(\gamma=a_0\) after decreasing constants in the low-order case. This is a velocity estimate uniform also in the infinitely many orbit parameters. Apply the original kinetic interpolation VM25 at the original physical points, retaining the original material derivative, true tails and source: the resulting Euclidean exponent is \(\gamma/(1+\sigma)\). [Velocity-to-full implication](../../legacy-root/notes/2026-10-25/velocity_modulus_interpolation_20261025.md) · [Independent reconstruction](../../2026-11-03-evening/root_audit_reflection_and_velocity_interpolation.md)

This proof supplies the spatial radial conclusion even at the center of the symmetry, where a fixed tangent-plane approximation to a radial level set would have no uniform validity. A general original solution need not possess any spatial orbit invariance.
