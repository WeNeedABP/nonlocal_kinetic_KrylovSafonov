# Independent audit of the tiled global-log obstruction

Date: 2026-10-25. Auditor: /root/phase_selection/audit_pas/audit_cantor.
Verdict: **NO GAP FOUND in the smooth instantaneous interpolation
obstruction.** The same sequence has diverging original-posterior
negative potential, bounded global pair-log, bounded favorable shape
energy, and bounded moments. This refutes the displayed GPL4
interpolation inequality, not a time-integrated actual-law estimate.

## 1. Frozen provenance and scope

| Source | SHA256 | Git blob |
|---|---|---|
| tiled_quadrant_global_log_obstruction_20261025c.md (TQG) | fba33a71326ef428550cf0ccbe0c9b7727373c25d70b0a06d7f236f1bbc7363c | 4ab67c77834298acac4de80d275a09cf888de70d |
| global_pair_log_time_budget_20261025c.md (GPL) | ca1e48e4cab264ff1857fe6fb723cf2b6b836fca1f997bac9a7e0d5cd5b4f22a | 56328226fa46f8b0c2745e118816623f22635575 |
| full_quadrant_modulation_obstruction_20261025c.md (FQM) | d9ea8ece086f39ba223d3e5b74c543d58e1a284b3b87aa2c2ca004bff0d0766a | c06e123821e13fa1051da9ded0e75957f1f62033 |
| full_quadrant_bounded_jump_identity_20261025c.md (FQB) | 28c35e17b4fc26a7a8202bd195427cde969b734a1394624ccb0c06e41645681b | 9552b824b4a5c422805a48ca14a639daa302af6c |

The author supplied the frozen hashes; I read all four files completely
and independently checked the local bytes. FQB/FQM's complete
reconstruction is in full_quadrant_modulation_audit_20261025c.md.
This review independently checks the new staircase, tiling, global
small-ball estimate, and fractional-product shape bound. No numerical
probe or author-confidence statement is used as evidence.
GPL1--3's separate positive process result is reviewed in
global_pair_log_time_budget_audit_20261025c.md.
No source or checkpoint file was edited.

The construction is for \(d=1\), \(0<\sigma<1\), label circle
\(M=2\pi\), real velocity, fixed unit row mass, and exactly zero
conditional mean. All profiles are smooth and compactly supported in
velocity for each \(N\). The assertion is a snapshot functional
inequality, not an evolution construction. No uniform derivative bound
is assumed on the posterior field.

## 2. A staircase with the required uniform constants exists

Fix the FQM profiles before varying \(N\), including an internal
interval \(I\), a larger affine region for \(B\), and a low phase
plateau \(J\) of \(f\). Choose a fixed slightly larger interval around
\(\overline I\) that is still strictly inside a \(2\pi\) internal cell.
A phase shift arranges this if needed. A fixed smooth unit-cell
transition can rise from zero to one, be constant on that interval,
and be flat near both endpoints. It may rise in the remaining
subintervals; monotonicity and the plateau are compatible.

On each of the first \(K/2\) cells, increase the value by \(2/K\);
on the remaining \(K/2\), decrease by \(2/K\), using the reversed sign
of the same transition. Cells have length \(2\pi/K\). Endpoint
flatness gives a smooth periodic concatenation, including the
turnaround at the half-circle. The resulting \(V_K\) lies in \([1,2]\).
Its derivative is bounded by a constant fixed by the transition:
vertical and horizontal scaling both contain \(1/K\).
It differs by \(O(1/K)\) from the triangular wave with slopes
\(\pm1/\pi\), because each cell stays between its two endpoint values.

All cells contain a plateau of \(V_K\) over the selected internal
\(I\)-neighborhood. A single \(d>0\), independent of \(K\), therefore
works after scaling that neighborhood to radius \(d/K\).
Higher derivatives of \(V_K\) need not be uniformly bounded and are
not used in the proof.

With \(r=N^{-\kappa}\) and even integers \(K\asymp\log N\), the field
\[
 \rho_a^N(v)=\frac1{2r}\pi_N(Ka,(v-V_K(a))/r)
            +\frac1{2r}\pi_N(Ka,(v+V_K(a))/r)
\]
has mass one and mean \(\tfrac12V_K+\tfrac12(-V_K)=0\), since the
internal mean is exactly zero. Smooth periodicity uses integer \(K\).
All velocities lie in a fixed compact interval because the internal
supports are uniformly bounded and \(r\le1\). Thus all positive
moments are uniformly bounded.

## 3. Local Hilbert localization and the factor one half

