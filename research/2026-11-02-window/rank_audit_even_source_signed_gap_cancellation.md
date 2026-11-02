# Independent audit of the even-source fixed-gap signed current

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `current_even_source_signed_gap_cancellation.md`, frozen
8582008c0631f91c9e40d94820d967a832307b56.
Verdict: NO_GAP_FOUND in its fixed positive-q source localization and
fixed receiving-gap cutoff scope. No unrestricted current conclusion
is inferred.

## ASC1. Source trace and compensation

I reconstructed the use of USP10--12. The bounded continuous odd pair
test k_chi(w)=chi(w)/w has source trace

             |w|^2 k_chi(w)/q=w/q,

because chi is one throughout the true source annulus. The source
selection depends only on pre-source variables, including the
continuous rank, so its marked compensator is still the same even
gamma(dw)dt. The q lower bound pays 1/q and the finite annulus pays w.
Thus the compensated leading coefficient is exactly zero.

The insertion of a fixed bounded continuous receiving phi is legal:
its pathwise short-interval modulus tends to zero, and the localized
weighted clock divided by age has all finite Palm moments. Holder and
uniform integrability therefore pay that multiplication. There is no
replacement of the actual responding future, and no assertion about
a rough receiving trace.

The positive clock bound gives V_phi(a)<=C a on small ages; finite
source count moments and the global weighted-clock bounds pay total
variation on the fixed horizon. At age zero there is no meeting atom.
Consequently F_phi(a)=o(a) and |dF_phi|<=dV_phi have the stated scope.

## ASC2. Pair normalization

For the full symmetric pressure Lambda=(1/2)E sum |W| delta, exchange
of the two independent paths changes both W and B-B' in sign. The
second tag term is therefore the negative of the first before the
outer subtraction. The two resulting terms cancel the factor 1/2.
This proves exactly SCC7, with neither an omitted nor an extra factor
two. Equal meeting ranks make the receiving phi invariant under this
exchange. The fixed inverse-gap cap pays absolute Fubini.

## ASC3. Age integration and remaining scope

For the exponential kernel, integration by parts retains
h^(-1)e^(-T/h)F(T) and the interior positive derivative term. Splitting
at a fixed small age and using F(a)=a epsilon(a), epsilon(a)->0,
proves convergence to zero. Replacing F by V proves the uniform
variation bound.

For the actual logarithmic kernel, the age-zero face still vanishes,
the terminal face is O(1/log(1/h)), and the derivative bound gives
an o(1/log(1/h)) contribution on (0,h). The part (h,a_0) is the
logarithmic Cesaro mean of epsilon(a), hence tends to zero. The older
part is O(1/log(1/h)). The same calculation with V(a)<=Ca proves
uniform variation.

The theorem is a genuine weak cancellation of the uncentered signed
tag secant for this fixed cutoff and source cohort. It does not remove
the gap cutoff, exhaust positive-q localizations uniformly, include
critical q=0 births, or allow the h-dependent entropy-gradient test.
Those restrictions are necessary and are explicitly retained in SCC6.
