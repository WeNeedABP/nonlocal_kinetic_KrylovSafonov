# Independent reconstruction of inverse center compression

Date: 2026-11-08. Reviewer: `/root/scalar_endpoint`.
Reviewed source: `notes/curvature_controls_inverse_center_compression.md`.
Exact reviewed Git blob: `ec645fae8b92fc82f1f5a964c49ec7ac58f0be5e`.

**Audit result:** NO_GAP_FOUND in the stated auxiliary same-fiber estimate, its constants, its integrated ordinary-time consequence, and its subcritical diagnostic. This is a written mathematical reconstruction, not formal verification. No endpoint absolute continuity or target resolution is covered.

## Reconstruction

Put \(F(v)=h(v)+b|v|^2\). The two exact minimizing properties give
\[
 F(y)\ge F(v_2)+2bc_2\cdot(y-v_2),\qquad
 F(v_2)\ge F(v_1)+2bc_1\cdot(v_2-v_1).
\]
At \(y=v_1+q\), subtracting the quadratic part gives exactly ICC1 after adding the corresponding support at \(v_1-q\). The argument permits extended receiving values because \(h(v_1)\) and \(h(v_2)\) are finite.

For \(e=v_2-v_1\), the cap and annulus assumptions give
\[
 (c_2-c_1)\cdot(q-e)\ge(3/4)\delta r-\delta\epsilon
 \ge \delta r/2,
\]
and \(r\le\delta/4\) then gives
\[
 \delta_q^2h(v_1)\ge b\delta r/2.
\]
Polar integration produces the stated \(k_d=a_d/2\), including the one-dimensional counting convention.

For \(1<\sigma<2\), solving the integrated inequality gives
\[
 \epsilon\ge \frac14
 \left[\frac{(\sigma-1)P}{k_db\delta}
       +(\delta/4)^{1-\sigma}\right]^{-1/(\sigma-1)}
 =\frac{\delta}{16}
 \left[1+\frac{(\sigma-1)4^{1-\sigma}}{k_d}
 \frac{P}{b\delta^{2-\sigma}}\right]^{-1/(\sigma-1)}.
\]
This agrees with ICC3. The logarithmic integral at \(\sigma=1\) gives ICC4. The case \(\epsilon\ge\delta/16\) is correctly covered because the displayed lower bound never exceeds \(\delta/16\). For \(\epsilon=0\), the improper annulus integral diverges at and above order one.

On the event that the comparison response is at most a fixed \(\epsilon\), ICC2 supplies a deterministic lower bound for the curvature of the *actual* selected source. Integrating that indicator against the original alive time measure proves ICC6. No source-law transfer to the comparison minimizer occurs. The shifted-center height estimate follows from the old winner as a competitor and \(|v-c|\le\sqrt{D/b}\); it gives the stated fixed compact localization.

Finally, the clipped cusp \(h(v)=a\min(|v|,\delta)\), \(\delta=a/b\), has the asserted plateau and full curvature \(4a\delta^{1-\sigma}[(1-\sigma)^{-1}+\sigma^{-1}]\) for \(\sigma<1\). Both the inner and outer velocity integrals were retained.

## Relation to the endpoint question

The estimate is useful inverse-response information. It cannot alone control the upper expansion or singular image defect of an offset-to-position map, because the two endpoints of that map see different physical fibers.

The current-window SCJ construction makes this distinction concrete: it has the stronger global bound \(1/2\le\partial_cg_n\le1\), and even \(\partial_zX_n^z(t)\ge t/2\), yet its limiting scalar endpoint map develops a jump on a positive-probability Brownian tube. SCJ satisfies a global upper original source inequality but fails the paired lower-source consequence. Thus an attempt to combine ICC with a native spatial-feedback estimate must genuinely use additional paired source information.

No changes to the reviewed source were made.
