# Interior Hölder regularity from one coefficient patch per kinetic cylinder

**PWC29 v1, 18 November 2026.** A quantitative coefficient condition is needed only in one smaller phase-time region of each comparison cylinder. Its location can vary with the cylinder. Outside that region the original path used for comparison may have the entire admissible phase and mark dependence. In particular, the restricted classical estimate below is uniform over arbitrarily many velocity intervals with unrelated local increment partitions, separated by a uniformly porous closed velocity set.

## Coefficient hypothesis in physical kinetic rescalings

Use the target's \(\sigma=2s\), \(d\nu(w)=|w|^{-d-\sigma}dw\), stable bounds, domain and CB7b classical convention. Write \(Q_r(t_0,x_0,v_0)\) for the backward kinetic cylinder with time length \(r^\sigma\), velocity radius \(r\), and spatial radius \(r^{1+\sigma}\) about the kinetic characteristic. Normalize any such interior comparison cylinder to \(Q_1\) by its usual Galilean map. The row is correspondingly transformed in both its phase and its mark variable.

Fix \(0<a\le1/8\). Let \(\theta>0\) be small enough that PH2 bounds by \(1/4\) the exit probability from \(B_1^x\times B_1^v\) up to time \(\theta\) for a central-half initial phase under any admissible reflected kinetic row. In the normalized parent suppose there is an entrance \((t_P,x_P,v_P)\), \(t_P\in[-3/4,-1/4]\), \(|x_P|,|v_P|\le1/2\), and \(a\le r_P\le1/8\), such that the following closed padded patch lies in the parent:
\[
 \begin{split}
 t&=t_P-r_P^\sigma s,\qquad
 x=x_P-r_P^\sigma s\,v_P+r_P^{1+\sigma}y,\qquad
 v=v_P+r_P u,\\
 &0\le s\le\theta,\qquad |y|,|u|\le2 .
 \end{split}                                                        \tag{1}
\]
All conditions below use these second, patch-normalized coordinates, including the physical velocity increment \(r_P w\) in the parent. Thus the patch process has spatial drift \(-u\). A fixed dilation of the padded patch or smaller structural choice of \(a,\theta\) only changes the constants.

Assume the scaled original row \(q(s,y,u,w)\) on (1) has a comparison \(m(s,y,u,w)\in[\lambda,\Lambda]\) of either form
\[
 m=A(s,y,u,w/|w|),\qquad\text{or}\qquad
 m=\sum_{n=1}^{N}A_n(s,y,u){\bf1}_{E_n}(w),\quad N\le N_0.
\]
All these fields are Borel and increment-even; in the second case the \(E_n\) are one fixed symmetric measurable partition for this particular patch. The references and partitions may be chosen independently on all requested cylinders. With
\[
 F(s,y,u)=\int|q(s,y,u,w)-m(s,y,u,w)|^2d\nu(w)
\]
suppose there are structural constants \(A_0<\infty,\ c>0\), and a nonnegative time function \(f\) which may vary by patch, such that
\[
 \int_0^\theta f(s)\,ds\le A_0,\qquad
 \int_0^\theta\!\int_{B_2\times B_2}
       [\,e^{\,c(F(s,y,u)-f(s))_+}-1\,]\,dy\,du\,ds\le A_0.         \tag{2}
\]
Uniform integrability of the positive exponential is imposed only in the displayed kinetic patch units. This includes zero discrepancy, any uniformly time-integrable phasewise discrepancy, and unbounded phase-dependent discrepancy with the displayed exponential integral. On the physical scale of a patch with velocity radius \(\rho\), its scaled \(F\) equals \(\rho^\sigma\) times the physical squared discrepancy; the volume Jacobian from the scaled patch to physical spacetime is \(\rho^{\sigma+d(2+\sigma)}\).

If every compactly interior comparison cylinder has such a patch, the exact target's Euclidean interior Hölder bound holds with exponent and constant depending only on \(d,\sigma,\lambda,\Lambda,a,c,A_0,N_0\) (the finite-cell count is needed only when that alternative is used). It suffices to require the premise on the cylinders of the local oscillation iteration and their standard normalized subcylinders. No uniform placement or common global mark pattern is necessary.

## Why the local reference can be used

