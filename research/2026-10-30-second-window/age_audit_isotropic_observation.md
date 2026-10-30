# Independent audit of the isotropic observation and marked channel

Date: 2026-10-30. Auditor: /root/age_entropy.
Audited file: flux_isotropic_observation_marked_channel.md.
Frozen Git blob: 7ac0ff6cfa571f81fa0e723fe23ad60d96b605de.
Conclusion: NO_GAP_FOUND in IMO1--IMO5 within their explicitly auxiliary
scope. This audit does not resolve the target or the retained spatial
transport/source-family interfaces.

## 1. Normalization, covariance and scale generator

I reconstructed the radial extension from the Cauchy probability
density, rather than inferring it from the one-dimensional result.
For c_d=Gamma((d+1)/2)/pi^((d+1)/2),

    C_R=c_d R(R^2+|y|^2)^(-(d+1)/2),
    C_R-R partial_R C_R
       =(d+1)c_d R^3(R^2+|y|^2)^(-(d+3)/2).

Differentiation of mass is legitimate at each positive R and gives
mass one. The Fourier transform (1+R|xi|)exp(-R|xi|) has quadratic term
-R^2|xi|^2/2. The radial density has integrable second moment because
its radial second-moment tail is proportional to r^(-2), so this
quadratic calculation does prove covariance R^2 I_d.

The displayed Levy density k_R is pointwise nonnegative for w nonzero.
Its radial second-moment integral reduces, with m=(d+1)/2, to

    I_d=integral_0^infinity [1-(r^2/(1+r^2))^m]dr
       =2m integral_0^infinity r^(2m)/(1+r^2)^(m+1)dr
       =sqrt(pi) Gamma((d+2)/2)/Gamma((d+1)/2).

Both integration-by-parts boundary terms vanish. Since
c_d |S^(d-1)| I_d=d and integral u^2 exp(-u)du=2,
the total second jump moment is indeed 2dR. This both proves the Levy
integrability and pays its integration down to scale zero.

The exponent subtraction is between FINITE cosine integrals:

    |xi|-R^(-1)[1-(1+R|xi|)^(-1)]
       =R|xi|^2/(1+R|xi|).

Its scale integral is R|xi|-log(1+R|xi|). The independent-increment
construction and p_S=p_R*P_(R,S) therefore hold, with increment covariance
(S^2-R^2)I_d. No stationary-semigroup property has been substituted.

## 2. Observation estimates and literal channel

Differentiating the rational density gives the stated relative first-
and second-derivative bounds. The denominator triangle inequality gives
the polynomial shift ratio of exponent d+3 in either direction. Thus
the previously audited OCE hypotheses hold for this SAME observation,
and VOC uses its finite noise variance dR^2. The actual current is still
the convolution of original v times the measure, not y times its mass.

For the convolution bound, either |u|>=|y|/2 or |y-u|>=|y|/2. In either
case the corresponding p_R factor is at most 2^(d+3)p_R(y); summing the
two contributions gives the stated 2^(d+4). Compact increments of
radius at most cR obey the same conclusion from the shift bound.

For the stable domination, writing z=|w|/R gives the factor

    (d+1)c_d R^sigma z^(d+sigma)/(1+z^2)^((d+3)/2).

Its logarithmic derivative vanishes precisely at
z^2=(d+sigma)/(3-sigma), and it vanishes at both endpoint limits.
The explicit maximum A_(d,sigma) and the rate q_R in IMO10--IMO11 are
therefore correct. The receiver p_R has a finite first moment and is
even, so its removed truncation drift is zero.

The same-additive-channel claim in IMO4 is a conditional measure
identity, not an equality of the whole old/recent rows: if a nonnegative
predictable population weight is H, then the weighted collision measure
contains E[H delta_Z] q_R p_R(w)dw. Disintegrating on its positive-mass
fibers retains exactly that additive term. The remaining conditional
row can change with H. Any actual jump in H is separately accounted
for by the postjump source product term, as in ACS/USP.

The full p_R channel is correctly confined to the full-tail law. For
GMS the compact Gamma_R channel remains inside its fixed jump cutoff
and retains global moments, with only the uniform convolution comparison
to p_R required. These two cases are not conflated.

## 3. Essential scope limitations retained

Changing the channel radius changes the count law, source, weighted
prior and all actual recent cohorts. Only changing the observation of
one FIXED pair of populations has the favorable scale entropy derivative.
The note explicitly keeps this distinction, the possible R^2 loss of
the receiving normal moment, and the unpaid spatial Fisher-information
or zero-spatial-blur passage. No inference from a diagonal observed
bound to fixed-source raw recent-base uniform integrability was used.
