# Independent audit of nested native caps and the Shannon receiving measure

**Reviewed source.** NST29 v1, Git blob ed17458b4ecbd1cb987e7233ec1ffbb4cbbf2bc4. Independent reconstruction by /root/audit_receivers, 18 November 2026. [Nested native caps and the moving Shannon entropy of true receivers](../notes/receiver_nested_caps_and_stable_shannon_trace.md)

**Verdict.** The displayed results (1)–(9) hold for the stated fixed rates, strip, cap range, fixed odd copy count and original conditional populations, with the fixed-\(\alpha\) classical limiting order. The optional fractional-edge remark in §3 requires a uniform logarithmic integral in the variable being averaged. The required distinction and its effect on (6)–(9) are recorded below.

## Common row, nested stops and original mass

SBR's cutoff and shifted fields can be chosen once at \(r_0\). An active field at \(r\leq r_0\) is on that same selector plateau. On inactive senders the smooth hinge has nonnegative receiving drift. The paid source and original row comparison in SBR13–15 therefore apply at every declared cap. For \(s=r-g_i>0\), convexity gives \(s\psi'(s)\geq\psi(s)\), and \(g_i\psi'(s)\geq0\). Hence \(\partial_r[\psi(r-g_i)/r]\geq0\), including the flat and frozen branches by continuity. Positive support and literal zero at each individual box receiver are preserved.

At the initial anchors, \(\min(r,g_i)\leq\min(r_0,g_i)\) and the smoothing costs at most \(\zeta\), proving the numerator of (1) uniformly in these caps. The clipped correct-color error is dominated by the one minus the stopped, unsmoothed hinge at \(r_0\). Thus (2) has the explicit constant factor \(1/r_0\) before absorbing this fixed choice. Conditional independence is used only at the initial product experiment. The strict majority initial deficit is bounded by \({k\choose q}d_i^q\), with \(d_i\) the one-copy mean initial deficit. Optional sampling of the nonnegative deficit supermartingale gives (3) for genuine crossings by \(H\), counting an initially violating branch once. A path with no crossing has \(\tau_r=\infty\) for this event.

If \(r_1\leq r_2\), the correct majority satisfies \(F_{r_1}(s)\leq F_{r_2}(s)\) at every time on the same path. It follows that \(\tau_{r_1}\leq\tau_{r_2}\) and \(\mu_i^{a,r_1}(t)\leq\mu_i^{a,r_2}(t)\) as unnormalized measures of the same continued phase. This comparison survives individual feature exits and any later recovery of the instantaneous majority. As \(h\) increases through a band boundary, the cap drops. The entropy jump \(E^a(h+)-E^a(h-)\) is consequently nonpositive by coordinate monotonicity. Summing the bandwise integrals of the ordinary \(h\) derivative gives the outer face difference minus the sum of these jumps and thus dominates the outer difference. Equivalently its absolutely continuous derivative dominates its full distributional derivative. One-sided endpoint traces give the same sign.

## Shannon gradient and the actual time debit

On any range where each original conditional color loses at most \(1/4\), its unnormalized surviving mass is at least \(3\pi_i/4\). The even-row split at radius \(R/4\) gives a \(C H q_{\rm hi}R^{-\sigma}\) upper bound for the supremum velocity tail. Up to \(H\), position is controlled by the time integral of velocity and the compact anchors. An original conditional supremum moment of order \(0<\beta<\min(1,\sigma)\) therefore bounds the tails of every surviving submeasure. A single sufficiently large phase ball contains at least a fixed positive mass of each color. This applies before or after a time atom and along the entire linear removal segment, since every segment measure contains the post-removal measure.

The autonomous second smoothing family matches the constant-amplitude kinetic stable kernel after spatial reflection. In the lower profile of Theorem 1.1, \(\inf_{s\in[0,1]}|x-sv|\leq |(x,v)|\), and the exponent \(1-d-\sigma\) is negative. This gives the lower profile \((1+|S_h^{-1}y|)^{-2(d+\sigma)}\) after absorbing the fixed amplitude. Retaining a fixed amount of the first family's mass in a scaled compact ball preserves this lower bound up to a fixed factor. The matching density ceiling and product lower bound on the retained phase ball give (4) separately for each joint population. The factor \(h^{-k d(1+2/\sigma)}\) cancels from \(P/P_i\). The same estimate holds for gradients of full, alive and intermediate populations, with each gradient evaluated at its own pair of densities. [Hou and Zhang, Theorem 1.1, equations (1.11)–(1.14)](https://arxiv.org/html/2410.18614v2)

For a true receipt subevent \(A\) of mass \(m>0\), Jensen on its original conditional probability gives

\[
E[1_A\log(1+|Y|)]\leq (m/\beta)\log(C/m).
\]

Here \(Y=Z_\tau+N_h\) uses the actual phase and prescribed noise. Its \(\beta\) moment is controlled by the supremum moment and the stable noise moment uniformly over \(0<h\leq1\), including a floor chosen from the receiving time. This proves (5), retaining \(E[1_A|\log h|]\) for a random floor.

For the killed law let \(\nu_i(dt,dz)\) be the original color mass removed at \((\tau,Z_\tau)\). Optional Dynkin stopping, followed by subtracting the actual terminal term, yields the unrestricted generator on pre-exit history labels and the source \(-\nu_i\). At a causing jump the unrestricted generator includes the true outgoing and incoming values, and the source subtracts the true incoming phase. Convolution sends the source to \(-N_i\) with \(N_i(dt,dy)=(K_h^{\otimes k}*\nu_i)(dt,dy)\). At a deterministic atom \(t\), let \(P^\pm\) denote the pre- and post-removal output densities and \(N_{i,t}=P_i^- -P_i^+\). The exact positive Shannon debit is

\[
D^h(\{t\})=\int_0^1\sum_i\int
 \log\!\left(\frac{P_0^\theta+P_1^\theta}{P_i^\theta}\right)
 N_{i,t}(y)\,dy\,d\theta,\qquad P_i^\theta=P_i^- -\theta N_{i,t}.
\]

On the nonatomic part the integrand is the current alive gradient against \(N_i\), including any singular continuous exit-time measure. One way to justify this decomposition is to shear into coordinates \(y=x-tv\) at a fixed positive floor. The physical current in the sheared equation has integrable spatial norm with a small positive polynomial weight by the paired kernel bounds in FRA6.1a–c and bounded pre-exit labels. The convolved receiving measure has finite variation in the same weighted norm by its actual stopped moment. Fubini then gives a scalar bounded-variation time path for almost every spatial point and each color. The ordinary vector bounded-variation chain rule applies there, since the compact lower mass gives strictly positive densities on spatial compacts. Its atomic term is the displayed secant. The logarithmic envelope (4) and the spare moment pass the spatial cutoffs. This argument requires no first velocity moment and accounts for time atoms without identifying the surviving gradient with the full-law gradient.

Integrating the common envelope in (4) against all these true receiving phases gives (5) and (7) without decomposing the probability budget across atoms. For plain \(dh\), \(\int_0^1|\log h|\,dh=1\). For a fractional edge an explicit valid example is averaging in the Lebesgue horizon \(T\) with \(u=T-\tau\in(0,1]\), \(h=u\) and weight \(u^{-\gamma}\), \(0\leq\gamma<1\), on the same receipt. Tonelli uses \(\int_0^1u^{-\gamma}|\log u|\,du=(1-\gamma)^{-2}\). In general the uniform corresponding logarithmic integral must be established for the actual \(h\). An integrable density with respect to \(dt\) gives no uniform estimate for its evaluation against a possibly atomic exit-time measure. This qualification concerns the optional edge remark. Equations (6)–(9) use ordinary \(dh\).

## Band calibration, rectangle and scope

Inside each band the cap and stopping event are independent of \(h\). The physical commutator leaves the \(q_{\rm lo}/2\) velocity baseline and the two positive oblique \(q_{\rm lo}/4\) terms. BRC's paired posterior estimates take any two positive finite sender measures carrying their own even original marks. They apply to the joint survivor histories without requiring independent copies after the majority stop. Each jump still acts in one block. The time debit just derived gives precisely the negative \(dD^h\) in (6). Both outer time faces remain in the integrated rectangle. Initial failures can enter the initial face or a separate mass at zero, once.

For \(r=b\alpha\lfloor z\rfloor\), choose \(b c_f\leq r_0\). At fixed \(\alpha\) the classical errors can be made small relative to \(\alpha\) over the finite strips. Then \(m\leq C z^{-q}\) for sufficiently large \(z_0\), and (5) gives \(D^h([0,H])\leq C z^{1-q}\), using monotonicity of \(m\log(1/m)\) for small \(m\). With \(dh=-\sigma e^{-\sigma z}dz\), integration gives (8). The Brier integrand is coordinatewise increasing, so the full original population can upper-bound the surviving Brier on this very law.

Positive correct majority gives \(q\) active unexited coordinates of the appropriate raw color. Two opposite surviving supports intersect in at least one such coordinate index. On it, their clipped fields satisfy \(f_{\rm low}<r\) and \(f_{\rm high}>1-r\), even if a raw field lies outside \([0,1]\). Two observations within the stated kinetic radius of the same output would put the phases at distance at most \(C e^{-\gamma z}\). Set \(x=\alpha z\). For large structural \(z_0\) and \(0<x\leq c_f\), the KPF prefactor and triangle constant give

\[
(1+C\alpha)(C e^{-\gamma z})^\alpha
\leq e^{-0.4 x}\leq1-0.3x <1-2b\alpha\lfloor z\rfloor ,
\]

with \(\gamma=1/2,\ b=1/10\) and, for example, \(c_f\leq1\). The positive margin absorbs the fixed-\(\alpha\) approximation error on the whole declared strip. Thus the conditional observation noise alone can cause decoder error, of probability at most \(C_k e^{-\beta(1-\gamma)z}\). The Brier risk is bounded by classification error. If \(M\leq1\) is total surviving mass and \(e\) is its Bayes error, normalized binary entropy followed by Jensen gives \(E^a\leq M H_{\rm bin}(e/M)\leq e\log(e_{\rm Euler}/e)\), with \(e_{\rm Euler}=\exp(1)\). This proves (9) for the unnormalized alive law. The estimates hold on the classical prelimits and survive their stated limiting inequalities. Identifying a first passage of a limiting nonsmooth field would be a separate assertion.

**Dependency versions.** At base 80892999d77bab892ae27066df7dc2370a22041e the SBR, WMT, KPF, SKR and BRC proof and review hashes agree with NST29's list. I also checked the fixed-floor kinetic shear and weighted operator proof in FRA, 2f510031b18ab0f23d485fe1b806a6c45185c454. No uniform comparison between the covariance loss, time faces and coarse entropy follows from this audit.
