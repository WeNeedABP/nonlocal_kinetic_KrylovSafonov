# Independent audit of HMC30's new occupation and selector interfaces

**18 November 2026. Source audited:** \`184e39a61669320a86be09b4da6d97b60743d16f\`,
\`notes/scalar_radial_profile_occupation_and_holder_bridge.md\`.

**Verdict: NO_GAP_FOUND in the new deterministic-profile occupation
extension, explicit evolution, projected-occupation estimate, and
class-preserving selector.** The source's final Hölder deduction uses
the separately audited inherited CB2–CB7/NB2 growth and tail bridge;
that dependency is being reviewed independently by /root/communication.
This review does not replace those arguments by an automatic
occupation-to-Hölder assertion.

I previously reconstructed the full HAO proof; that audit is frozen at
\`a526d5f015ca033bc5e0982604ee6aec52f1a927\`.

## 1. The deterministic radial mask preserves the exact feature

At fixed physical time and observation amplitude, write \(p\) for the
Gaussian-smoothed actual law and \(q_\omega\) for the convolution of its
actual angular coefficient measure. Then
\(A_\omega=q_\omega/p\in[\lambda,\Lambda]\).
For the physical mark \(r\omega\), determinism and phase independence
of the mask give the exact convolved coefficient
\[
 \lambda p+b(t,r,\omega)(q_\omega-\lambda p).
\]
Its endpoint row difference is therefore
\[
 b(t,r,\omega)[A_\omega(y')-A_\omega(y)].
\]
The square is bounded by the same unmasked feature difference.

Applying HAO's endpoint inequality to the ACTUAL masked row retains
the lower ellipticity constant and hence the full isotropic coercive
energy. Only the nonnegative debit is enlarged. The enlarged debit
is exactly the one-feature angular quantity for which HAO proved
the full Gaussian bridge, radial subordination, amplitude cascade,
and fixed-physical-time age telescope. There is no subordination
identity for the masked kernel being assumed.

This establishes the occupation estimate uniformly over every
deterministic measurable \(0\le b\le1\), including its time and
angular dependence. If the mask depended on the random history or
sending phase, the displayed factorization would fail; HMC correctly
excludes that case.

## 2. Finite interlacing is an exact actual-law construction

After restoring \(\lambda\) below \(\eta\), use the additive symmetric
small-jump Lévy process with intensity
\(\lambda 1_{\{|w|<\eta\}}\nu(dw)\). Proposals outside that ball have
finite rate \(\Lambda\nu(|w|\ge\eta)\). Acceptance at the genuine
prestate with probability \(q_\eta/\Lambda\) produces exactly the
desired outside-ball compensator.

On every finite interval there are finitely many proposals. Recursive
composition with the additive small-jump process defines the
time-inhomogeneous Markov family for Borel state/time dependence.
The same construction at stopping times yields the strong Markov
property needed for the comparison argument. No uniqueness of a
limiting measurable-kernel martingale problem is invoked.

Finite annular compensation drifts vanish by increment evenness.
The construction remains valid at sigma one and for sigma below one:
the uncompensated large jumps have finite count, and the conventional
small-jump compensation agrees with the symmetric integral on every
finite annulus. Velocity is càdlàg on finite time intervals, and
\(X=\int V\) is consequently well defined and nonexplosive.

Replacing a general profile by \(b1_{\{r\ge\eta\}}\) leaves the
occupation constant unchanged. Reversing deterministic time arguments
for a backward comparison does not reverse any sample path.

## 3. The projected-occupation exponent and restarting

Before exit from the normalized velocity ball \(U\), the true
occupation of a time-position set \(B\) is dominated by unrestricted
occupation of \(B\times U\) under that SAME law. Hölder and HAO give
\[
 E\int_0^{\theta\wedge\tau}1_B(t,X_t)\,dt
 \le C\theta^{[1-D(\gamma-1)]/\gamma}
             (|U||B|)^{(\gamma-1)/\gamma}.
\]
The exponent of theta is positive because HAO chooses
\(D(\gamma-1)<1\). Hence theta at most one can be dropped in the
upper bound, and the trivial horizon bound supplies
\(\min(1,C_0|B|^{(\gamma-1)/\gamma})\).

The estimate is uniform in the starting point and approximation
radius. Conditional restarts use the explicitly constructed Markov
family. Translation, kinetic scaling, and Galilean changes transform
the mask into another deterministic time/radius/angular function;
they introduce no hidden phase dependence. Backward kinetic
orientation can be handled by the corresponding deterministic
coordinate and time changes.

## 4. Angular minimization and approximation preserve the class

The polar normalization in HMC(6) is correct:
\[
 L_aG=\int_{\mathbb S^{d-1}}a(\omega)
       \left[\frac12\int_0^\infty
                       \delta_{r\omega}^2G\,r^{-1-\sigma}dr\right]
                                                        d\omega.
\]
For homogeneous angular rows, minimization chooses lambda when the
entire radial integral is nonnegative and Lambda otherwise.
The direction integral is even under \(\omega\mapsto-\omega\).
It is jointly measurable by the absolute small-increment and tail
bounds in the declared classical domain.

For a deterministic mask, the same statement applies to the radial
integral with that mask inserted. The constant baseline remains
\(\lambda L_1G\), while only the coefficient of the masked integral
is minimized. This is the exact infimum over the stated class;
it is not the unrestricted mark-by-mark Pucci infimum.

Restoring lambda below eta changes the tested generator by at most
\[
 C(\Lambda-\lambda)\|D_v^2G\|_{L^\infty(K')}
                         \eta^{2-\sigma},
\]
uniformly on the comparison compact. Under the more general classical
domain it is the corresponding uniform absolute small-increment
integral. The same selected angular feature and the truncated
deterministic mask therefore produce a genuine explicitly
constructible comparison law. The vanishing correction to the
supersolution is taken for each fixed classical solution, so its
solution-dependent Hessian does not become a structural Hölder
constant.

## 5. The time-measurable selector repair is valid

For each fixed time, boundedness of the deterministic mask, the
uniform paired small-mark bound, and the receiving-tail bound give
continuity of the minimized generator in the phase variables.
Joint continuity in time is not needed and is not asserted when
the mask is merely measurable in time.

Fubini first supplies the comparison inequality for almost every
phase point at almost every fixed time. Phase continuity of that
minimized generator and of the classical kinetic derivative extends
it to every comparison phase point at each such time. Consequently
the remaining exceptional set is one deterministic null set of
times. Every stopped Dynkin integral charges that set zero,
independently of the law of the phase process.

This avoids using a statewise exceptional set that a singular phase
law might charge. It also avoids asserting pointwise continuity
of the original merely measurable coefficient.

## 6. Conclusion and scope

The new ingredients establish the exact uniform PO premise and
constructible, class-preserving supersolution laws required by the
inherited conditional bridge. Combined with that separately reviewed
CB2–CB7/NB2 proof, they support the restricted interior Hölder
conclusion with constants uniform in the deterministic profile.

The row class is
\[
 q(t,x,v,r\omega)
 =\lambda+b(t,r,\omega)[a(t,x,v,\omega)-\lambda].
\]
A phase-dependent radial mask, or an independent feature at every
radius, is not included. In particular the unrestricted folded
research selector is not made homogeneous by this argument.
The full repository target remains outside the proved class.
