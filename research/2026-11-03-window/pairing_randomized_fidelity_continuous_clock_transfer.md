# Randomized fidelity deaths give a continuous common chart and canonical colored transfer

Date: 3 November 2026. Author: /root/intrinsic_pairing.
The randomized threshold and exact PREweight death grouping were
suggested by /root.
Status: new complete auxiliary candidate; independent audit requested.

This extends MCT beyond its no-fidelity-death scope. Independently
randomizing each genuine one-particle fidelity threshold removes
deterministic positive-time atoms of its death measure. One common
finite ATOMLESS clock then works for the ordinary alive law and all
BCM broad-source mixtures. Both immutable-color RHF currents are
normal in that SAME uncolored chart, and their actual own-chart
limits agree. Every true death takes its POSTphase.

The negative recent-age source still cancels the surviving broad
arrival. No favorable EWR sign, colored-posterior chain rule, or
unrestricted target resolution is inferred.

## RFC1. Exact original experiment and a random threshold

Work in scalar position and velocity on a fixed horizon \([0,T]\).
Keep FSG/UCR's original full predictable increment-even stable rows,
the original continuous profile \(U_\alpha\), immutable initial
\(I\in\{0,1\}\), and
\[
 M_t=U_\alpha(t,X_t,V_t),\qquad
 E|M_T-I|\le C_T\alpha .
 \tag{RFC1}
\]
The same-time profile modulus is exactly FSG1. The original paths
are unchanged, velocity has no continuous martingale component and
zero symmetric-truncation drift, and the original bounded initial
phase scope is retained. The possible continuous martingale component
of \(M\) is harmless and is not excluded.

Independently enlarge the INITIAL history by a variable
\[
 R\sim\operatorname{Uniform}[K\alpha,2K\alpha],\qquad K\ge1.
\]
The original martingales, rows and source compensators are unchanged.
Define the genuine one-particle stop and alive flag
\[
 \tau=\inf\{t\ge0:|M_t-I|>R\},\qquad H_t=1_{\{t<\tau\}},
 \tag{RFC2}
\]
with \(\inf\varnothing=\infty\). A possible immediate exit at zero
is kept as an initial face. We do not replace \(\tau\) by \(T\);
therefore a formal terminal-time atom is not introduced.

Doob's inequality gives
\[
 P(\tau\le T)\le C_T/K.
 \tag{RFC3}
\]
As usual an immaterial equality convention can be included by a
limit of the positive threshold. Before death the actual fidelity
error is at most \(2K\alpha\). Thus FSG's deterministic clearance
holds with \(2K\) in place of \(K\), whenever
\(\alpha\le1/(8K)\). In particular there are \(a_K,\delta_K>0\)
such that EVERY opposite-color pair from these same individually
alive populations satisfies
\[
 |V-V'|\ge a_K\quad\hbox{if }|X-X'|\le\delta_K.
 \tag{RFC4}
\]
Independent copies include independent threshold variables. No
pair-dependent stopping rule is used.

The same construction applies to an error scale \(\Delta\) if the
actual stopping error and profile clearance hypotheses are written
with that scale. We use the inherited \(\alpha\) notation to avoid
introducing an unverified replacement of FSG's exact modulus.

## RFC2. The genuine positive-time death measure is atomless

At every fixed \(t>0\), the original velocity has no jump almost
surely: its jump compensator has a time density. Position and
the original profile are continuous, so \(M\) also has no jump at
that fixed \(t\), although it may have jumps at random times.

For one fixed original path put
\[
 A(t)=\sup_{0\le s\le t}|M_s-I|.
\]
It is nondecreasing and càdlàg. Except on the null event of a
fixed-time jump, \(A(t-)=A(t)\). If the strict-level first exit in
RFC2 equals \(t>0\), its level \(R\) belongs to the closed interval
\([A(t-),A(t)]\). This statement also allows continuous crossing
of an equality level. That interval has zero Lebesgue measure
when \(A\) is continuous at \(t\). Conditional on the ENTIRE
original path, the independent uniform threshold therefore gives
\[
                         P(\tau=t)=0,\qquad t>0.
 \tag{RFC5}
\]
For any nonnegative integrable random weight \(G\), even one
correlated with the path or threshold,
\(E[G1_{\{\tau=t\}}]=0\). Hence the time measure
\(E[G\delta_\tau;0<\tau<T]\) is atomless. Absolute continuity in
time is NOT asserted; a singular continuous part is permitted.

