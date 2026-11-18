# Hausdorff dimension, thin kinetic tubes, and densities at almost every forecast horizon

**KHD29 v1, 18 November 2026.** Use the true scalar free-phase occupation \(\mu=\bar\Gamma\) and the structural signed-power exponent \(\beta>(\sigma-1)_+\) from [RIC29](root_rotating_kinetic_incidence_and_ordinary_phase_dimension.md). All ordinary times are on a fixed buffered interval. Write
\[
 D=\max\!\left\{\beta,\frac{\sigma}{1+\sigma}
             \max\!\left(\frac12+\beta,\,2\beta\right)\right\}.
\]
Every deterministic Borel set with positive \(\mu\)-mass has **Hausdorff dimension at least \(D\)**. More precisely, for each \(0<d_0<D\) there are \(c>0,C<\infty\) with
\[
  \mu\{z:\mu(B(z,\delta))>\delta^{d_0}\}\le C\delta^c,\qquad 0<\delta\le1. \tag{1}
\]
Constants are uniform in all original predictable rows and initial laws at the fixed tuple and strip. In particular \(D>1\) whenever \(2\sigma\beta>1+\sigma\), and this holds at every contrast if \(\sigma\ge(3+\sqrt{17})/4\); equality is included because \(\beta>\sigma-1\). In that range the true ordinary-time forecast at Lebesgue-almost every *fixed horizon* has a density. The joint law including an independently sampled horizon satisfies a quantitative power bound against planar Lebesgue measure. The proof below retains the original paths and elementary planar geometry.

## A second one-scale bound from intersecting strips

