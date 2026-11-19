# Independent audit of SDC32 version 1

Date: 2026-11-19 UTC. Auditor: /root/receiving.
Source: ../notes/alternative_same_mark_energy_against_triangular_density_dissipation.md
Frozen source blob: 9ab2a97e66c085f902114421c4dadaad978c4773.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope**.
This is a written independent audit, not formal verification.

## 1. Claim and scope checked

The source constructs one fixed, bounded increment-even row and one fixed
smooth probability prior. For the precise TAF32 observer and the precise
physical same-mark coefficient square from TAF26, the age integral diverges
logarithmically. Every positive scalar density dissipation displayed in
TAF27, including the additional own-observer amplitude term, stays bounded
as the observer age decreases to zero.

The example is not an actual zero-source solution of the forward equation,
does not supply complementary native profiles, and is not a target
counterexample. Those distinctions are explicit in the source and essential.

## 2. Fixed data and matching-scale lower bound

I checked that the annular row is independent of the observer age, even in
the physical mark, and lies strictly within the stated ellipticity interval.
Subtracting a<lambda leaves a positive residual row.

The observer's velocity multiplier is exactly
exp(-a c_(1,sigma) h |eta|^sigma/(m+1)).
Thus at h=tau 2^(-n sigma) the n-th coefficient oscillation is attenuated
by exp(-theta tau), with no missing phase or scale factor.

The numerator approximation in SDC6 follows directly by subtracting
F(z) from F(z-noise) inside the convolution; its L^gamma error is bounded
by the averaged translation modulus of the same fixed Gaussian prior.
The denominator has the same approximation. The translated numerator
retains the phase k_n w, and the translated prior can be replaced by F
because |w| tends to zero.

I independently checked the continuous quotient functional in SDC7.
Its derivative bounds on each half-cone r<=s or s<=r are of order
(r+s)^(gamma-1); the coefficient cone is convex, and the min corner
can be crossed by splitting the segment. Holder therefore supplies the
claimed L1 continuity without an artificial positive lower bound for F.

Finally, the mean of
[cos(k_n v+k_n w)-cos(k_n v)]^2
is 1-cos(k_n w). It is uniformly positive on the entire annulus
1/2<=|k_n w|<=1. The same matching-scale argument works for either
sign of the even label e_n(w), since the square removes it.

## 3. Age divergence and the competing density energies

The annulus mass is
2(2^sigma-1) r_n^(-sigma)/sigma.
The intervals [r_n^sigma,2^(sigma/2)r_n^sigma] are disjoint.
The matching-scale lower bound consequently yields a fixed positive
contribution on each such logarithmic age interval, proving SDC10.

The power inequality SDC11 has the correct direction. Expanding its
two sides reduces it exactly to
r s^(gamma-1)+r^(gamma-1)s >=2(rs)^(gamma/2).
The gradient-energy Jensen step is also valid: for 1<gamma<2,
(r,q)->|q|^2 r^(gamma-2) is convex for arbitrary vector q.
For Gaussian F its initial weighted gradient integral is finite.

The ordinary H1 translation estimate then bounds every fixed-slope
stable density energy with the complete small and large mark ranges.
The scalar slope weights in SDC14 are correct:
a h/(m+1), a/(m+1), and a. Thus all four energies in SDC15 are
uniformly bounded on a bounded positive age interval. The distinction
between slope weights and infinite phase Levy masses is explicit.

## 4. Positive-age finiteness

The Gaussian mixture in SDC16 has the exact stable exponent after
conditioning on the positive sigma/2-stable random measure.
For two separated slope intervals, their squared projection minima
cannot vanish simultaneously for a nonzero phase frequency. Hence the
conditional covariance is bounded below by
c_h min(S1,S2) times the identity.

The reciprocal moments are finite by the Laplace integral
E[S_j^(-1)]=int_0^infinity exp(-c_j t^(sigma/2))dt.
This proves finite Fisher information of the mixture by conditional
Jensen. The same argument can be carried out with regularized mixtures
and lower semicontinuity, as stated.

I checked the Hellinger comparison SDC18 directly. If l,l' are the
unnormalized square-root likelihood vectors, then the squared distance
of their normalized vectors, multiplied by the smaller norm squared,
is at most ||l-l'||^2. A bounded latent coefficient changes expectation
by at most twice its bound times that normalized distance. This gives
the stated factor 4. Multiplication by min(f,f')^(gamma-1) is harmless
because the Gaussian prior bounds f_h from above.

Consequently J_w(h)<=C_h min(|w|^2,1) uniformly over all the coefficient
labels at a fixed h. The full stable mark integral is finite.
The obstruction is therefore genuinely age summation, not an undefined
positive-age coefficient square.

## 5. Consequence for continuation

TAF32's own-amplitude identity remains valid and useful. SDC32 rules out
closing its scalar inequality by a generic absolute absorption of the
same-mark square into scalar density dissipations. Any viable use must
retain the signed physical current, a compatible native source/profile
relation, or another paid term before making that replacement.
