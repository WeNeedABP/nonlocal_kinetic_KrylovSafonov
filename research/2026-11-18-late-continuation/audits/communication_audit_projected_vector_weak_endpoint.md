# Independent audit of the projected vector weak-endpoint counterexample

**KWC31 audit, 18 November 2026.** Reviewer:
\`/root/communication\`. Frozen candidate:
\`notes/alternative_projected_vector_weak_endpoint_counterexample.md\`,
blob \`3bb57be01bfb16048926639263453e406d6a7121\`.

**Verdict: NO_GAP_FOUND.** I reconstructed the exact causal multiplier,
its uniform bound and resonant limit, the real-space cutoff passage,
and the lacunary weak-\((1,1)\) lower bound. The counterexample applies
to the displayed vector source class with one common positive input.
It does not construct an actual occupation law, and it does not
disprove a source-sensitive estimate using the actual forward equation.

## 1. The exact multiplier and its uniform bound

The full forward kinetic Fourier formula shifts the source velocity
frequency from \(\eta\) to \(\eta+s\xi\). Substituting
\[
 \widehat F(t-s,\xi,\eta+s\xi)
  =1_{[0,H]}(t-s)\,
    \widehat{\chi\cos(n_j\cdot)}(\xi)\,
    \widehat g(\delta(\eta+s\xi))
\]
and integrating the physical shell \(w=b/M\) gives KWC7.
For \(1\le t\le2<H=3\), the source time indicator leaves exactly
\(0\le s\le t\), so the calculation retains the true causal lag.

The bound \(|\widehat g|\le1\) uses the positive probability source.
For \(N=|\xi|\ge1\), put \(h=N^{1/(1+\sigma)}\) and
\(s=h^{-\sigma}\tau\). Uniformly in \(\eta\), the integrated
stable symbol is bounded below by \(c\tau^{1+\sigma}\).
The cosine difference is at most the sum of
\(C\min((h\tau/M)^2,1)\) and \(C\eta^2/M^2\).
Its absolute lag integral is therefore bounded by
\[
 C M^\sigma h^{-\sigma}
        [\min((h/M)^2,1)+\eta^2M^{-2}].
\]
The first term is bounded by a constant both for \(h\le M\) and
\(h\ge M\), since \(0<\sigma<2\). The second is at most \(C\eta^2\).
The Schwartz tail of \(\widehat\psi\) is integrable with this weight.
For \(|\xi|\le1\), the finite upper lag gives the direct
\(C M^{\sigma-2}(|\eta|+H)^2\) bound. This proves KWC8 uniformly,
without a norm of the narrow density \(g_\delta\) that grows as
\(\delta\) decreases.

## 2. A nonzero resonant limit

At \(\xi=M^{1+\sigma}z\), \(s=M^{-\sigma}\tau\), the shell rate
and time Jacobian cancel. The full damping and mark phase are
exactly those in KWC10. If \(z\) stays near \(1\) or \(-1\),
the integrated damping has a uniform positive multiple of
\(\tau^{1+\sigma}\) as lower bound, independently of \(\eta/M\).
For bounded \(\eta\), \(M\to\infty\) and \(\delta M\to0\) give
ordinary dominated convergence. The unbounded \(\eta\) tail is
uniformly controlled by the weighted Schwartz estimate from
section 1. The upper lag \(tM^\sigma\) tends uniformly to infinity
for \(1\le t\le2\).

Consequently the limit is KWC11, with the inverse Fourier factor
\(\int\widehat\psi(-\eta)\,d\eta=\psi(0)\), up to the one fixed
Fourier normalization already suppressed in the candidate.
It is even in \(z\), continuous near both resonant signs, and strictly
negative at \(z=1\). Finiteness follows from a quadratic integrand
at \(\tau=0\) and the stable integrated damping at infinity.
This establishes a positive constant \(c_0\) independent of every
shell index and of the number of channels.

## 3. The compact spatial source is retained

The Fourier transform of \(\chi\cos(n_jx)\) is the sum of the two
translated copies of \(\widehat\chi\). On each fixed-radius
frequency neighborhood of \(\pm n_j\), the multiplier converges
uniformly to \(-c_0\). Outside those neighborhoods the uniform
global multiplier bound and the \(L^2\) tail of \(\widehat\chi\)
control the error. Plancherel proves KWC14 on the whole real line,
uniformly for \(t\in[1,2]\).

For each finite \(m\), the order of choices is legitimate:
take a sufficiently large Fourier-tail cutoff, then take the
starting index \(J\) sufficiently large, then take one common
\(\delta\) so small that \(\delta M_{J+m-1}\) meets the required
bound. All the \(m\) shell errors can then be made at most
\(m^{-2}\), and their sum has \(L^2(K)\) norm at most \(m^{-1}\).
The same \(g_\delta\) is used in every channel. There is no
discarded spatial cutoff or separate unrelated source per mark.

## 4. The weak endpoint lower bound

The chosen integer frequencies have ratio at least eight.
Expanding the fourth power into exponentials, a signed zero relation
among four frequencies must pair equal largest frequencies with
opposite signs; otherwise the largest term exceeds the sum of the
other three. Removing that pair leaves another equal opposite pair.
Thus there are \(O(m^2)\) contributing terms.
Orthogonality gives the exact second moment \(\pi m\).

Paley--Zygmund applied to the square of the lacunary sum therefore
gives a set of fixed positive spatial length on which its magnitude
is at least a fixed multiple of \(\sqrt m\). This persists on the
unit time interval of \(K\). The \(L^2(K)\) error \(m^{-1}\)
has measure at most \(C m^{-3}\) above a threshold proportional
to \(\sqrt m\). Hence the complete response exceeds
\(c\sqrt m\) on a fixed positive spacetime measure for all large
\(m\), yielding KWC2.

Meanwhile \(|B_w|\le1\) and every channel uses the common positive
density \(f_\delta\), whose total mass is
\(H\|\chi\|_1\), independent of \(m,\delta\). This contradicts the
claimed count-independent vector weak-\((1,1)\) estimate in exactly
the stated norm.

## 5. Scope

The source remains narrow in velocity over an entire fixed physical
interval. Its positive entropy grows like \(\log(1/\delta)\);
nothing in this construction bounds that entropy or identifies the
source with an actual full-row occupation. The result is therefore
consistent with AVM's \(L^2\) gain, the paid entropy-tail estimates,
and a possible stronger estimate restricted to genuine forward
sources. The counterexample is nevertheless at the exact kinetic
operator and compact velocity-observation interface, so a generic
Calderón--Zygmund endpoint on the larger vector class cannot supply
the missing actual-law theorem.

