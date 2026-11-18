# Independent audit of DMC29 v1

18 November 2026. Frozen proof **44c754299ea1f3ecfe83ebd434d2c5b3496d600c**, intended path `notes/receiver_directed_mark_cancellation_and_cap_difference.md`. Verdict: **NO_GAP_FOUND** for the directed physical-mark current, the order-statistic cap difference on unsubtracted shells, and the explicitly restricted subtracted-shell example. The incoming coefficient after deletion is \(b_0-m-\kappa\), including at the actual receiving phase. Neither small unconditional failure mass nor positivity of \(b_0-m\) establishes a positive lower bound for it.

## Actual sender projection and directed first variation

Fix a common observed phase kernel at the instant of variation, an original physical mark \(w\) in axis \(d\), and \(z'=z+D_dw\). Under the true qth stop, the record measure for a jump that causes the qth failure is dominated by the full mark record on senders alive immediately before the jump. Predictable projection at \(w\), including any needed averaging over the new record, gives a nonnegative submeasure of \(b_0y_q\) after smoothing the sender. Denote it \(\kappa(z,w)y_q(z)\). Smoothing the **actual** postmark phase with the same translation kernel is exactly the translate from \(z\) to \(z'\) of this sender measure. These are identities of marked measures, up to their usual time/mark null sets. No ordinary one-block sample stands for the killed coordinate. The initial loss and continuous true failures are separate. Independent original paths and their diffuse positive-time threshold failures exclude a simultaneous positive failure in another coordinate at the relevant mark. Sender evenness cancels the original predictable linear compensation on symmetric finite annuli; on an unbounded exterior use the usual small-mark truncation, which avoids any assumption of an exterior velocity first moment.

