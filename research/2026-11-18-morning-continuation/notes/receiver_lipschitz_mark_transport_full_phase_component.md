# A genuine full-phase landing density from a small-mark transport map

**LTM29 v1, 18 November 2026.** In every dimension and at every \(0<\sigma=2s<2\), the classical estimate holds for the proper class described below. The condition concerns the changes of *mark displacements* as the sending phase varies. The raw jump density can oscillate by a fixed amount on arbitrarily fine kinetic boxes and throughout a fixed fraction of every small mark shell. The proof gives a positive component of the actual stopped receiving law in all spacetime/phase coordinates.

## 1. Additional hypothesis on the original multiplier

In every sufficiently small admissible interior unit chart of SPR29, write \(z=(y,v)\), with the usual kinetic scales \(r^{1+\sigma},r\) and time \(r^\sigma\). Assume the original mark measure on the sending region \(B_{7/8}\times B_{7/8}\), for the unit time strip, is the pushforward of \(\nu(d\xi)=|\xi|^{-d-\sigma}d\xi\) by a jointly measurable map \(J(a,z,\xi)\). The time coordinate \(a\) is backward age. Require \(J(a,z,-\xi)=-J(a,z,\xi)\) and
\[
                c_0|\xi|\le |J(a,z,\xi)|\le C_0|\xi|.                \tag{1}
\]
Maps may depend on the chart. There is a measurable spatial/velocity Lipschitz bound \(L(a,\xi)\) on \(J(a,\cdot,\xi)\) for the inner marks, uniform within that sending region. Assume
\[
 \sup_{\mathrm{charts}}\int_0^1\int_{|\xi|\le e}
             L(a,\xi)\,\nu(d\xi)\,da \le \omega(e)\longrightarrow0
                         \quad(e\downarrow0).                        \tag{2}
\]
Only sufficiently small \(e\) are needed. The original increment-evenness and ellipticity bounds remain in force. The constants in the result may additionally depend on \(c_0,C_0,\omega\) and the fixed interior chart margin. Neither a pointwise sender modulus of the original density nor time continuity of the map is required. For a fixed chart all estimates below use that chart's map and its actual original row.

## 2. Conditional geometry of the inner bank

Fix a small constant \(e>0\) below the later fixed steering increments divided by \(C_0\). Assign one Poisson bank with intensity \(da\,1_{|\xi|\le e}\nu(d\xi)\) to its true inner displacements \(J(a,z,\xi)\). Put
\[
       S=\sum L(a,\xi),\qquad
       M_u=\int_0^u\int_{|\xi|\le e}J(a,0,\xi)\,\widetilde N(da,d\xi).
\]
The sum is over the bank on the whole unit time strip (using an even envelope if necessary). It is almost surely finite and has expectation at most \(\omega(e)\). The additive process has
\(\mathbb E\sup|M_u|^2\le C C_0^2 e^{2-\sigma}\) by the quadratic maximal inequality. For any prescribed small \(\epsilon>0\), choose \(e\) so that the event
\[
                {\cal A}=\{S\le\epsilon,\ \sup|M|\le\epsilon\}       \tag{3}
\]
has probability at least \(1/2\), uniformly in the chart. The two quantities need not be independent. The bank is independent of the exterior *proposal* drivers below.

On a convex sending box, project to its closure if a global extension is needed for construction; this preserves the Lipschitz constant and odd symmetry. The part \(J(a,z,\xi)-J(a,0,\xi)\) is absolutely summable at bounded phase by the bank sum of \(L\), and its annular compensator is zero by oddness. Thus the actual small-bank dynamics equal the additive \(M\) plus the ordinary pathwise sum of these differences, with the physical streaming \(dy/da=-v\). They exist uniquely on each interval between prescribed exterior marks. For example truncate the bank away from zero in this absolutely summable difference while retaining \(M\); pathwise Gronwall with \(\sum L<\infty\) proves uniform convergence and uniqueness after localization. This construction permits \(\sigma\ge1\); it is only the difference from the additive bank that is summed absolutely. In the full symmetrically truncated martingale problem oddness removes the annular drift when physical jump truncation and reference-mark truncation differ.

The complementary true kernel is finite, supported on \(|w|\ge c_0 e\), bounded above by \(1_{|w|\ge c_0 e}\Lambda\nu(dw)\), and equals the full original kernel when \(|w|>C_0 e\). This follows directly by taking the pushforward of \(|\xi|>e\). These conclusions use (1) for all reference marks and also hold for a mixture of such reference banks.

## 3. Two genuine exterior marks and a common receiving region

Take a fixed unit vector \(e_1\). Use two small disjoint age windows centered at \(1/5,3/5\). The two intended *postvelocities* range in balls \(B_\eta(-e_1/5)\) and \(B_\eta(0)\), respectively, for fixed small \(\eta>0\) (for example \(\eta<1/100\)). Starts are in \(C_\rho\) at the top, with \(\rho^\sigma\) below the first window. The backward flight has nominal final position \(y_\circ=(2/25)e_1\). Narrow the time windows so all their lengths and their deviations from these chosen times are small compared with \(\eta\).

