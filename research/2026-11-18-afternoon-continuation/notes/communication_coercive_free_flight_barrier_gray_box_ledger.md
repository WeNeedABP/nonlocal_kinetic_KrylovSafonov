# BGS30 — A coercive free-flight barrier makes the genuine gray and box stopping ledger exact

**18 November 2026, version 2.** Proposed complete same-law source/receiver lemma; independent audit requested. This specializes TPG30/CRF30 to the actual CPB law. It removes ordinary source-gradient pricing and the separate true-box receiver debt for this loss. It does NOT yet transfer EXF's frozen Fisher lower bound to the changing native height.

Sources: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`; RHI28 `7b8cb6108da54d0dbe763823c233e2c02f381f58`; DFB28 `7597a8e7aba8a05a98f00ea3113374b22d27cd9e`; AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`; FOA30 v2 `2ff2424b48115c83ef0f917dedf5d7163c2fe6d8`; TPG30 v1 `8c71fd220d143c1c69d4d6821e0a279fa8c14284`; CRF30 `6155d58c3a40212084c9c2c6780911535a878a0e`; COV30 `38ceb7b2788b0348e88bba839ddf20e18cf11c2b`. CRF resolves TPG v1's low-order-component warning at the level of the whole loss.

## 1. Exact native input and one additional deterministic barrier

Fix alpha, a finite physical strip \([0,T_*]\), and then a classical CPB index \(j\). The immutable bit is \(I\), the same original folded row is \(q_j\), and
\[
 H_j=\min(W_j,1-W_j),\qquad
 dH_j=dM_j-dK_j+e_j(t)\,dt ,
 \tag{1}
\]
before the genuine box exit \(\tau_j\), with
\[
 e_j(t)=h_j+\eta_\alpha(t),\quad
 \int_0^{T_*}\eta_\alpha(t)\,dt\le C\alpha^2,
\]
\[
 dK_j\ge{\lambda\over4}
  \left(A_{W_j}+\int R_j(w)\nu(dw)\right)dt .
 \tag{2}
\]
Here \(h_j\to0\) at fixed alpha, \(R_j(w)\) is the paired ORIGINAL fold remainder, and all actual mark receivers are retained. The row is increment-even and bounded above by \(q_{\max}=\Lambda+\lambda/2\).

Choose
\[
 0<\beta<\min(1,\sigma),\quad 0<\alpha<\beta/8,
 \qquad P>1,\qquad \epsilon_\alpha=\alpha^P.
\]
Define a deterministic nonnegative phase barrier
\[
 B_\alpha(t,x,v)=\epsilon_\alpha
       \bigl(1+|x-tv|^2+|v|^2\bigr)^{\beta/2}.
 \tag{3}
\]
Its material derivative is exactly zero:
\[
 (\partial_t+v\cdot\nabla_x)B_\alpha=0.
\]
A physical velocity mark \(w\) changes the free-flight coordinates
\((x-tv,v)\) by \((-tw,w)\). For
\(f(z)=(1+|z|^2)^{\beta/2}\), the uniform estimates
\[
 |\Delta_\xi^2 f(z)|\le C\min(|\xi|^2,|\xi|^\beta)
\]
follow from its bounded Hessian and global beta-Hölder bound. Splitting the stable integral at
\(|w|=(1+t)^{-1}\) gives
\[
 |L_{q_j}B_\alpha(t,z)|
       \le C_B\epsilon_\alpha(1+t)^\sigma
 \tag{4}
\]
for EVERY admissible row, with a structural constant. Only
\(\beta<\sigma<2\) is used in the two radial integrals.

Set
\[
 E_{\alpha,j}(t)=h_jt+\int_0^t\eta_\alpha(s)\,ds
              +C_B\epsilon_\alpha\int_0^t(1+s)^\sigma ds ,
 \tag{5}
\]
and use the ACTUAL adapted height
\[
 \widetilde H_j(t)=H_j(t,Z_t)+B_\alpha(t,Z_t)-E_{\alpha,j}(t).
 \tag{6}
\]
It has the exact decomposition
\[
 d\widetilde H_j=d\widetilde M_j-d\widetilde K_j,\qquad
 d\widetilde K_j=dK_j+
 [C_B\epsilon_\alpha(1+t)^\sigma-L_{q_j}B_\alpha]dt
 \ge dK_j .
 \tag{7}
\]
The martingale from \(B_\alpha\) is included in \(\widetilde M_j\). It is obtained by ordinary localization and its finite stable beta moment, not by changing the original law. Thus every decreasing convex loss of \(\widetilde H_j\) has a favorable clock term, with NO remaining ordinary-source coefficient, even if its optimized height derivative is unbounded.