The randomness is material. A fixed threshold can be reached at a
deterministic time by continuous evolution with positive probability,
even though the velocity has no fixed-time jumps.

## RFC3. Stop the finite-clock broad cohort on the same actual history

Keep BCM's fixed genuine bounded-mark channel of rate \(\nu>0\).
Let \(N_T\) count all its actual events on the original horizon;
the channel and every actual future are unchanged by the threshold.
Use the seeded age and mixture weight
\[
 Z_\eta(t)=e^{-t/\eta}
       +\frac1{\nu\eta}\sum_{s\le t:\,\Delta N_s=1}
                              e^{-(t-s)/\eta},
 \qquad
 W_\eta(t)=1-\eta+\eta Z_\eta(t),\quad0<\eta\le\tfrac12 .
 \tag{RFC6}
\]
Define the killed populations
\[
 \mu^H_t=E[H_t\delta_{(X_t,V_t,I)}],\qquad
 \mu^H_{\eta,t}=E[H_tW_\eta(t)\delta_{(X_t,V_t,I)}],
 \qquad
 q^H_{\eta,t}=E[H_tZ_\eta(t)\delta_{(X_t,V_t,I)}].
 \tag{RFC7}
\]
These are positive weights on the SAME original paths. They are not
conservative changes of path law. At every deterministic time,
\[
 \mu^H_{\eta,t}=(1-\eta)\mu^H_t+\eta q^H_{\eta,t},
 \quad
 \|\mu^H_{\eta,t}-\mu^H_t\|_{\rm TV}\le2\eta,
 \quad
 \sup_tW_\eta(t)\le G:=1+N_T/\nu .
 \tag{RFC8}
\]
The TV bound uses \(E Z_\eta(t)=1\) before killing. The source count
has every finite moment, so \(G\) is integrable and has every finite
moment as well.

Here is the exact full PHASE source after grouping a possible
source-caused death correctly. Let
\[
 \begin{split}
 \mathcal A^H
   &=\nu^{-1}E\sum_{s<\tau:\,\Delta N_s=1}
                       \delta_{(s,X_s,V_s,I)},\\
 D_\eta^H&=dt\,q^H_{\eta,t},\\
 B_\eta^H
   &=E[W_\eta(\tau-)\,
                  \delta_{(\tau,X_\tau,V_\tau,I)};0<\tau<T],\\
 B_0^H&=E[\delta_{(\tau,X_\tau,V_\tau,I)};0<\tau<T].
 \end{split}
 \tag{RFC9}
\]
All displayed source and death phases are TRUE POSTphases. The
death WEIGHT in \(B_\eta^H\), however, is the actual PREweight.
The sources of the two killed phase equations are
\[
          Q_\eta^H=\mathcal A^H-D_\eta^H-B_\eta^H,
           \qquad Q_0^H=-B_0^H.
 \tag{RFC10}
\]

For clarity, apply the exact product rule to \(H_tW_\eta(t)f(Z_t)\).
The full original row is weighted by \(H_{t-}W_\eta(t-)\).
Its source jump initially contributes
\(\nu^{-1}H_{s-}f(Z_s)\Delta N_s\); its killing term is
\(-W_\eta(\tau)f(Z_\tau)\delta_\tau\). If a source causes death,
the newly born amount in these two terms cancels exactly. The
remaining source sum has \(s<\tau\), while the remaining death is
\(-W_\eta(\tau-)f(Z_\tau)\). This is RFC9--10. If death is caused by
a residual jump, the weight has no simultaneous age jump and the
same formula holds. Thus a newborn killed at its own birth is not
silently retained, and a pre-death velocity is never substituted
at the negative face.

The time projections satisfy
\[
 \mathcal A^H_t\le dt,\qquad D^H_{\eta,t}\le dt,\qquad
 B^H_{\eta,t}\le E[G\delta_\tau;0<\tau<T].
 \tag{RFC11}
\]
The first inequality follows by domination by the entire actual
finite source event measure, regardless of the mark-dependent
survival event. It does not insert future survival into a
compensator.