During each appropriate window and while the sending velocity is in a fixed small neighborhood of the preceding intended velocity, split a constant positive density \(j\,du\) in the corresponding *postvelocity* ball from the true exterior row. This is possible since the actual steering increments then stay bounded above and away from both zero and \(C_0 e\). Drive each split by an independent finite Poisson proposal with its postvelocity uniform in the ball; ignore that proposal outside its sending gate. The remaining exterior kernel is nonnegative and can be generated by thinning a separate independent dominating measure \(1_{|w|\ge c_0e}\Lambda\nu(dw)\). The sum exactly equals the true exterior kernel at each state. The partial postvelocity channel need not be symmetric separately; all exterior channels are used as uncompensated finite jumps and their full row is still even.

Prescribe exactly one proposal in each chosen window, no other proposals from these two clocks, and no dominating remaining exterior proposal up to their common fixed window end. This event has a fixed positive probability and leaves the inner bank unchanged. The joint subdensity of the two times \(s_1,s_2\) and the two postvelocities \(u_1,u_2\) is a constant lower multiple of \(ds_1\,ds_2\,du_1\,du_2\). On (3), take \(\rho,\epsilon\) small compared to \(\eta\). The preflight displacement and velocity before the first mark are then small. Between the two marks the velocity is within \(C\epsilon\) of \(u_1\), uniformly in \(u_1\). Indeed on bounded phases the absolute inner difference sum is bounded by \(CS\), and the additive oscillation by \(2\sup|M|\); continuation until exit from a fixed inner compact proves the bound there and precludes that exit. The prescribed physical states stay strictly inside the half position/velocity balls. Therefore both proposals are actual jumps on the event.

For fixed good bank, start, times and common pre-first-mark state, the true position just before \(s_2\) is
\[
      F(u_1)=y_{s_1}-(s_2-s_1)u_1+E(u_1),\quad
      |E|\le C(s_2-s_1)\epsilon,\quad
      \operatorname{Lip}(E)\le C(s_2-s_1)S e^{CS}.                 \tag{4}
\]
For the last assertion couple the two choices of \(u_1\) by the very same bank. Their phase difference has supremum at most \(C e^{CS}|u_1-u_1'|\) by the streaming identity and the sum of \(L\) over the retained jumps. Subtracting their initial velocity difference leaves velocity error at most \(CS e^{CS}|u_1-u'_1|\). Integrating this error to \(s_2\) gives (4). This is a simultaneous pathwise bound on the entire initial postvelocity ball; it does not differentiate an arbitrary realized residual law.

Choose \(\epsilon\) so \(\operatorname{Lip}(E)<(s_2-s_1)/4\), and the earlier margins so the center displacement is below a fixed small fraction of \((s_2-s_1)\eta\). Then the image of the first ball contains a fixed positive-radius ball \(Y\) about \(y_\circ\) for every such realization. For each desired target, the inverse affine-map fixed-point equation with the error (4) is a contraction of the closed first ball into itself. Moreover \(\operatorname{Lip}(F)\le5(s_2-s_1)/4\); the Lipschitz volume inequality gives \(\operatorname{Leb}(F^{-1}A)\ge C|A|\) for \(A\subset Y\). This last inequality is the quantitative step that a bare topological coverage or small absolute residual alone would not supply.

Stop at the first realized prescribed second channel within its window, also stopping at genuine half-box exit or the fixed window end. The physical age, position and velocity at that mark are \(s_2,F(u_1),u_2\). Integrating the preceding good-event subdensity, including \(s_1\) on a fixed time window, gives
\[
 \operatorname{Law}(\tau,X_\tau,V_\tau)
       \ \ge\ c\,1_{I_2\times Y\times B_\eta(0)}\,da\,dy\,dv         \tag{5}
\]
from every permitted top start. The age interval \(I_2\) is the same absolute chart interval for all those starts. Nothing after this actual receiver is needed.

## 4. Classical use, including essential-source exceptional bases

In a normalized unit comparison box with normalized full receiving strip bounded by one, use the compact velocity tests \(G_\pm=\chi_0(1\pm U)\) from SPR29, with \(\chi_0=1\) on the half velocity ball. Their backward drift under the *given* row is at most the source tolerance at a.e. interior bases; the exterior cutoff is favorable since \(1\pm U\ge0\). The support and a harmless spatial cutoff can be placed strictly inside the larger testing box. For avoidance of source exceptional sets, spatially and velocitally mollify the original row at each fixed time on that larger region. The compact tests have bounded continuous paired second differences there with the integrable \(1\wedge|w|^2\) majorant. Comparing the inequality for a translated test to its average and taking a spatial mollifier radius to zero shows that the **same** two compact tests have backward drift at most the source tolerance plus \(o(1)\), at every half-box phase for a.e. time. The transport commutator is \(o(1)\) by continuity of the classical derivatives on the compact region. The spatial cutoff has no contribution to velocity jumps at the sending bases where it is one.