For a growing horizon, the explicit deterministic shift obeys
\[
 E_{\alpha,j}(T_*)\le T_*h_j+C\alpha^2+
                  C\alpha^P(1+T_*)^{\sigma+1}.
 \tag{8}
\]
Any later scale schedule must check this displayed quantity. At fixed alpha and its selected finite horizon, \(j\to\infty\) is still the first limit.

## 2. The barrier controls the complete receiving phase, not a clipped overshoot

On a fixed strip, the AHB two-anchor envelope implies
\[
 \operatorname{dist}(U_\alpha(t,x,v),[0,1])
 \le C_{T_*}\alpha[1+\log R]R^\alpha,\quad
 R=(1+|x-tv|^2+|v|^2)^{1/2}\ge1 .
 \tag{9}
\]
The constant can be made explicit from AHB's gauge: it grows at most through a polynomial in \(2+T_*\) inside the logarithm and its alpha-th power. In particular the argument below is uniform for polynomially growing \(T_*\), with
\[
 \eta_\alpha(T_*)\le
 C\alpha[1+\log(1/\alpha)+\log(2+T_*)]
       \exp\{C\alpha[\log(1/\alpha)+\log(2+T_*)]\}.
 \tag{10}
\]
Here \(\eta_\alpha(T_*)\to0\) whenever the displayed right side tends to zero; fixed and polynomial-log horizons satisfy this.

To verify (10), split \(R\) at
\(\alpha^{-Q}(2+T_*)^Q\), with one sufficiently large structural \(Q\) depending on \(P,\beta,\sigma\). Below this radius, use (9) directly. Above it, \(\epsilon_\alpha R^\beta\) dominates
\(C\alpha(1+\log R)R^\alpha\), since \(\beta-\alpha>0\). This gives the global lower bound
\[
 \min(U_\alpha,1-U_\alpha)+B_\alpha
                              \ge-\eta_\alpha(T_*).
 \tag{11}
\]

The SAME conclusion holds for the actual classical \(W_j\), up to its uniform approximation error \(\delta_j\), for all sufficiently large \(j\):
\[
 H_j+B_\alpha\ge-\eta_\alpha(T_*)-\delta_j
                        \quad\hbox{on ALL phase space}.
 \tag{12}
\]
Indeed on the \(2R_j\) approximation box use (11) and the uniform error. Outside that box, the CPB global cutoff bound
\(|W_j|\le M_j\le C_{T_*}(1+R_j)^\alpha\) is dominated by
\(B_\alpha\ge c_{T_*}\alpha^P R_j^\beta\). This is a genuine all-receiver comparison, with \(j\) taken large at fixed alpha and horizon.

In particular, if the true box exit receiver has
\(\max(|X_{\tau_j}|,|V_{\tau_j}|)\ge R_j\), then
\[
 B_\alpha(\tau_j,Z_{\tau_j})
   \ge c_{T_*}\alpha^P R_j^\beta
   \ge M_j+g+E_{\alpha,j}(T_*)
 \tag{13}
\]
for large \(j\). Its ACTUAL folded modified height therefore satisfies
\(\widetilde H_j(\tau_j)\ge g\), irrespective of the size of its overshoot.

Write
\[
 \bar\eta_{\alpha,j}
  =\eta_\alpha(T_*)+\delta_j+E_{\alpha,j}(T_*).
\]
Every actual sender and receiver in the calculation then obeys
\[
 \widetilde H_j\ge-\bar\eta_{\alpha,j}.
 \tag{14}
\]
This deterministic lower bound is used only for the fold-absorption geometry. Growing negative-height moment estimates are better: since \(B_\alpha\ge0\),
\[
 (-\widetilde H_j)_+\le O_j+E_{\alpha,j}(T_*),
 \tag{15}
\]
where \(O_j\) is the original true maximal overshoot. The new barrier does not worsen its random negative tail.

## 3. The honest own-color stop and all its receivers

