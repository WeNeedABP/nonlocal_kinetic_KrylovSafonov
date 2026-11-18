# Independent review of Frostman-time actual spatial occupation

FTK29 v1, candidate d48464ffce4eb7fcfd17eab1bd8d0b227fc7d077. I checked the age trace, frequency exponents, identification at singular observation times, removal of the velocity stop and positive-overlap conclusion. The input SPK29 v1 is f8a562a19145681079b7d8df9257dab9020c3e22, with matching reconstruction ae8ec6ff9cd21f9e70b749517f82224164862494.

**Verdict. NO_GAP_FOUND in (2) under the stated strict Frostman threshold and small contrast.** For \(\alpha>\sigma/(1+\sigma)\), the contrast can be chosen from \(d,\sigma,\alpha\). The reference time measure is deterministic and its Frostman constant enters the bounds. Positive overlap entails a further fixed-geometry and measure-dependent contrast choice.

## Trace and clock

At Lebesgue source time \(s\), the actual signed alive measure is bounded in variation by \(\epsilon\mu_s^R\). SPK's structural one-sided full-phase rectangle bound, the two compact convolution scales and their nonvanishing Fourier multipliers give (3) with the same \(F_{s,w}\) as \(h\) runs over each fixed slab. There is no output-time measure in this input. Writing \(e=\xi/|\xi|\), \(g(h)=\widehat F_{s,w}(\xi,h\xi)\) is the Fourier transform of the transverse-velocity slice integral of \(\mathcal F_xF_{s,w}\), evaluated at \(h|\xi|\). It is the continuous representative from the finite \(L^1\) measure and its spectral support in \(h\) lies in \([-C N(1+R),C N(1+R)]\). Plancherel and the transverse slice-volume bound give \(\|g\|_{L^2(dh)}^2\le C N^{-1}(1+R)^{d-1}\int|\mathcal F_xF_{s,w}(\xi,v)|^2dv\) for almost every spatial frequency, enough for the shell calculation.

For a Schwartz cutoff equal to one on the band, \(|g|^2\le C|\psi_B|*|g|^2\), with scale-independent constant. Integrating its kernel against any given translate/restriction of the Frostman measure costs \(C M B^{1-\alpha}\): a ball of radius \(B^{-1}\) and dyadic annuli have mass \(O(M(2^j/B)^\alpha)\) multiplied by rapidly decreasing \(O(B 2^{-kj})\). Thus the spectral trace cost is \(O(M[N(1+R)]^{1-\alpha})\). It combines with the preceding Plancherel factor to give \(M N^{-\alpha}(1+R)^{d-\alpha}\) in (5). Inverting the spatial convolution multiplier only on its designated slab is legitimate.

## Duhamel and the actual output at each deterministic time

On a fixed \(t,\xi\), the original signed full-mark integral is absolutely bounded by \(C\epsilon\int_0^\infty e^{-c|\xi|^\sigma h^{1+\sigma}}|\xi|^\sigma h^\sigma dh\le C\epsilon\), including the zero-frequency value directly. At a fixed slab, Cauchy–Schwarz in the true source time gives \(b^{1/2}\); the full integrated mark weight contributes \(C(Nb)^\sigma\). Combining (5) with their factors and the exponential reference multiplier gives the stated slab norm. Summing at \(b_N=N^{-\sigma/(1+\sigma)}\) yields
\[
 N^{\sigma-\alpha/2}b_N^{\sigma+1/2-\zeta/2}
   =N^{-[\alpha-\sigma(1+\zeta)/(1+\sigma)]/2}.
\]
The small-age power is positive and the long-age exponential dominates the polynomial. Choose the contrast so the displayed decay leaves a fixed positive gap. The low-frequency ball is bounded by the uniform Fourier estimate and finite observation mass. This gives the claimed \(L^2(\vartheta(dt)\,dx)\) norm of the signed term.

There are two separate identifications of versions. First, testing the stopped original process at each fixed \(t\) on a spatial Fourier character evolved backwards by the stable reference gives its exact Fourier identity with the actual integral. It includes the nonnegative continuation from \(s_0<\tau_R\le t\) at the genuine overshoot and the alive measure on \(\{t<\tau_R\}\). The bounded Fourier remainder justifies passage from annuli and integration against arbitrary Schwartz test transforms. Second, the shellwise \(L^2(\vartheta\times dx)\) limit has this same explicitly written distribution at \(\vartheta\)-almost every \(t\), by the test pairing, dominated frequency tails and a countable determining family. This justifies using the stopped identity against a singular output-time measure; source time remains integrated against \(ds\) throughout.

## Sets, frames and overlap

Reference spatial densities from \(s_0\) are uniformly \(L^2\) on the buffered strip regardless of center. Discard the nonnegative exit sink and test the resulting domination on \(G\), costing \(C[1+\epsilon(1+R)^{(d-\alpha)/2}](\vartheta\times dx)(G)^{1/2}\). The missing true paths cost at most \(\vartheta([a,H])P(\tau_R\le H)\le C R^{-\sigma}\). Balancing at the stated \(R\) gives \(\sigma/(2\sigma+d-\alpha)\). Null sets follow by allowing \(R\to\infty\); large sets use the total reference mass. Conditional Galilean translation for each initial phase preserves every spatial section's Lebesgue volume and its \(L^2(\vartheta\times dx)\) norm, so arbitrary initial laws are included.

With compact initial phases a fixed common compact carries uniformly positive survived mass at \(s_0\) for all sufficiently large \(R\). The positive stable reference then has a common positive lower density on a fixed output ball throughout the buffered strip. The total exit-sink mass against \(\vartheta\) is \(O(R^{-\sigma})\); the signed term on that ball has \(L^1\) norm at most its \(L^2\) bound times the square root of the finite product volume. Taking \(R\) first and then sufficiently small contrast leaves positive overlap for the two actual alive measures. No conclusion at the critical observation dimension or at arbitrary contrast follows from this shell sum.
