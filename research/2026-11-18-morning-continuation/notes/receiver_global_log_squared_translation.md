# Global log-squared translations on the matched physical observer

18 November 2026. GSR29 v1. This translation estimate is uniform in the base point, including every true marked overshoot. It supplies a distinct option for original populations explicitly stopped in a finite physical phase box.

In LTH29's two-channel, self-similar normalized observer choose
$$
 g(r)=\log^2(e^2+r)-4,\qquad
 \rho(w)=c_D\exp[-Dg(|w|)] .
$$
The function g on [0,infinity) is nonnegative, increasing and concave, with g(0)=0. Indeed its second derivative is 2(1-log(e^2+r))/(e^2+r)^2. Concavity at zero implies g(a+b)<=g(a)+g(b). Hence rho(w+v)/rho(w) lies between exp(-Dg(|v|)) and exp(Dg(|v|)) at arbitrary w,v. Take D large and split a small positive-rate packet with normalized mark density rho into each of the two separated standardized timestamp intervals in LTH29. Its second channel dominates these packets for the reasons given there. The first independent TKH component remains in the unsplit remainder.

Let N_1,N_2 be the two finite packet counts. Given n_1,n_2>=1, select one mark from each of their iid sample enumerations. Conditional on their timestamps and all unrelated variables, their invertible linear map in LTH29 has uniformly bounded inverse. Translating their sum by d=(d_x,d_v) in standardized phase is implemented by translating these two marks by vectors of lengths <=C|d|. The convolution with the remaining independent samples, including any other marks in those same bins, preserves the ratio. The resulting conditional density therefore satisfies a two-sided translation ratio with multiplicative factor exp[C(1+log^2(2+|d|))], uniformly in the positive counts.

It remains to compare the entire density K with its positive-both-count contribution K_+. For an array with one or both counts zero, promote exactly those zeros to one, leaving the other count unchanged. Its count probability is multiplied by the product of one or two fixed positive Poisson means, independent of the counts already present. The conditional density for the promoted array is the old density convolved with the corresponding one or two packet jumps with their proper independent timestamps. These packets lie in a fixed small ball with a positive structural probability. Every old conditional density, even with both counts zero, has the same fixed-scale TKH logarithmic translation bound from the independent first channel. Consequently the promoted conditional density dominates a fixed positive multiple of the old one at every base point. Each positive promoted array has at most four possible old arrays, including itself. Thus K_+<=K<=C K_+ globally and in particular
$$
 C^{-1}e^{-C\log^2(2+|d|)}K(z)\le K(z+d)
       \le C e^{C\log^2(2+|d|)}K(z).                               \tag{1}
$$
On small d one can keep the sharper exp(+-L|d|) comparison of TKH. Formula (1) is distinct from the one-point tail bounds; its proof uses count promotion only from empty bins.

Let two positive observed subprobabilities have their latent physical sources at a given deterministic time inside a common box of radius V>=1 and masses m_0,m_1. At any 0<h<=1, the physical-at-time standardization over a bounded absolute strip gives a separation of any two standardized source points <=C V h^(-1-1/sigma). Integrating (1) over both normalized source laws yields
$$
 {p_0(y)\over p_1(y)}
   \le {m_0\over m_1}\,C
       \exp[C(1+\log V+|\log h|)^2]                                 \tag{2}
$$
at every output y. The lower ratio follows by exchanging the nonzero subpopulations. In particular the receiving output in (2) may be arbitrarily far outside the source box. A global bound for the marked ratio at one exceptional slot no longer needs a lognormal moment of a true stable trajectory. The displayed compact-source requirement is substantive.

One can obtain such compact-source subpopulations by recording actual exits of the independent original paths from a prescribed physical box and retaining only paths before their own exit (or killing the tuple at its first such exit), in addition to declared native thresholds. A pathwise positive-moment bound or the maximal estimate from NST29 gives a bound tending to zero as V increases for the added unconditional exit mass of each fixed tuple. Every added exit, including a large overshoot and an initial exclusion if present, is a genuine extra source or initial mass in any dynamic comparison. The translation estimate does not make that marked source small by itself. Previously failed paths that have continued outside a box cannot be treated as if still compact. On a finite range of deterministic ages and fixed V the logarithm in (2) is controlled uniformly; the two exponential likelihoods interact nontrivially with actual ordinary honest errors in a near-unit Euler test.

Sources: LTH29 v1 6679b3c62d035ba8a828de4850313dcc88c04ddd and audit 7900ef4f9b36e509e1f1415c4c955c8bde816f6c for the added channel, densities and matched horizon; TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49 for the complementary log-gradient and finite-packet conditioning; NST29 v2 a0fbac212c45452d907074e56c23cd70ff49eb03, audit 9b06d00837ef97e6fb7a3ce71d47c8c7761e4c5c, for the original maximal estimate. The uniform-log-square translation and its compact-source application above use the two fixed positive-rate bins in addition to that input.