Consider a selected observer with \(\theta=Ka\bmod2\pi\in I\), and
the central branch point
\[
 v=\pm V_K(a)+r[B(\theta)+z/N],\qquad z\in\operatorname{supp}g.
\]
For its same mirror cluster, velocity scaling contributes
\(\tfrac12\log(1/r)\) to the logarithmic potential, because that
cluster has total mass \(1/2\). FQM's internal local calculation gives
an additional \(\tfrac12 f(N\theta)\log N\).
The interaction with the opposite cluster is bounded uniformly:
their separation is \(2V_K(a)+O(r)\), bounded above and away from zero
for all sufficiently large \(N\). Hence
\[
 L_\rho(v)
       =\tfrac12[\kappa+f(N\theta)]\log N+O(1).
\]
This explains why scaling contributes \(\kappa/2\), rather than
\(\kappa\), to the coefficient.

In the label neighborhood \(|c-a|<d/K\), \(V_K(c)=V_K(a)\) exactly.
Writing \(u=K(c-a)\), the local periodic Hilbert kernel satisfies
\[
 \frac1{2\pi}\cot((a-c)/2)\,dc
                =-\frac{du}{\pi u}+O(u/K^2)\,du.
\]
The same-cluster CDF is one half of the internal CDF evaluated at
fixed internal observer velocity \(B(\theta)+z/N\).
The opposite-cluster CDF is identically zero or identically one,
with its fixed factor \(1/2\), throughout this local neighborhood.
It therefore contributes no local principal-value logarithm.

FQM's explicit rescaling and bounded-periodic-primitive argument on
\(|u|<d\) now gives
\[
 (H_aF_\rho)_{\rm local}
                  =-\frac{\bar f}{2\pi}\log N+O(1).
\]
The remainder is uniform in the cell, \(K,N\), selected phase, and
bump coordinate \(z\). The kernel approximation error is uniformly
bounded (in fact \(O(K^{-2})\)); the small principal-value interval
is rescaled exactly as in FQM.

Outside \(|c-a|<d/K\), use \(0\le F_\rho\le1\). The absolute periodic
Hilbert kernel has integral at most \(C(1+\log K)\) on that region.
This step deliberately allows neighboring cells and both clusters;
it requires no cancellation among them. Combining the pieces gives
exactly
\[
 U_\rho(a,v)
 =\frac{\kappa+f(N\theta)-\bar f}{2\pi}\log N
                  +O(1+\log K).
\]
The bounded local errors and the explicit logarithmic nonlocal error
exhaust all parts of the real-label Hilbert transform.

## 4. A fixed amount of original posterior mass sees the negative value

On the selected low phases \(N\theta\bmod2\pi\in J\), \(f=f_{\min}\),
so the leading coefficient is \((\kappa-D)/(2\pi)<0\),
where \(D=\bar f-f_{\min}\).
Spatial repetition makes the selected label measure exactly
\[
 \int_0^{2\pi}\mathbf1_I(Ka)\mathbf1_J(NKa)\,da
 =\int_0^{2\pi}\mathbf1_I(\theta)\mathbf1_J(N\theta)\,d\theta
 =\frac{|I||J|}{2\pi}+O(1/N).
\]
The two central components have combined posterior mass \(f_{\min}\).
Integrating their whole bump supports therefore yields
\[
 \int da\,dv\,\rho_a^N(v)(U_\rho)_-(a,v)
 \ge c\log N-C\log K-C\longrightarrow\infty,
\]
with any fixed sufficiently small
\(c<f_{\min}(D-\kappa)|I||J|/(4\pi^2)\).
The \(O(1/N)\) label averaging error multiplied by \(\log N\) is
bounded. Since \(K\asymp\log N\), the Hilbert error is only
\(O(\log\log N)\) and cannot cancel the negative leading term.

## 5. Global small balls and the complete pair-log integral

Let \(\bar\rho^N\) be the global velocity probability marginal.
A sample can be represented as
\[
 V=S\,V_K(A)+rU,
\]
where \(A\) is uniform on the label circle, \(S\) is an independent
equiprobable sign, and the conditional internal variable \(U\) has
uniformly bounded support. Its dependence on \(A\) is immaterial.
Because \(V_K\) differs from the fixed triangular wave by \(C/K\),
the event \(|V-v|<\delta\) implies a triangular-wave sublevel event
of width at most \(\delta+Cr+C/K\).
Each monotone side of the triangular wave has a fixed nonzero slope,
so uniformly in \(v\),
\[
 \bar\rho^N((v-\delta,v+\delta))
       \le C(\delta+r+1/K)\le C(\delta+1/K)
\]
for large \(N\). The same bound is harmless when the displayed width
exceeds one, by enlarging \(C\).