## RFC4. One finite continuous clock works for every age

Fix a physical buffer \(0<t_*<T_*<T\), with slightly enlarged compact
buffer still inside \((0,T)\). Define one finite measure
\[
 \beta(dt)=C\,dt+
                E[G\delta_\tau;0<\tau<T].
 \tag{RFC12}
\]
Use the sum over the two initial-color populations when they are
written separately. Its total mass is bounded by a constant depending
only on the fixed horizon and source rate; in particular it is
independent of \(\eta\). By RFC5 it has no time atoms on the buffer.
The clock
\[
             \mathsf A(t)=t+C_0\beta((t_{\rm ref},t])
 \tag{RFC13}
\]
is therefore continuous and strictly increasing. It need not be
absolutely continuous.

The full generators of \(\arctan\) and compact smooth velocity
entropies are uniformly bounded by the original upper row.
Together with RFC11 and phase mass at most one, this proves MC2's
cumulative-source domination by the SAME \(\beta\) for
\(\mu^H,\mu^H_\eta\), and for their color source pieces. Exact
cumulative balances follow from the original bounded spatial
primitive product identities, including the true killing terms.

For each fixed \(\eta\), the killed CDFs are jointly continuous:
\(P(\tau=t)=0\), there is no fixed original or source velocity jump,
and the fixed-age weight has an integrable supremum. The ordinary
PTC bound makes \(X_t\) atomless at every positive deterministic
time. Weighted killed marginals are dominated by that original
marginal, so bounded convergence proves the joint CDF assertion.
The same argument applies to \(\eta=0\), each immutable color,
and each bounded velocity entropy.

Consequently
\[
 S_\eta(t,x)=
 \bigl(\mathsf A(t)-C_{\psi,\eta}^H(t,x),
                    \ x+F_\eta^H(t,x)\bigr)
 \tag{RFC14}
\]
is the actual continuous forward homeomorphism on the retained
buffer, with MC's uniformly Lipschitz inverse \(G_\eta\).
There is no completed multiple fiber over a retained interior
point. The proof is exactly MCT3's locally uniform forward
convergence and inverse identity, and does not require a time
density for \(\beta\).

The common clock and RFC8 give
\[
 \|S_\eta-S_0\|_\infty\le C\eta,\qquad
 \|G_\eta-G_0\|_\infty\le C\eta
 \tag{RFC15}
\]
on retained compact chart regions. Compact velocity entropy
potentials \(c_{f,\eta}\) have MC's uniform Lipschitz bound and
\(\|c_{f,\eta}-c_{f,0}\|_\infty\le C_f\eta\).

This is a statement for EACH FIXED original profile and \(K\).
The atomless measures can develop atoms along a varying sharp-profile
sequence; no uniform modulus of clock continuity in \(\alpha\) is
claimed.

## RFC5. Both colored RHF currents are normal in this uncolored chart

There is no velocity killing. The monotone pair clock of the
original full rows has BCI15--16's uniform exponential moments.
The opposite-color linear tube clock of the genuinely alive paths
has UCR7's uniform exponential moments, by RFC4 and the full-row
conditional restart argument. Random threshold information was
revealed independently at the initial time and does not change that
argument; alternatively the random alive interval is dominated by
the deterministic \(2K\alpha\) fidelity-alive interval.

