# A finite number of affine-phase coefficient pieces

Version APS1, 2026-10-24. **Complete dependent extension; separate whole review requested.** The all-dimensional input is APOD1–APOD4 in affine_phase_occupation_all_dimensions.md, frozen e7a88741b6391056a79111948bcbe9cafe9cc1c4, whose whole review is being completed separately. The scalar ancestor APO1–APO6, 71593f11664fcca8abe8ee32dc977b33d26ca108, already has two whole reviews. This note proves the precise finite-switching consequence of that occupation input and identifies why arbitrary switching does not follow from it. It does not resolve the unrestricted target.

## APS1 — Exact additional hypothesis and resulting estimate

Fix an integer N>=1. In any dimension d>=1, retain all target hypotheses, with sigma=2s, and suppose there is a deterministic partition
\[
 0=t_0<t_1<\cdots<t_M=1,\qquad M\le N,
\]
such that on the jth time interval the increment coefficient is
\[
 k(t,x,v,w)=A_j(a_jt+b_j\cdot x,v,w),
 \qquad a_j^2+|b_j|^2=1,
 \qquad \lambda\le A_j\le\Lambda,
 \quad A_j(y,v,w)=A_j(y,v,-w).                         \tag{APS1.1}
\]
There is no lower bound on interval lengths. The phases and Borel functions may change arbitrarily at the partition points. Assign either neighboring formula at those finitely many times; all comparisons below are almost-everywhere comparisons, and the classical solution is continuous in the interior. The solution and source need not have any phase invariance.

