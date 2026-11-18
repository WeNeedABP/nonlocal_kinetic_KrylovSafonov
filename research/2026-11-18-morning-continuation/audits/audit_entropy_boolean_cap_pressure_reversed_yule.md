# Independent audit of Boolean cap pressure and its reversed birth comparison

**Frozen item.** BQP29 v1, receiver_boolean_cap_pressure_and_reversed_yule.md, Git blob `8075654bed8ba5f61094f30bfb1313e0491a8649`. Reconstructed from EUG29 v1 c6b6dfa7a173269a5457365964d05a5a62ed26dc, independent audit 19b5b276028f9a0e5e6c617805fac6cec3aade7c, and SNC29 v1 2e5129acf719076be7fdfc176b08223a96e9a9eb.

**Verdict.** NO_GAP_FOUND in (1)–(5) for actual independent Boolean-status blocks under the fixed original color. The finite-state comparison runs from the fine face to the coarse face. Its entire endpoint mixture also equals one explicit fine experiment with independently thinned failures, as proved below.

### Marking configurations and bounding the pressure

At a fixed color and output the conditional product law has independent successes with probabilities \(s_b=S_b/P_b\). Let \(\pi_j=\Pr(N=j)\), \(F=\Pr(N<q)\), \(P=\prod_bP_b\), and write \(\delta=Y_{q+1}/Y_q-1\). Mark a distinguished success among configurations with \(q-1\) failures. Each such configuration is counted \(k-q+1\) times, giving \(W_q=(k-q+1)\pi_{q-1}/F\). Changing the distinguished slot to a failure changes its odds by \((1-s_b)/s_b\) while leaving the other slots unchanged. Summing over \(b\) now marks one of \(q\) failures in each exact \(q\) configuration. Consequently \(\sum_b w_b(s_b^{-1}-1)=q\pi_q/F=q\delta\). This uses the Boolean failure of a slot; multiple actual future marks in that slot produce a single failure.

Concavity of the logarithm with the actual weights \(w_b/W_q\), followed by \(\log(1+x)\le x\), proves (2). Zero boundary weight is handled by its zero limit. For (3), on a configuration \(c\) the sum of the costs \(-\log s_b\) on its successes is bounded by \(-\log\Pr(c)\), since the omitted failure costs \(-\log(1-s_b)\) are nonnegative. Restricting successes to the exact boundary and averaging conditionally on \(N<q\) only decreases this bound. The conditional expectation of \(-\log\Pr(c)\) is the entropy of the conditional configuration plus \(\log(1/F)\). The entropy is at most \(k\log 2\), yielding (3).

The small pivotal-probability observation can be made quantitative. Set \(t=\pi_{q-1}/F<1\). Poisson-binomial masses are log-concave; this follows by adjoining one independent Bernoulli at a time and expanding the adjacent log-concavity inequality for \(a\pi_j+b\pi_{j-1}\). Thus if \(r=\pi_q/\pi_{q-1}>1\), the earlier masses satisfy \(\pi_{q-1-l}\le\pi_{q-1}r^{-l}\), whence \(t\ge1-1/r\). For \(r\le1\) the same upper bound \(r\le1/(1-t)\) is automatic. Therefore \(\delta\le t/(1-t)\) and (2) bounds the pressure by \(q\,t/(1-t)\). For a growing tuple this is a statement with the displayed dependence on \(q\). At \(q=1\), \(t=1\) as expected.

### Time sign and chain

In EUG (10), the ordinary part of each block and its critical \(D_{-b}S_b\) piece sum to \(Y_q\). The positive-clock low-order costs are bounded by \(kA(h)Y_q/h\) and the actual pressure by \(Cq(Y_{q+1}-Y_q)/h\). This gives (4). The full state \(P=Y_{k+1}\) has the ordinary conservative inequality and requires only the common scalar bound. Put \(\tau=\log(h/h_f)\). Since \(t=T-h\), increasing \(\tau\) multiplies the original time derivative by \(-h\), so the vector is a subsolution in the increasing reverse variable. Remove the positive scalar factor \(\exp(k\int_0^\tau A(h_fe^u)du)\); the remaining upper inequality has generator \(Lf(j)=Cj(f(j+1)-f(j))\) with \(k+1\) absorbing. Its finite-state semigroup is entrywise nonnegative. Testing the canonical time-measure version against this semigroup gives (5) at each fixed output. Starting at one, the uncapped pure-birth law has masses \(p(1-p)^{j-1}\) with \(p=e^{-C\tau}\), and the capped chain is its minimum with \(k+1\). This proves the tail formula through threshold \(k\).

### An exact single fine experiment for the entire mixture

Start now at any cap \(q\) with \(1\le q\le k\) and write \(p=(h_f/H)^C\). The uncapped birth process at \(\tau=\log(H/h_f)\) started from \(q\) is a sum of \(q\) independent copies started from one, since the rates are linear in the population. Hence its law is negative binomial: it equals the number of independent Bernoulli-\(p\) trials needed for \(q\) successes. For every possible actual fine failure count \(0\le n\le k\), capping the chain at \(k+1\) preserves
\[
 \Pr_q(J_\tau>n)=\Pr\{\operatorname{Bin}(n,p)<q\}.
\]
The mixture in (5) can therefore be evaluated by independently retaining each actual Boolean failure with probability \(p\), and testing whether fewer than \(q\) retained failures remain. Conditional on the output the resulting independent apparent-success probabilities are \(1-p(1-s_b)\). Thus \(\mathbb E_qY_{J_\tau}\) is one ordinary cap for these probabilities. In particular, at initial cap one it is exactly
\[
 \prod_b\big[(1-p)P_b+pS_b\big].
\]
This rearrangement is a linear identity of single-color subdensities and requires no concavity comparison for a two-color mixture.

It also gives a direct endpoint test. Use the same one-block decoder for all caps and a majority rule with amplifier \(\ell=k-q+1-\lfloor k/2\rfloor>0\). Suppose a true good source has one-block erroneous output mass at most \(p_{\rm unc}\) for the uncounted no-mark component, and at most \(p_{\rm full}\) for the ordinary full output. The native submartingale bound gives \(P(u=0)\le a_0\). The joint wrong mass of an actual success is at most \(p_{\rm unc}+a_0e^{-B}\); the unconditional one-block wrong mass is at most \(p_{\rm full}+a_0\). In the thinned law the corresponding apparent-success and wrong mass is therefore at most
\[
 p(p_{\rm unc}+a_0e^{-B})+(1-p)(p_{\rm full}+a_0).
\]
The true product structure before selection gives the \(\ell\)-th power of this bound times \(\binom{k}{\ell}\) for the wrong selected majority. Integrating each color's pointwise (5) on this fixed decoder's wrong-decision set then bounds the coarse overlap by the sum of the two resulting errors times its scalar factor, with the actual priors carried outside for each color. This uses every terminal cap including the full state. For long logarithmic ages \(p\) becomes small and the ordinary error component persists. The cutoff, actual coarse anchor supply, logarithmic cost and fine support parameters are still required for an unrestricted Hölder conclusion.