For this single patch, extend both rows from the padded balls by the same constant \(\lambda\). The angular or finite-cell representation of the reference is preserved even at that extension, and the discrepancy is zero outside. Mollify both base variables at fixed time by the same nonnegative compactly supported phase kernel, with radius below the margin between the core balls \(B_1\) and the padding. If \(F_\epsilon=\int|q_\epsilon-m_\epsilon|^2d\nu\), Jensen gives \(F_\epsilon\le \rho_\epsilon*F\). The convex increasing function \(b\mapsto e^{c(b-f(s))_+}-1\) shows that its integral over the whole phase is at most the second budget in (2). Replacing the actual inner row on \(|w|<\delta\) by \(m_\epsilon\) decreases this budget as well.

From a central-half phase at the entrance the smooth reference law is constructed by AH3 in the angular case or the radial-tail transport FP2 in the finite-cell case. Its normalized joint spacetime density \(p\) satisfies \(\int_0^\theta\int (1+p)\log(1+p)\le C\) for arbitrary initial probability, by AE5 or AE1 respectively. The reflected spatial coordinate is harmless. Young's inequality in the form
\[
 p b\le(1+p)\log(1+p)-p+e^b-1,\qquad p,b\ge0
\]
and the fact that the reference has mass one at every time give
\[
 E_m\int_0^\theta F_\epsilon(s,Z_s)\,ds
              \le A_0+(C+A_0)/c .                                   \tag{3}
\]
The same bound holds for the inner-replaced row. All estimates are in patch units and are independent of the mollifier and of the actual particular entrance.