Independently, the exact smooth row densities are bounded by \(CN/r\):
there are finitely many bumps of width \(r/N\) and bounded weights.
Averaging cannot increase this density bound. Hence for independent
global velocities \(V,W\),
\[
 \mathbb P(|V-W|<\delta)
       \le C\min(N\delta/r,\delta+1/K).
\]
This uses the conditional interval probability and then integrates
over the other sample; no independence of \(A\) and \(U\) is needed.

Set \(\delta_0=r/(NK)\). The exact layer-cake identity and the two
bounds give
\[
 \begin{split}
 G(\bar\rho^N)
 &=\int_0^1\mathbb P(|V-W|<\delta)\,\frac{d\delta}{\delta}\\
 &\le C\frac Nr\,\delta_0
       +C\int_{\delta_0}^1
                  (\delta+1/K)\frac{d\delta}{\delta}\\
 &\le C+C\frac{\log(NK/r)}K\le C.
 \end{split}
\]
The shortest-distance contribution is \(C/K\), not infinite. The
finite bump width cannot be replaced by atoms at staircase values;
the proof correctly retains it. The constants are uniform for
\(K\asymp\log N\), since
\(\log(NK/r)=(1+\kappa)\log N+\log K\).

## 6. Fractional-product shape estimate

The velocity transform is exactly
\[
 R_N(a,\xi)=\cos(\xi V_K(a))P_N(Ka,r\xi).
\]
Both factors have modulus at most one. The periodic
\(H^{1/2}\) seminorm has a positive difference-quotient representation
equivalent, with fixed constants, to
\(\sum_n|n||\widehat R_n|^2\).
For complex-valued factors bounded by one,
\[
 |f(a)g(a)-f(b)g(b)|^2
 \le2|f(a)-f(b)|^2+2|g(a)-g(b)|^2.
\]
Integrating this inequality gives the product estimate in TQG4
directly. No differentiability constants of the internal factor enter
this step.

For \(q(a)=\cos(\xi V_K(a))\), Fourier Cauchy--Schwarz gives
\[
 \sum_n|n||q_n|^2
     \le C\|q-\mathrm{constant}\|_2\|\partial_aq\|_2.
\]
The fixed bounds on \(V_K,V_K'\) imply
\(\|q-1\|_2+\|\partial_aq\|_2\le C|\xi|^2\) for \(|\xi|\le1\),
and \(\|q\|_2\le C\), \(\|\partial_aq\|_2\le C|\xi|\) otherwise.
Thus the first product contribution is bounded by \(C|\xi|^4\)
at low frequency and \(C|\xi|\) at high frequency.
Its integral against \(|\xi|^{-2-\sigma}\) is uniformly finite:
the exponents are \(2-\sigma\) at zero and \(-1-\sigma\) at infinity.

If \(P(\theta)=\sum_jP_je^{ij\theta}\), then \(P(Ka)\) has only
coefficients at \(n=Kj\). Therefore its squared \(H^{1/2}\) seminorm
is exactly \(K\sum_j|j||P_j|^2\).
After \(\eta=r\xi\), velocity integration multiplies this by
\(r^{1+\sigma}\). FQM established the full, unprojected bound
\[
 \sum_{j\ne0}|j|\int|P_{N,j}(\eta)|^2
                     |\eta|^{-2-\sigma}d\eta\le C_\sigma N.
\]
Consequently
\[
 D_\sigma(\rho^N)\le C+C K r^{1+\sigma}N\le C,
\]
because \(\kappa(1+\sigma)>1\) and \(K\asymp\log N\).
The quadrant multiplier is merely bounded above by two here;
no favorable-quadrant cancellation is needed for this upper bound.
The mirror-translation cost stays bounded although it prevents the
global velocity law from collapsing to zero.

## 7. Verdict and precise limit of the obstruction

All constants above are independent of \(N\). For fixed \(\sigma\)
and fixed initial profiles, the sequence has fixed row mass and
conditional mean, bounded \(M_2\), bounded \(G(\bar\rho^N)\), and
bounded \(D_\sigma(\rho^N)\), while
\(\int\rho^N(U_{\rm full})_-\to\infty\).
For any fixed \(\eta\) and finite \(C_\eta\), GPL4's displayed
right-hand side is bounded, so that interpolation estimate is false.
No source repair is required.

This conclusion is compatible with GPL1--3's positive global time
budget. That budget controls the global pair law over physical time;
the new example has bounded global pair-log already at each snapshot.
It does not identify a coefficient rule that preserves or repeatedly
recreates these snapshots for a useful duration. Its velocity centers
are genuinely spread out, so transport can move them on physical
scales unrelated to the small internal widths. Neither this proof nor
the global time budget settles that temporal issue. No counterexample
to the target kinetic regularity theorem follows.