The mollified true row still has (1)–(2) with the same envelopes: augment each reference mark by an independent spatial jitter with the mollifier distribution and use \(J(a,z-\zeta,\xi)\). The original definition on the slightly larger \(7/8\) region supplies a uniform margin. In (3) its additive bank is \(\int J(a,-\zeta,\xi)\,\widetilde N\), with the identical quadratic bound; summing \(L(a,\xi)\) against the additional probability mark does not change (2). This validates (5) uniformly for the approximating actual laws used in the fixed classical test. No variable row is selected from an unverified phase-regularity class.

Dynkin up to the stated stops for high and low starts now yields a one-step oscillation decrease: the two nonnegative terminal tests sum to two on the shared submeasure in (5). Thus in \(C_\rho\) the oscillation is at most \(2-2m_*+2\varepsilon\), with \(m_*>0\) the mass of that component, after removing the classical test mollification error. Near-extreme starts can be used if the extrema are not attained. The usual nested amplitude interval proof of SPR29 §3 applies with the very same row; clipping exterior receiving velocities at a later step changes its source by at most \(C\Lambda[\eta_0^{-b}/(\sigma-b)-1/\sigma]\) for shrinkage \(\eta_0\le\rho\). Take \(0<b<\min(1,\sigma)\) small against \(m_*\), with \(2\eta_0^b\ge2-m_*\), and initially absorb the physical bounded source. This gives the target kinetic oscillation bound and the Euclidean exponent \(b/(1+\sigma)\) on the specified interior. The added dependencies are exactly those in §1.

## 5. An oscillatory mark density

Here is a radial model in all physical dimensions. On each small dyadic radius shell of size \(r_n=2^{-n}\), split the shell into equally sized radial cells of length \(\delta_n\asymp r_n^{1+\gamma+L_0}\), taking an integer number of cells and fixing \(\gamma>\max(0,\sigma-1)\), an integer \(L_0>1+\sigma\). For a base \(z=(x,v)\) and left cell endpoint \(r_*\) let
\[
 s_z(r)=r+\epsilon_1\delta_n b_n(t,x,v)
                         \sin(2\pi(r-r_*)/\delta_n),\qquad
 J(t,z,\xi)=s_z(|\xi|)\xi/|\xi|.                                  \tag{6}
\]
At larger radii use identity. Take \(b_n=\sin(2\pi 2^{nL_0}x_1)\sin(2\pi 2^{nL_0}v_1)\), optionally multiplied by any deterministic measurable \(\pm1\)-valued time function. At endpoints the radius agrees with the identity. For fixed small \(\epsilon_1>0\) its radial derivative lies in \([1-2\pi\epsilon_1,1+2\pi\epsilon_1]\) almost everywhere. Thus it transports \(\nu\) to an even comparable row; the multiplier at \(s=s_z(r)\) is \((s/r)^{1+\sigma}/s_z'(r)\). Define values at the countably many boundary radii by any admissible convention.

On each shell \(\operatorname{Lip}_{x,v}J\le C\delta_n 2^{nL_0}\le C|\xi|^{1+\gamma}\). In a kinetic chart of radius \(R\le1\), \(J_R=R^{-1}J(t,z_{\rm ph},R\xi)\); the map to physical sending phase at fixed time has Lipschitz constant at most \(C R\). Therefore the normalized integrand is at most \(C R^{1+\gamma}|\xi|^{1+\gamma}\), and (2) holds with \(\omega(e)\le C e^{1+\gamma-\sigma}\). The smoothness of the radial derivative in the sending phase is not used.

At the compact bases \(x_1=v_1=0\) and \(x_1=v_1=1/3\), the two \(b_n\)'s are respectively zero and \(3/4\) (up to the common optional time sign). On a fixed positive fraction of every small shell the true multiplier differs between those bases by at least \(c\epsilon_1\): take the mark images of subcell portions on which the cosine stays above a fixed positive number; \(s/r\to1\) uniformly. Hence their raw squared relative contrast is not integrable against the full stable small-mark measure. On each matched kinetic radius shell about the origin one can also choose phase points in its shrinking physical box with both sines equal to one, since \(L_0>1+\sigma\). This exhibits persistent within-box rough-row contrast even though (2) is small. It makes no assertion that all older sufficient criteria fail on this example.

Inputs: Exact classical target in launch_message.txt. SPR29 d3ef98d97765cac48e427a99d92536b113805b64, especially its backward chart, cutoff signs and full-tail iteration. SAC, research/2026-11-02-window/direct_scalar_amplitude_stopped_component.md, previously uses stopping at a macromark for autonomous velocity amplitudes. Here the original small-bank map in (4) is controlled pathwise over an entire continuum of preceding physical postvelocities. Arbitrary measurable elliptic rows have radial quantile representations along rays when suitably chosen, but the integrable phase sensitivity (2) is an additional hypothesis and is not obtained from ellipticity.
