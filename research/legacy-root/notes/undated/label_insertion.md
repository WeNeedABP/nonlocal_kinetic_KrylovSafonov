# Actual-law comparison after a finite-rate inserted velocity jump

**Status: self-checked conditional path-measure lemma.** The assumed
strong Markov jump evolution is not constructed here for every target
kernel. The comparison retains its actual evolution after the inserted
jump, rather than replacing the future by a free transport path. It is
not yet a kinetic observability estimate.

## LI1 — Exact weighted-path representation

Let \(Z_t=(X_t,V_t)\), \(0\le t\le T\), be a nonexplosive strong
Markov process with \(dX_t=V_tdt\) and velocity jump compensator
\(K(t,Z_{t-},w)\,dw\,dt\). Fix a nonnegative measurable insertion
density \(g(t,z,w)\) satisfying
\[
\int g(t,z,w)dw\le q,\qquad 0\le g(t,z,w)\le A K(t,z,w)
\tag{LI1.1}
\]
for finite constants \(q,A\). Define \(g/K=0\) on \(K=0\).
The original law on paths is \(\mathbb P\), and its initial law is
arbitrary. Define an unnormalized measure \(\mathbb I\) on paths by:
integrate over \(s\in[0,T]\); run the original law until time \(s\);
insert a velocity increment \(w\), with weight
\(g(s,Z_s,w)dw\); then run the original transition law from
\(Z_s+(0,w)\) until \(T\). The designated time \(s\) is integrated
against Lebesgue measure; it is not a prescribed path hitting time.

For every bounded nonnegative measurable path functional \(F\),
\[
\mathbb I(F)=\mathbb E[W_TF],\qquad
W_T=\sum_{0<s\le T}
 \frac{g(s,Z_{s-},\Delta V_s)}{K(s,Z_{s-},\Delta V_s)}.
\tag{LI1.2}
\]
Indeed, condition each summand on its pre-jump history and its jump
increment. By the strong Markov property, the conditional future is
the original transition law from the post-jump point. The compensator
formula then replaces the weighted jump sum by exactly the defining
\(ds\,g(s,z,w)dw\) integral. One may first restrict to jump annuli
and bounded functionals, and pass to the full sum by monotone
convergence. The finite expected sum below ensures no infinite-mass
subtraction occurs.

In particular \(\mathbb I\ll\mathbb P\), and
\[
\mathbb E W_t\le qt,\qquad
\mathbb E W_T^2\le AqT+(qT)^2.
\tag{LI1.3}
\]
To check the second bound, write \(a=g/K\). The jump-square identity
for the increasing pure-jump process \(W\), followed by its
compensator formula, gives
\[
\mathbb EW_T^2
=\mathbb E\int_0^T\int
 [2W_{s-}a+a^2]K\,dw\,ds
\le2q\int_0^T\mathbb EW_sds+AqT.
\]
Localization followed by monotone convergence justifies this identity
before square integrability is known. The first-moment bound completes
the proof. If \(\int g(t,z,w)dw=q\) everywhere, then
\(\mathbb I(1)=qT\); the normalized inserted law has density
\(W_T/(qT)\) and its squared \(L^2(\mathbb P)\) norm is at most
\(1+A/(qT)\).

## LI2 — Transfer of small posterior loss to the inserted paths

Let \(Q_0=b_0P_0\), with a Borel label \(0\le b_0\le1\), and
propagate \(P_0,Q_0\) by the same original transition law. Put
\(b_t=dQ_t/dP_t\). RV1's conditional expectation identity gives
\[
D_T=\int b_0^2dP_0-\int b_T^2dP_T
=\mathbb E|b_0(Z_0)-b_T(Z_T)|^2.
\]
Since the squared error lies in \([0,1]\), (LI1.2),
Cauchy–Schwarz and (LI1.3) imply
\[
\mathbb I\bigl(|b_0(Z_0)-b_T(Z_T)|^2\bigr)
\le\sqrt{\bigl(AqT+(qT)^2\bigr)D_T}.
\tag{LI2.1}
\]
If the insertion measure has mass \(m>0\), divide the right side by
\(m\) to obtain its normalized prediction-error bound. No original
Lebesgue density or infinitesimal dissipation chain rule is used.
If the separate full-rate identity is justified, one can additionally
write \(D_T=\int_0^T\mathcal E_tdt\).

There is no off-support label ambiguity in (LI2.1): the inserted path
law is absolutely continuous with respect to the original path law,
so its terminal law charges no \(P_T\)-null set. All labels in the
formula are the original initial and terminal labels, not new
posteriors defined by the modified experiment.

For kernels with the stated stable lower bound, a bounded compactly
supported increment density can satisfy (LI1.1) uniformly. A reset to
a bounded target velocity distribution also satisfies it on bounded
base-velocity regions; multiplying by the indicator of that region
gives the unnormalized version of the lemma. The constants then
depend on that radius, the chosen reset density and \(\lambda\).

## Exact remaining limitation

The future after insertion uses the full original state-dependent
kernel. It cannot be replaced by deterministic free flight, and the
resulting spatial law has not been proved to have a density or a
uniform overlap with a second initial law. An insertion imposed at
the exact time two positions meet is not covered: that random time
need not be absolutely continuous with respect to the \(ds\)
selection in LI1. The lemma therefore supplies an actual-law
comparison for finite-rate perturbations, but leaves the macroscopic
spatial-label mixing step unresolved.