Let
\[
 Y_I=I+(1-2I)W_j,\qquad
 S_j=\tau_j\wedge\inf\{t\ge0:
            Y_I(t,Z_t)+B_\alpha(t,Z_t)-E_{\alpha,j}(t)\ge g\}.
 \tag{16}
\]
The initial convention is the displayed first-entry convention. The law and stop are independent of the observation output and horizon. Select a finite strip and a parameter schedule with
\[
 \kappa_{\alpha,j}:=g+E_{\alpha,j}(T_*)<1/4,\qquad
 g+\bar\eta_{\alpha,j}\longrightarrow0
 \tag{17}
\]
in the stated limit order.

Before this stop,
\(Y_I<g+E_{\alpha,j}-B_\alpha\le\kappa_{\alpha,j}<1/4\).
Consequently the raw own height equals the folded height at EVERY live sender:
\[
 Y_I=H_j,\qquad \widetilde H_j<g.
 \tag{18}
\]
At a true receiver it need not equal the folded height.

There are two receiver classes.

* If \(\widetilde H'_j\ge g\), the TPG loss below is zero for every decision. This includes ALL actual box-exit receivers by (13) and every continuous own-gray crossing.

* If a positive-time killing mark has \(\widetilde H'_j<g\), it is necessarily an opposite-color receiver. The own stop condition and folded value imply
\[
 Y'_I>1/2,\qquad
 1-Y'_I+B'_\alpha-E_{\alpha,j}<g,
\]
hence
\[
 Y'_I>1-\kappa_{\alpha,j}.
 \tag{19}
\]
Its single-mark ORIGINAL fold remainder is
\[
 r_j(w)=H_j+(1-2I)(W'_j-W_j)-H'_j
       =2Y'_I-1\ge1-2\kappa_{\alpha,j}.
 \tag{20}
\]
The paired remainder in (2) is \(R_j(w)=r_j(w)+r_j(-w)\).

Thus there is no unclassified phase-fence death or separately charged true-box overshoot. The barrier has not projected a receiver; it has made its actual loss zero where (13) holds. Initial nonzero opposite exclusions are treated as part of the original initial population selection, as explained in Section 7; they are not paid with a nonexistent initial fold clock.

## 4. The entire loss, its kink, and its full inverse term

For integers \(m\ge3\), \(\ell\ge m-1\), set
\[
 q=m-1,\qquad
 \phi_b(h)=L_b(h/g)
  =(1-h/g)_+^\ell
        [(b+(-h/g)_+)^m-(-h/g)_+^m].
 \tag{21}
\]
The symbol \(q\) in (21) is the convex-root exponent; the original physical row remains \(q_j(w)\).

By CRF30, \(\phi_b^{1/q}\) is globally convex and decreasing. The derivative kink at zero is upward, and its convex Itô--Meyer remainder is nonnegative. Use one consistent predictable subgradient throughout. A right-shifted root smoothing can justify the identity while preserving zero loss on \(h\ge g\); it does not authorize replacing the exact polynomial frozen profiles by their smoothing.

For a positive observation kernel at a fixed output, write \(G\) for its sending value and \(G'\) for the value at the true physical phase receiver. Keep the decision \(b\) fixed at that output. Define
\[
 {\cal I}_w=(q-1)G\phi_b(h)
       \left[\left({G\over G'}\right)^{1/(q-1)}-1\right].
 \tag{22}
\]
It always satisfies
\[
 {\cal I}_w\ge-(q-1)G\phi_b(h).
 \tag{23}
\]
At an un-killed mark, the exact complete jump-tangent expression is
\[
 G'\phi_b(h')-G\phi_b(h)-G\phi_{b,H}(h)(h'-h)
       ={\cal R}_w-{\cal I}_w,\qquad {\cal R}_w\ge0,
 \tag{24}
\]
where \({\cal R}_w\) is the sum of BOTH nonnegative remainders in CRF30. In (24), \(h'\) is the true \(\widetilde H_j\) receiver, including the physical barrier jump. The inverse exponent is exactly \(1/(m-2)\), uniformly in the decision.

The taper gives the useful pointwise ratio, at every live \(h<g\),
\[
 -\phi_{b,H}(h)\ge{\ell\over g-h}\phi_b(h),
 \qquad
 {\phi_b(h)\over-\phi_{b,H}(h)}\le{g-h\over\ell}.
 \tag{25}
\]
At the zero kink use a consistent one-sided slope; the extra negative derivative on the negative side only strengthens (25).

All mark calculations are first performed on a finite symmetric stable annulus. The final full inverse integral is the one with the original EVEN row over every mark, with exponent (22). Its integrability requires the independently proved full-mark kernel estimate. Neither a survivor-only evenness nor a fitted conditional row is assumed.

## 5. Killing keeps the SAME full even-row inverse current

At a killing mark, include the actual receiving value first and then subtract its actual removal. The complete jump-tangent-plus-removal is exactly
\[
 {\cal J}^{\rm kill}_w
       =-G\phi_b(h)-G\phi_{b,H}(h)(h'-h).
 \tag{26}
\]
No \(G'\) appears because its two actual receiver terms cancel. The tangent still contains the true modified folded increment, not the raw own-height increment.

### 5.1 Zero-loss gray receivers

If \(h'\ge g\), then \(h'-h\ge g-h\), so (25) gives
\[
 {\cal J}^{\rm kill}_w
       \ge(\ell-1)G\phi_b(h)
       \ge(q-1)G\phi_b(h).
\]
Together with (23), this proves
\[
 {\cal J}^{\rm kill}_w+{\cal I}_w\ge0 .
 \tag{27}
\]
This margin is essential. Merely deleting the killed marks from (22) would destroy the full even-row cancellation at small physical marks. Equation (27) retains their exact inverse term.

### 5.2 Nonzero opposite receivers

By (23), (26), and (25),
\[
 {\cal J}^{\rm kill}_w+{\cal I}_w
 \ge-G[-\phi_{b,H}(h)]
   \left[q{\phi_b(h)\over-\phi_{b,H}(h)}+(h-h')_+\right].
\]
Since \(q\le\ell\), \(h<g\), and both heights satisfy (14),
\[
 {\cal J}^{\rm kill}_w+{\cal I}_w
 \ge-2(g+\bar\eta_{\alpha,j})
                    G[-\phi_{b,H}(h)] .
 \tag{28}
\]
This bound is uniform in every unbounded decision root and every output.

Evenness of the original row and (20) give
\[
 \int_{\rm nonzero\ opposite\ death}q_j(w)\nu(dw)
 \le {q_{\max}\over2(1-2\kappa_{\alpha,j})}
                       \int R_j(w)\nu(dw).
 \tag{29}
\]
Therefore, for any fixed \(0<\varepsilon<1\), conditions (17) imply, first at sufficiently small alpha and then sufficiently large \(j\),
\[
 \int_{\rm opposite}
       [{\cal J}^{\rm kill}_w+{\cal I}_w]_-q_j(w)\nu(dw)
 \le\varepsilon{\lambda\over4}G[-\phi_{b,H}]
                  \int R_j(w)\nu(dw).
 \tag{30}
\]
This is absorbed in the SAME original fold reserve of (2). No huge-tail split or residual source-gradient estimate is needed, because the coercive barrier supplied the all-receiver lower bound (14).

The predictable sending indicator is \(1_{\{t\le S_j\}}\), so the original terminal mark is included. In the \(dt\)-compensator it agrees almost everywhere with the usual live indicator \(1_{\{t<S_j\}}\). These are not interchangeable inside the literal jump sum.

## 6. The resulting native height/original-mark ledger

Apply the three-slot envelope with the actual slot weights
\(\omega_*=a=1-2p\), \(\omega_0=\omega_1=p\), holding the actual minimizing decisions fixed at each output. The slot index below is \(s\in\{*,0,1\}\); these weights are not EXF's normalized KKT weights. Sum (24), (27), and (30), and combine them with the favorable clock in (7). The original height/mark part of the exact stopped current has the lower bound
\[
 \begin{split}
 d{\cal N}_{\rm native}
 \ \ge\;&\sum_s\omega_s\int
       G[-\phi_{b_s,H}]\,
       \left\{ {\lambda\over4}A_W\,dt
             +(1-\varepsilon){\lambda\over4}
                           \int R_w\nu(dw)\,dt
             +dK_{\rm extra}\right\}\\
 &\quad+\ d{\cal R}_{\rm surviving}
       +d{\cal R}_{\rm gray}
       +d{\cal C}_{\rm convex}
       -{\cal I}_{\rm FULL}\,dt .
 \end{split}
 \tag{31}
\]
Every displayed measure except the last signed inverse term is nonnegative. The extra clock includes the nonnegative barrier correction and any native increasing part beyond (2). The gray remainder is the nonnegative quantity in (27); the surviving remainder includes both CRF terms. The convex measure retains the actual kink contribution if one is present.

Equation (31) is stated for the original height and physical-mark block. The explicit covariance derivative, accumulated-seed transport, auxiliary new-Poisson current, and any output reference terms remain exactly those of the chosen observation. They are not included or canceled by notation. RSD30/REF30 can pay their declared rare-seed terms at the actual first variation.

The key point is that \({\cal I}_{\rm FULL}\) is still the integral of (22) over EVERY original mark with the original even row. There is no survivor-only kernel estimate in (31). All genuine gray/box deaths have been included, and the only nonzero first-own-gray death was paid by its real fold remainder.

The full inverse current alone is generally an order-one observation clock. Dropping every positive remainder in (31) does not retain EXF's small-\(p\) Fisher coercivity. The remaining main research gate is a comparison of (31) with the frozen positive-polynomial Fisher production, or a direct coercive lower bound on its retained true native reserves.

## 7. Initial and fine faces: effects of the actual modification

At time zero \(E_{\alpha,j}(0)=0\), and the compact original initial support has \(B_\alpha(0,Z_0)\le C\alpha^P\). On COV's flattened initial output core, each color has conditional positive own-height mean at most \(C\alpha\). After applying the initial convention in (16), the weighted live taper mass satisfies
\[
 E[\,(1-\widetilde H_j(0)/g)_+^\ell
                  1_{\{S_j>0\}}\mid Y,i\,]
 \ge1-C{\ell\over A}-C{\ell\alpha^{P-1}\over A}-C\alpha-o_j(1),
 \quad g=\alpha A .
 \tag{32}
\]
To see this, use
\((1-h)_+^\ell\ge1-\ell h_+\). A discarded initial gray point already has a nonpositive right side. A discarded initial NONZERO-loss point must be opposite, and its conditional probability is \(O(\alpha)\) by the original own-height first moment. Subtract its indicator in this lower estimate. No initial fold payment is invented.

Since \(L_b\ge(1-h)_+^\ell b^m\), the raw three-slot variational formula gives the same positive coarse supply when \(\ell/A\) is a sufficiently small structural constant. The exact Gramian/core choice must still accommodate EXF's \(m\)-dependent covariance; this note does not silently replace COV's fixed-covariance hypothesis.

For any live pair of opposite original colors at the SAME physical time, (16) and \(B_\alpha\ge0\) imply
\[
 W_j(z_1)-W_j(z_0)>1-2[g+E_{\alpha,j}(T_*)].
 \tag{33}
\]
Thus the usual sharp-field fine exclusion remains valid with the actual widened threshold \(g+E_{\alpha,j}(T_*)\). The positive barrier can only tighten the live raw-height condition. At outputs whose good inputs contain one color, the exact pure-color risk is zero even for negative modified heights. Bad-input moments and the actual noise-tail/fine weights must still be estimated; they are not declared zero.

Finally, (15) shows that every old growing negative-overshoot moment remains available with the explicit deterministic addition (8). In particular the REF30 moment calculation applies once
\[
 {(m+\ell)E_{\alpha,j}(T_*)\over g}
\]
is sufficiently small. For a fixed or polynomial-log horizon, \(P>1\) and the stated limit order allow this under the usual \(m+\ell=O(A)\) regime.

## 8. Scope and continuation

The new construction uses one actual law and one honest original-path stop. It supplies a source-free modified height, a full receiving lower bound, literal zero loss at all genuine box exits, and all-mark absorption of the only nonzero own-gray killing events. It also preserves the complete even-row inverse term rather than breaking it by survival conditioning.

It does not prove the unrestricted Hölder target. The exact native mixed height/observation term still has to retain enough of EXF's Fisher reserve to pay covariance dilation with the small \(pm^2\) clock. The coarse horizon and fine bad-input schedules also require their declared parameter checks. Those are now the explicit remaining interfaces for this loss.


Version 2 changes only the slot notation in Section 6, distinguishing the actual weights from EXF's normalized KKT weights. The mathematical ledger and all estimates are unchanged. The frozen v1 source is `369a3c46b42ddc85e98ae77b4f5f76f4c3ac5392`.