Let \(0<\delta\ll1,\ r=\delta^{1/(1+\sigma)},\ a=\delta/r\). Let \(K\) be compact and \(N=N(K,\delta)\). Put \(m=\mu(K_\delta)>0\). We claim
\[
        m^{7+2/\sigma}\le C N a^{2\beta}\log(e/a).                   \tag{2}
\]
Use the partition into deterministic cells of length comparable to \(r^\sigma\) of RIC29. In a cell with start \(\tau\), keep only paths that satisfy BOTH
\[
 |e\cdot X_t-F_{\tau,t}|\le L\delta,\qquad
 |e\cdot V_t-e\cdot V_\tau|\le Lr ,
 \qquad L=C_0m^{-1/\sigma}.
\]
The two discarded probabilities cost \(\le m/4\) in total for \(C_0\) large, by the same conditional maximum bound. Use a maximal \(\delta\)-separated set of centers \(z_i\) in \(K\); it has at most \(C N\) members by Euclidean packing and covers \(K_\delta\) by balls of radius \(2\delta\). For each \(t\) and history at \(\tau\) let \(w_i\) be the conditional mass of assigned paths in the two gates. By RIC29 (2), \(\int\sum_i w_i^2\le C a^\beta\), using the genuine independently continued pair. On a set of base/time measure at least \(cm\), \(\sum_i w_i\ge m/2\) and \(\sum_i w_i^2\le C'a^\beta/m\). Thus on each of these base/times at least \(c m^3 a^{-\beta}\) separated centers have positive weight by Cauchy–Schwarz.

Put all centers in the common Euclidean coordinates \(y=z/r\), with no history-dependent translation. For every good base/time with physical \(t\), its positive centers lie in
\[
 |y_v-(e\cdot V_\tau)/r|\le C L,\qquad
 |y_a+t y_v-F_{\tau,t}/r|\le C L a .
\]
They therefore lie inside a rectangle of length \(C L\) and width \(C L a\) directed along \((-t,1)\), and the rectangle can be enlarged by fixed factors to include the radius-\(a/8\) disks at these centers. The directions vary with deterministic \(t\), with comparable Euclidean angles and time differences on the bounded strip. There is a set of times of Lebesgue measure \(\gtrsim m\) where at least one such rectangle exists: take the measurable set where the conditional fraction of good histories is positive. Select an \(a\)-separated ordered subset \(t_1<\dots<t_n\) with \(n\ge cm/a,\ n\le C/a\) and one eligible rectangle \(T_k\) per time. For this finite selection ordinary choice suffices.

Let \(F\) be the union of the disks of radius \(a/8\) at all rescaled centers. They are disjoint and \(|F|\le C N a^2\), and
\[
 \int_F \sum_{k=1}^n 1_{T_k}\ge c n m^3 a^{2-\beta}.
\]
The area of an intersection of two infinite strips of these widths is at most \(C L^2 a^2/|t_i-t_j|\), by changing coordinates to their two affine normals. A single rectangle has area at most \(C L^2 a\). Since \(|t_i-t_j|\ge|i-j|a\), summing yields
\[
      \int\left(\sum_{k=1}^n 1_{T_k}\right)^2
                    \le C n L^2 a\log(e/a).
\]
By Cauchy–Schwarz on \(F\), \(n^2m^6 a^{4-2\beta}\le C N a^2 n L^2 a\log(e/a)\). Insert \(n\ge c m/a\) and \(L=C_0m^{-1/\sigma}\) to obtain (2). No smoothness, spatial cell regularity, restriction on the locations of the rectangles, or matching of independent positions is used.

## One scale of arbitrary centers implies a Hausdorff bound

For the first candidate \(D=\beta\), the single scalar velocity potential directly bounds the mass of every planar ball of radius \(\delta\) by \(C\delta^\beta\). For either of the other candidates, [RIC29, (1)](root_rotating_kinetic_incidence_and_ordinary_phase_dimension.md) and (2) give this common conclusion: any union of at most \(C_0\delta^{-d_0}\) radius-\(C_1\delta\) balls has \(\mu\)-mass at most \(C\delta^c\) whenever \(d_0\) is strictly below the respective candidate. Apply those estimates with the finite set of centers, with the enlarged scale \(C_1\delta\). Their constants are independent of the diameter and number of disjoint clusters. The logarithm in (2) is absorbed by the strict power margin. This step also upgrades the first incidence theorem RIC29 from packing to Hausdorff dimension without using the new rectangle estimate.

Partition the plane into \(\delta\)-squares. If the ball about \(z\) has mass \(>\delta^{d_0}\), one of its finitely many neighboring squares has mass \(>c_1\delta^{d_0}\). There are at most \(C\delta^{-d_0}\) such squares; the points \(z\) in question are covered by corresponding fixed enlargements of radius \(C\delta\). The previous estimate proves (1). In the velocity-potential case (1) is trivial for sufficiently small radii. Applying (1) at dyadic scales \(2^{-j}\) shows that outside a \(\mu\)-set of mass \(C2^{-cJ}\) the estimate \(\mu(B(z,2^{-j}))\le2^{-jd_0}\) holds simultaneously for every \(j\ge J\). Call the resulting Borel good set \(G_J\); it is increasing in \(J\). Its restriction \(\mu_J=\mu|_{G_J}\) obeys \(\mu_J(B(x,b))\le C 2^{Jd_0} b^{d_0}\) for **all** centers and \(0<b\le1\). For centers off \(G_J\), use a point of \(G_J\) in the ball and double the radius. Hence every set of Hausdorff dimension \(<d_0\) is null for \(\mu_J\), then for \(\mu\) by \(J\to\infty\). Let \(d_0\uparrow D\).

## The scalar forecast for an independent external horizon

Assume \(D>1\). Take \(1<d_0<D\) above, a bounded nontrivial interval \(I\) of external horizons, and \(P_H(a,v)=a+Hv\), so \(P_H Z_t=e\cdot(X_t+(H-t)V_t)\). The one-energy of \(\mu_J\) is bounded by \(C 2^{Jd_0}\) by radial integration of its ball bound. For distinct \(z,z'\) and \(b>0\),
\[
 |\{H\in I: |P_H(z-z')|\le b\}|\le C_I\min(1,b/|z-z'|).
\]
If \(b\) is a small multiple of \(|z-z'|\) and this set is nonempty then \(|v-v'|\gtrsim_I |z-z'|\); otherwise the bound is trivial. Apply this estimate to a nonnegative compact smooth one-dimensional mass-one convolution at scale \(b\) on the projected variable. Its squared-density integral over \(H,y\) is at most \(C_I I_1(\mu_J)\), since the two-kernel convolution has height \(C/b\) and radius \(C b\). Weak \(L^2\) compactness as \(b\downarrow0\) gives the measure \(dH\,(P_H)_\#\mu_J(dy)\) an \(L^2(I\times\mathbb R)\) density of norm \(\le C 2^{Jd_0/2}\).

Consequently for Borel \(E\subset I\times\mathbb R\),
\[
   \int_I (P_H)_\#\mu(E_H)\,dH
         \le C\left(2^{-cJ}+2^{Jd_0/2}|E|^{1/2}\right)
         \le C'\min(1,|E|^{c/(2c+d_0)})
\]
after optimizing \(J\) for small positive \(|E|\) and using the total mass otherwise. For a null \(E\) take \(J\to\infty\). Disintegration yields an ordinary density for \((P_H)_\#\mu\) at Lebesgue-almost every \(H\). The original random physical time has been integrated out of \(\mu\). The physical diagonal \(H=t\) and the simultaneous overlap of two opposite-color populations are separate remaining obligations in the exact PDE problem.