For the BCM weighted populations, both pair weights are bounded
pathwise by \(GG'\). Therefore Cauchy--Schwarz gives, for either
nonnegative clock \(A_e\),
\[
 E[GG' A_e]\le
       (E[G^2(G')^2])^{1/2}(E A_e^2)^{1/2}\le C_K .
 \tag{RFC16}
\]
No independence between a clock and its count weight is assumed.
The two original paths are independent, and the Poisson-count
moments and the clock moments suffice. Thus the exact ICC5
original-threshold pair bound is uniform for both immutable colors,
all \(\eta\), and all sufficiently small spatial observations.

The clock is now only continuous, so \(a_e\) and \(G_{1,e}\) need
NOT be bounded after time observation. The single terms are instead
paid by the MC determinant, pointwise:
\[
 \frac{a_e\rho_{i,<r}}{J_e}\le C,\qquad
 \frac{|G_{1,e}|\rho_{i,<r}}{J_e}\le C,\qquad
 \frac{|j_{i,<r}|}{J_e}\le C .
 \tag{RFC17}
\]
Indeed \(\rho_i\le\rho\),
\(|j_i|\le\rho_i+(4/\pi)P_{\psi,i}\),
\(P_{\psi,i}\le P_\psi\), and
\(J_e\ge a_e+(a_e/2)\rho+P_\psi+\mathrm{COV}\), with
\(|G_{1,e}|\le C a_e\).
The positive vertical flux satisfies the same chart bound after
threshold integration. These bounded chart densities integrate
over a common bounded chart compact.

The pair terms are integrated in physical coordinates as in ICC,
using RFC16. Common time observation is removed after fixing
spatial width, locally by compact exhaustion. Source-clock terms
are controlled by RFC17 rather than by an unjustified cross-time
count estimate.

Every true source and physical/threshold cutoff face has finite
boundary mass. Normal-current compactness and inverse-map homotopy
therefore construct BOTH colored linear RHF lifts in the SAME
uncolored chart:
\[
 (G_\eta,\operatorname{Id}_r)_\#
       \widehat T_{\eta,i,L}=T_{\eta,i,L},\qquad i=0,1.
 \tag{RFC18}
\]
The whole lift is their sum by linearity and uniqueness. MCT's
injective Lipschitz pushback lemma makes each lift canonical on
the retained compact. This proves the normality premise that ICC
left conditional, for this genuine randomized-fidelity family.

## RFC6. Exact death convergence and surviving arrival cancellation

The stop \(\tau\) is defined from the original profile and threshold
and is independent of \(\eta\). Since the finite source count is
finite pathwise,
\[
 \eta Z_\eta(\tau-)
  =\eta e^{-\tau/\eta}
       +\nu^{-1}\sum_{s<\tau:\,\Delta N_s=1}
                          e^{-(\tau-s)/\eta}
                  \longrightarrow0
 \tag{RFC19}
\]
on \(0<\tau<T\). This remains true when \(\tau\) itself is a source
time, because the sum is strictly PRE. It is dominated by
\(\eta+N_T/\nu\). Thus
\[
             \|B_\eta^H-B_0^H\|_{\rm TV}
        \le E[|W_\eta(\tau-)-1|;0<\tau<T]\longrightarrow0 .
 \tag{RFC20}
\]
The true POSTphase is identical on both sides. This strong
convergence is more precise than merely bounding the weighted
death clock. The ordinary death mass is \(O(1/K)\).
At fixed positive \(\eta\), the crude uniform weighted bound from
RFC8 is only \(C/\sqrt K\) by Cauchy--Schwarz; no \(O(1/K)\)
weighted claim is inferred without an additional argument.
RFC20 recovers the ordinary mass as \(\eta\to0\) at fixed profile
and \(K\).

For a bounded continuous phase/time/color test \(F\), a surviving
source at \(s<\tau\) contributes to \(D_\eta^H(F)\)
\[
 \frac1\nu\int_0^{(\tau\wedge T)-s}
       \eta^{-1}e^{-u/\eta}
       F(s+u,X_{s+u},V_{s+u},I)\,du .
\]
Its limit is \(F(s,X_s,V_s,I)/\nu\) by TRUE POST right continuity
and the strictly positive interval \(\tau-s\). A source at
\(s=\tau\) contributes zero. The seed has integrated mass at most
\(\eta\), and the source contributions are dominated by
\(\|F\|_\infty N_T/\nu\). Consequently
\[
                       D_\eta^H\rightharpoonup\mathcal A^H .
 \tag{RFC21}
\]
The exact weak source limit in RFC10 is therefore \(-B_0^H\).
No arrival or death has been deleted.

## RFC7. Canonical colored own-chart transfer with every face retained

The physical marked-current identity is
\[
 T_{\eta,i,L}=(1-\eta)T_{0,i,L}+\eta T_{q_\eta^H,i,L}.
\]
The killed positive components are dominated by BCM's un-killed
weighted law. Its uniform local \(q>1\) moment therefore pays the
same local flux interpolation as MCT10. The time and original-row
vertical differences have mass \(O(\eta)\), and
\[
             \|T_{\eta,i,L}-T_{0,i,L}\|_{\rm TV}
                         \le C\eta^{1-1/q}
 \tag{RFC22}
\]
on each retained physical/threshold compact. All source boundary
variations are uniformly bounded by RFC11--12.

Combine RFC15, RFC18 and normal compactness. Every subsequential
limit pushes back to \(T_{0,i,L}\), and its support lies on the
actual \(S_0\) image. Injective Lipschitz pushback uniqueness gives
\[
                \widehat T_{\eta,i,L}
                    \rightharpoonup\widehat T_{0,i,L},
                         \qquad i=0,1 .
 \tag{RFC23}
\]
Both source signs in RFC21 have the SAME chart limit
\((S_0,\operatorname{Id}_r)_\#
[\mathcal A^H(v<r)\,dr]\), while RFC20 gives the ordinary true
fidelity-death chart face. To justify threshold testing, first
integrate a continuous test in \(r\): its integral from \(v\) to
the threshold upper face is bounded and continuous in the true
velocity. The preceding actual-path dominated convergence applies
directly. Uniform convergence of \(S_\eta\) and continuity of
\(S_0\) pass these faces without a new source representative.

For every fixed compact smooth velocity entropy, its uniformly
Lipschitz own-chart potential passes the whole work
\[
 \operatorname{div}(c_{f,\eta}\widehat T_{\eta,i,L})
       -c_{f,\eta}\operatorname{div}\widehat T_{\eta,i,L}
 \ \rightharpoonup\
 \operatorname{div}(c_{f,0}\widehat T_{0,i,L})
       -c_{f,0}\operatorname{div}\widehat T_{0,i,L}.
 \tag{RFC24}
\]
These are uniformly bounded measures. For the FIXED original
continuous \(U_\alpha\), the same complete product identity
converges distributionally, by uniform continuity on the retained
compact. No derivative of \(U_\alpha\), no uniform sharp-family
modulus at this step, and no discarded source face is used.

## RFC8. What this resolves and what remains

The following interface is now paid: genuine small-probability
individual fidelity deaths, full stable tails, both immutable
linear colors, one common uncolored chart, and coherent BCM
own-chart transfer can coexist without atom-completion ambiguity
for each fixed original profile. Randomization changes only the
choice of a lawful one-particle stopping threshold.

The following remain unpaid:

- The finite broad arrival still has its equal limiting recent-age
  death in RFC21. Its connector cannot be retained alone.
- Colored cumulative potentials need not be uniformly Lipschitz.
  Normality of two linear color currents does not supply an
  arbitrary nonlinear posterior product or its trace.
- RFC24 is original-threshold RHF work. The EWR copied information
  current retains its different regression velocity and all four
  copy/physical faces. No equality of these currents has been
  proved merely from matching immutable labels.
- The \(\eta\to0\) transfer is at fixed profile and \(K\).
  A later \(\alpha\to0\) chart limit may again need its legitimate
  common completion; atomlessness is not uniform in that limit.
- Ordinary macroscopic pressure and its signed source-sensitive
  work remain. The construction does not prove their vanishing
  or establish the unrestricted Hölder theorem.

## Exact sources read

- FSG, `../2026-11-02-evening/trace_individual_fidelity_stops_cross_current.md`,
  `945d82144d96b02ee4b5684f609d5de56c9c48b5`.
- UCR, `../2026-11-02-evening/root_uniform_crossing_restart_without_velocity_stop.md`,
  `ef151b6dc274e24aa4acc1c7bd1acc4ced13b291`.
- BCI, `../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md`,
  `6df7a4e034721f2202fc7cced87ae58b2c8909b8`.
- MC, `../2026-11-02-evening/root_measure_clock_bounded_moment_chart.md`,
  `ca74c551d2bc91ec3c3e46a48b05ecfc784914e8`.
- BCM, `alternative_finite_clock_broad_cohort_mixture.md`,
  `207d3b3f9874271190e66aa64703f9c5b06465f9`.
- MCT, `pairing_finite_clock_mixture_chart_transfer.md`,
  `cbfe557ea3e55d2d4292d04f6a526e060bfdd828`.
- ICC, `pairing_immutable_color_common_chart_criterion.md`,
  `8cd844bd971787d86a170347d1244c75a13bbc07`.