For the actual alive dominant and rare generators, let \(a=a_0-m,\ b=b_0-m\) if an honest matched deterministic multiplier is subtracted at this mark. Set \(r=y_q/x,\ s=r(z')/r(z),\ A=xr^\theta\), with the stated positive densities. The two entropy gradients are \((1-\theta)r^\theta\) and \(\theta r^{\theta-1}\). Apply each directed generator to its own gradient and subtract \(\kappa y_q\) times the **second gradient at \(z'\)**. Dividing by \(A\) gives
\[
 (1-\theta)a(s^\theta-1)+\theta b(s^{\theta-1}-1)-\theta\kappa s^{\theta-1}
 = (1-\theta)a s^\theta+\theta(b-\kappa)s^{\theta-1}-[(1-\theta)a+\theta b].
\]
In particular the remaining sender term really involves \(b\), and the whole marked Euler factor is present. This is a component of a directed current; full time evolution would also use all other components of the actual comparison.

For \(a>0,\ b-\kappa>0,\ 0<\theta<1\), the two positive arrivals have weighted-geometric mean \(a^{1-\theta}(b-\kappa)^\theta\); equality in weighted AM–GM occurs at \(s=(b-\kappa)/a\). Factor the minimum as \(a^{1-\theta}b^\theta e^{-\theta\log[b/(b-\kappa)]}\) and use \(e^{-u}\ge1-u\). This gives (2), including the original nonnegative AM–GM contrast gap and the logarithmic deletion term. When \(b-\kappa=0\), the affinity minimum still exists as an infimum at \(s\downarrow0\), with value \(-[(1-\theta)a+\theta b]\). If the remaining rate is negative the positive-arrival minimization no longer applies.

For \(x\log(y_q/x)\), its pointwise gradients are \(\log r-1\) and \(1/r\). The directed expression divided by \(x\) is \(a\log s+(b-\kappa)/s-b\). Differentiation in \(s\) or the inequality \(v-1-\log v\ge0\) puts its minimum at \(s=(b-\kappa)/a\), with value \(a\log[(b-\kappa)/a]-(b-a)\). Equivalently the original contrast price is \(b-a-a\log(b/a)\ge0\), and the additional removal price is \(a\log[b/(b-\kappa)]\). At \(b-\kappa=0\) the logarithmic minimum is \(-\infty\). Convexity of \(-\log(1-u)\) gives the stated upper chord for \(0\le u=\kappa/b\le1-\rho\) with \(0<\rho<1\); the zero-loss endpoint follows by continuity. If separate arrival and removal gradient pairings are unbounded, their combined directed integrand should be evaluated first. The integrable lower bound below defines a valid lower estimate even if the positive part is infinite; a finite classical evolution identity would additionally need the respective finite pairings or a justified truncation procedure. DMC29 states bounds for specified mark components.

## Genuine neighboring-cap telescope and the exterior restriction

Use exactly the same sampled paths, original independent thresholds, time, common bit, and observer for every \(y_j\). A source with fewer than \(q-1\) previously failed slots belongs to \(y_{q-1}\). One jump in one physical block can add at most one failed slot. Thus every such sender remains in \(y_q\) after this mark, including when the new jump overshoots its own individual threshold. Integrate its original intensity, bounded below by \(\lambda\), on that subpopulation before smoothing. This proves
\[
 (b_0-\kappa)y_q\ \ge\ \lambda y_{q-1}
\]
at the observed **sender**; translating gives the corresponding genuine incoming measure. On a physical shell with \(m=0\), \(a,b\in[\lambda,\Lambda]\). Substitution in the logarithmic minimum gives explicitly
\[
 a\log[(b-\kappa)/a]-(b-a)
 \ \ge\ -\Lambda\log(\Lambda/\lambda)-(\Lambda-\lambda)
         -\Lambda\log(y_q/y_{q-1}).
\]
The last logarithm is nonnegative. Integrability of the adjacent ratios against the present \(x\), positivity of both involved subdensities, and finite shell intensity are the hypotheses needed in (4). If an adjacent cap has zero mass it cannot serve as the denominator.

Let the shell have phase-independent rate \(V\) and use the same \(x\) and observation across \(q=q_0+1,\ldots,Q\). Then \(\sum_q\int x\log(y_q/y_{q-1})=\int x\log(y_Q/y_{q_0})=L_Q-L_{q_0}\), giving (5) with \((Q-q_0)|x|\) in its constant part. The calculation is performed separately for each moving physical axis. If a physical radius cutoff is a function of the logarithmic **age**, the shell remains phase independent at each time. In particular \(|w|>L(h)h^{1/\sigma}\) has rate \(C_{d,\sigma}L(h)^{-\sigma}/h\), and at fixed physical time \(dT=dh\) converts this into the logarithmic-age integral. A cutoff depending on the sender phase is not covered by factoring out this scalar \(V\).

After a genuine common subtraction the only assured nested estimate for the original qth stop is
\[
 b_0-m-\kappa\ \ge\ \lambda y_{q-1}/y_q-m .
\]
The right side need not be positive. Treating a nonzero matched multiplier as zero merely because it is small on a far mark would not justify (4)–(5) for a complete matched observer. In the **different** escaped-cohort example, an eligible first qth fatal shell mark survives a genuinely independent coin with probability \(\rho\); all previously escaped members continue under the declared rule. Each physical sender consequently retains at least a \(\rho\) fraction of its physical incoming marks on this shell. Thus \(b_0-m-\kappa\ge\rho\lambda-m\ge\rho\lambda/2\) if \(m\le\rho\lambda/2\), with \(a=a_0-m>0\) as well. Added mass is at most \(\rho\) times the original shell-trigger mass if this is the only modification. This restores a positive incoming rate in (1)–(3) for the modified population; it gives no unverified neighboring-cap telescope for that population.

Matching inputs checked: OTR29 v2 **5780e52b21a7af809adce18deb7db5d09d29389e**, its review **d5190ba9f2d942112d2587b01f9521da192aff58**, and GSR29 v1 **81c7d911be2bb8988dfb172edb20c00a90ef39c9** with review **0ded25067d15bf6bcd7f96be89ca06c5ca7a0775**. Neither the finite-shell inequalities nor a bound on its total rate pays all smaller marks, continuous receipts, or a residual observer width derivative.