Under APOD's proved occupation input, the target-shaped estimate follows with
\[
 \|f\|_{C^{\alpha_N}((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C_N\big(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\big),
                                                               \tag{APS1.2}
\]
where alpha_N in(0,1) and C_N depend only on d,s,lambda,Lambda,N. They are uniform in the partition locations, phase vectors, coefficient oscillations and all radial complexity. The classical domain is the same as APOD and AHP: local C1 in t,x and C2 in v, with compact-continuous derivatives and bounded measurable exterior-velocity values. No broader conditional-principal-value domain is asserted.

This is a genuine enlargement of the one-phase class. In particular it allows a fixed finite number of arbitrary autonomous spatial kernels, alternating with arbitrary position-independent time-dependent kernels. The dependence on N is essential to the result claimed here.

## APS2 — One actual cutoff family, with no state resets

For each j fix once an offset u_j in[0,1). Write ell_j(v)=a_j+b_j dot v, and choose the APOD dyadic coefficient
\[
 a_{0,j}(v)=\lambda|\ell_j(v)|/
 2^{\lfloor\log_2|\ell_j(v)|-u_j\rfloor+u_j+1}
 \quad(\ell_j(v)\ne0),
 \qquad a_{0,j}=\lambda/2\quad(\ell_j=0).
\]
Thus lambda/2<=a0,j<=lambda. For one common physical increment cutoff delta, set k_delta=a0,j(v) below delta on the jth interval and leave the original coefficient unchanged above delta.

Construct the process by APOD's actual operational-time stable baseline and positive finite remainder on the current time piece. Stop at its next deterministic partition time, retain the entire physical state (X,V), and concatenate the next piece using its prescribed original law from that state. There is NO reset, redraw, or recentering of either coordinate at a switch. A finite concatenation gives a nonexplosive Borel strong Markov law in extended physical time with exact transport dX=Vdt and compensator k_delta nu_d dt. One can equivalently use independent future driving noises at each switch. Each piece's clock has fixed positive bounds, and deterministic switch times add no velocity jump. The bounded-test Dynkin identity telescopes across switches with their common state, so no interface source is introduced.

The entire family, including every a0,j, is fixed before choosing a receiving set or an accuracy tolerance. The bounds lambda/2,Lambda hold globally, independently of N, the interval lengths and delta. Extending outside the original time strip by a constant coefficient if needed adds at most two harmless pieces.

## APS3 — Projected occupation and null-set avoidance concatenate

Let omega be the APOD modulus for a fixed comparison geometry, and assume the comparison time window is contained in the original partitioned strip [0,1], as in the PDE application. For a deterministic receiving set E, put E_j=E intersect {t in the jth interval}. Conditional on survival up to a piece boundary, its starting state is an actual random state in the comparison region. APOD applies from every deterministic such state and uniformly over the truncated remaining duration. Integrating its bound over that starting law yields
\[
 E\int_0^{T\wedge\tau_D}1_E(t_*+s,X_s)ds
 \le\sum_{j\ {\mathrm{visited}}}\omega(|E_j|)
 \le N\omega(|E|).                                   \tag{APS3.1}
\]
The trivial elapsed-time bound may be imposed. Hence
\[
 \omega_N(m)=\min\{1,N\omega(m)\}\longrightarrow0
 \quad(m\downarrow0)                                 \tag{APS3.2}
\]
is a uniform projected occupation modulus on that strip. For a comparison window meeting the constant time extensions described in APS2, replace N here by N+2; the dependence is still only on N. A process started inside a time piece visits at most N remaining original pieces. No independence between successive states is presumed.

For each fixed delta, APOD's qualitative joint occupation absolute continuity holds conditionally on every piece's starting state. Integrating those conditional laws and summing the finitely many pieces gives occupation absolutely continuous with respect to dt dx dv. The partition times themselves have zero time occupation. Stops only restrict these measures. Thus every jointly null essential-source exceptional set is avoided from every deterministic initial point. No uniform joint-density estimate is used.

## APS4 — Scaling, the original kernel, and the Holder interface

A kinetic translation, Galilean shift and anisotropic scaling acts affinely on physical time, so it sends the deterministic partition to another deterministic time partition with at most N pieces in the normalized interval. On each piece its phase is another nonzero affine spacetime phase. APOD4's covector normalization and logarithmic-offset identity preserve the exact custom cutoff form, with radius delta/r and some offset u'_j. All offsets and phases are already uniform in APS3. Backward time reverses the order of the pieces and reflects velocity as in AHP2; it does not increase their number.

For a bounded classical comparison test G, evenness gives, on any fixed compact comparison base,
\[
 |L_{k_\delta}G-L_kG|
 \le C_{d,\sigma}\Lambda\|D_v^2G\|_{\infty,\mathrm{compact}}
                           \delta^{2-\sigma}.          \tag{APS4.1}
\]
This error has NO factor N: it holds at each base with the active piece and is integrated over the original total time. The finitely many switching times do not affect the a.e. inequality. Qualitative occupation absolute continuity from APS3 justifies the actual-kernel supersolution comparison with essential bounds, exactly as AHP3 does. The kernel is not replaced by an extremal selector, which could destroy its structural class.

The open-box support, confinement and jump-hitting arguments CB2–CB5 use only the fixed actual ellipticity bounds, the bounded-test comparison, Markov restart and projected occupation. All now hold with omega_N. They give one-scale oscillation reduction with constants depending on N. NB2's nonlocal tail clipping changes only the test/source, and the coefficient class remains closed under every rescaling. Its nested-cylinder iteration therefore gives APS1.2, including cylinders that cross switching times; this is not merely a collection of separate estimates on the open pieces.

The exact dependencies for this final deterministic interface are conditional_holder_bridge.md, 2cd23572809bca17986841017590f6810fba2d10, nonlocal_bridge.md, 98b0ccf67dd52113fa215e4a5e93707b4d44edf3, and the actual-kernel comparison argument AHP2–AHP4 in affine_phase_holder.md, 4c437f08517bd8adf88128e41ea43fb78b45a4c7. AHP's d=1 occupation input is replaced here by the explicitly stated all-d APOD input; its actual-test and tail steps are dimension independent, with the dimension factors retained in APS4.1 and CB/NB.

## APS5 — Why arbitrary time discretization does not close the full class

The proof supplies a modulus for each FIXED N. The mere premise omega(m)->0 does not imply that
\[
 \sup_{N\ge1} N\omega(m/N)\longrightarrow0.
\]
For example a hypothetical local modulus C m^beta with 0<beta<1 gives the summed bound C N^(1-beta)m^beta. Capping this at the total time still gives no vanishing bound uniform over N. The actual APOD modulus is not asserted to have a power rate; the example identifies the logical loss in a deduction based only on such local moduli.

The same loss is visible even in the simple density-layer accounting h+C h^(-Q_d)|E_j|. With N intervals of length Delta=1/N, choosing |E_j| of order Delta^(Q_d+1) leaves an order-Delta bound per piece while the total receiving measure is of order N^(-Q_d). Summing those local upper bounds gives order one. This is a limitation of the estimate, NOT a construction of actual concentrated laws: the real process carries its correlated state across the partition, and the piecewise worst-start estimate has discarded that information.

Thus unbounded switching, arbitrary measurable dependence on both t and x, and uniform approximation by increasingly many phase pieces require an additional estimate that retains the transported starting laws or otherwise avoids the accumulated initial-layer cost. Neither that estimate nor a counterexample is supplied here. The unrestricted target remains unresolved.