Define the actual patch comparison as the finite large-mark likelihood tilt of the full reference on \(|w|\ge\delta\) with multiplier \(\tilde q/m_\epsilon\). It has the physical even row \(\tilde q\), genuine transport and strong restart by factorization of the finite likelihood at stopping times, as in ARE29 v2. The directed entropy of the reference law relative to this constructed actual law is bounded by \(M'=C_{\lambda,\Lambda}[A_0+(C+A_0)/c]\), using (3) on its real pre-jump states. The tilted test evaluates every velocity exit at the actual receiving point.

A Borel row was given even for the uncontrolled part of the path before the patch. Use the ordinary supplied-coefficient phase mollification and a constant inner cutoff there to produce a separate admissible actual prefix, valid in the enlarged CB2 comparison region. On the patch use the local extended rows above. At all pre-exit core bases the local phase averages use only supplied original data in the padded patch. For the fixed CB7b test \(G\), the classical inequality with essentially bounded source survives either average outside one deterministic time-null set, with error \(o_\epsilon(1)+o_\delta(1)\) from the modulus of \(TG\), the weighted \(L^1(d\nu)\) second differences, and the inner mark truncation. The bounds are uniform in the row choice for fixed \(G\), as in ARE29 and RMO29. On the parent comparison scale the compact-time corrections can be chosen common over patch centers and \(r_P\in[a,1/8]\): physical base shifts tend uniformly to zero and the structural rescaling constants are bounded in this interval. Concatenate the prefix and the patch law at the deterministic entrance time, letting the new law start at the actual entrance state. The stopped comparison is used on the prefix up to its true enlarged-box exit, and on the patch only up to its own actual core exit. It needs no equation for the artificially extended patch row after this exit.

## Modified nearly-full-cylinder step

Normalize the parent as in CB3. If its high set misses at most \(\mu|Q_1|\), the missing spacetime-phase volume in the patch core measured in patch units is at most \(C\mu a^{-[\sigma+d(2+\sigma)]}\). Set \(D=[\theta/2,\theta]\) and \(L=\theta/2\). On \(D\times B_1^y\), let \(A\) be the fibers where fewer than half of \(B_1^u\) lie in the high set. Fubini gives \(|A|\le C\mu a^{-[\sigma+d(2+\sigma)]}\). The reference's expected bad duration before the true core exit is at most
\[
 K |A|\,|B_1^u|+C/\log K,\qquad K>1,
\]
by splitting its joint spacetime density \(p\) at level \(K\). Choose \(K\) first and then \(\mu\) to make this at most \(L/4\), independent of stack height. PH2 bounds the reference exit probability by \(1/4\) for the whole patch from every central-half starting phase.

At an independent uniform \(S\) in \(D\), the event of still being before exit and on a good fiber has reference probability at least \(1/2\). Relative entropy and grouping this event versus its complement give actual probability at least \(c_E=\exp[-2(M'+\log2)]\). Before the first genuine hit and core exit, an actual good fiber has jump intensity at least \(c_0=\lambda 2^{-d-\sigma}|B_1|/2\) for landing in the high set. Subtracting the times after any earlier hit, PH1 yields the conditional patch hitting probability at least \(c_0L c_E/(1+c_0L)>0\).

From any point in the normalized height-\(m\) parent stack, there is between \(1/4\) and \(m+3/4\) elapsed backward time to the selected entrance. The targets \(B_{r_P^{1+\sigma}/2}(x_P)\times B_{r_P/2}(v_P)\) all contain open boxes of fixed sizes bounded below in terms of \(a\). Their centers, starting velocities and positions form a compact family at fixed \(m\). CB2's two-cruise construction connects each to its target while staying in an enlarged ambient box, with uniform positive support probability depending on \(m,a\). The actual prefix reaches the central-half entrance before its exit with that probability. The deterministic entrance restart and the conditional patch bound now prove the full CB3 stack implication with \(\mu\) independent of \(m\). Paths outside the successful events retain their actual nonnegative stopped values. At a debut use the CB3 interior-continuity convention.

CB4 uses this hitting only for the nearly-full cylinder; its later expanding-box and final connections are ordinary CB2 support under unrestricted approximations of the true supplied row. CB5's geometric recurrence, CB6–CB7b's essential-source oscillation reduction, and NB2's full-tail iteration consequently give the stated classical estimate. The placement hypothesis was given after arbitrary kinetic normalizations, exactly the ones required by these steps. Approximation errors vanish within each fixed comparison rather than accumulating across the iteration.

## An infinite collection of unrelated radial selectors

Let \(F_0\subset\mathbb R\) be closed, and suppose every interval of length \(r\) contains a subinterval of length at least \(\eta_0 r\) in \(\mathbb R\setminus F_0\). The middle-thirds Cantor set is one example. Denote the open complementary intervals by \(I_n\). Whenever \(v_1\in I_n\), allow
\[
 q(t,x,v,w)=\lambda+(\Lambda-\lambda)b_n(t,x,v){\bf1}_{E_n}(w),
 \qquad 0\le b_n\le1,
\]
where \(E_n\) can be any symmetric measurable mark set varying freely with the component. Values on \(F_0\) satisfy the original bounds and evenness. The same statement allows any local finite-cell row with at most \(N_0\) cells per component.

In any normalized parent apply the interval-hole hypothesis to a central slice of its first velocity coordinate. A ball with first coordinate in that hole and the other coordinates at the parent center has a fixed relative radius with twice that radius still in the same gap. Choose a smaller \(a>0\) in terms of \(\eta_0,d,\sigma\), entrance time \(-1/2\) and entrance at the parent spatial characteristic. Since the normalized entrance velocity stays central, reducing the structural \(a\) also keeps the entire padded moving spatial patch in \(Q_1\). On that connected patch choose the component's two cells and its actual row, so \(F=0\) in (2). The Hölder constants are uniform in all \(E_n,b_n\) and the number of intervals.

A common bounded Hilbert factorization or common finite partition cannot be inferred from this example. For instance take radial \(E_n\) from the \(n\)-th binary digit of the fractional part of \(-\log|w|\) (dyadic boundaries can be chosen arbitrarily) and take \(b_n=1\) on the tested phase regions. At one time, selecting \(N=2^k\) gap labels and \(N\) positive-measure radial cells can realize an \(N\times N\) Hadamard sign matrix after subtracting the midpoint and normalizing the contrast. Each prescribed finite binary word occurs on a positive radial interval. If such a matrix had a Hilbert factorization with row-vector and column-vector norms bounded by \(B,C\), its nuclear norm would be at most \(NBC\) by the Hilbert–Schmidt product bound. Its \(N\) singular values are \(\sqrt N\), forcing \(BC\ge\sqrt N\). The subtracted constant only changes a factor bound by a fixed finite amount. The example already permits arbitrary additional phase/time variations in the \(b_n\) away from the tested phases. The sufficient patch hypothesis is an additional coefficient property and is not part of the general target.

Inputs: ARE29 v2 3396de6ad44af185cc0b2ff4a735fe5ca7786b15, independent audit e2e3564ed4da0ceefea2c3344e2b0256e9ec221b; TEP29 e5f5811c9007dcf64df9c9b8c2f6d8361ccb2077. CB7b 2cd23572809bca17986841017590f6810fba2d10 and audit 459c2645d03de762cdd828034494921b31aad6ec; PH1–PH2 74d190becf40462d9a469b9a74a21972569cb871; NB2 98b0ccf67dd52113fa215e4a5e93707b4d44edf3. AE1/AE5 afbb41377b07fb255b50a9f6ea2f25b41e82cfcc, angular closure review 970d13f7606982d9971a533478f544e09ca39ca6, and finite-cell realization 53df0f3e5eb3f80d3f826ce9323b18d2f68463dc provide the reference inputs.
