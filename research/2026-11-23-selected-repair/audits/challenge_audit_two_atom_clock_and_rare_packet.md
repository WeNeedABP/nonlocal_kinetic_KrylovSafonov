# Independent audit of TAS37: separated atoms and rare packets

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_two_atom_covariance_clock_and_rare_packet_obstruction.md`,
exact Git blob `975414671e8a31d586673f13a5dfd3528288bfc5`.
Verdict: **NO_GAP_FOUND in the specified two-atom relative-clock
estimate and static-prior obstruction**. Neither is an actual native
kinetic evolution or a theorem counterexample.

I read the complete candidate, the complete CFC35 source
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a`, and previously read and
audited the complete GSC37 and SSM37 sources. The latter audit is
`f9227de59664ad8371db6fdfc7e765b7766e9244`. The exact same-time
physical velocity displacement maps to L_t Delta v in the free chart;
the observer is the full fixed-intensity own-time-capped RTO observer.

## Exact Gaussian calculation and covariance event

With two equal prior masses at means plus/minus a, where a=sqrt(s)/2,
the output density is the standard Gaussian density times
exp(-a^2/2)cosh(ay). The posterior variance is 1/[4cosh(ay)^2]. Their
product integrates to T3. Thus phi(0)=1/4 and the exponent is exactly
s/8. Restriction to |Z|<=1/sqrt(s) gives the lower bound in T4;
the substitution u=sqrt(s)Z/2 and integrability of sech gives the
upper bound. The elementary quadratic bound on 1-sech also proves
the claimed O(min(s,1)) deficit from 1/4.

Two separated time bands with uncut positive variance marks each
give rank-d quadratic forms |v-u x|^2. Their pairwise sum controls
|x|^2+|v|^2 uniformly in the two bands. If each retained count is at
least n, the full covariance dominates c n I. Matrix inversion then
gives g<=C/n. The two counts have fixed positive Poisson means;
their exact point probabilities give a cost exp(-C n log(Cn)). With
n=ceil(C/delta), this proves T6. Omitted contributions are retained
as positive covariance, so no capped-observer law is changed.

Positive moments of g follow from CFC's inverse covariance bounds.
For completeness, its negative moments also follow from the positive
moments of the scaled covariance: the inverse directional quadratic
form bounds g below by a structural multiple of its operator norm's
reciprocal. This supplies every fixed moment used later.

## Relative clock asymptotics

For g<=delta the numerator is at most delta^beta_s D_rho. For g>delta,
phi(rho^2g)<=exp(-rho^2delta/8)/4, yielding T7. On g<=delta/4,
T4 bounds the denominator below with exponent -rho^2delta/32 and
prefactor c/(1+rho sqrt(delta)). Combining with T6 gives T8.

The exponent difference in the ratio is -3rho^2delta/32. At
delta=M sqrt(log rho)/rho, this is a negative constant times
M rho sqrt(log rho), while the Poisson cost is at most a constant
times M^(-1)rho sqrt(log rho). A sufficiently large FIXED M makes
the former dominate. The remaining polynomial prefactor is harmless.
This verifies T9 and the integrable age coefficient
h^(-1/2)(1+|log h|)^(sigma/4), for fixed nonzero separation.

## Rare packet and precise missing native structure

All four atoms lie on the same observed velocity line, so the normal
experiment with precision g is exact. Dropping the outer loss before
minimization gives the lower bound in T10. The trial rule using the
packet decision on the central half-width interval and the appropriate
pure outer label beyond it gives the upper bound: each error requires
a Gaussian displacement of order M_n. The resulting C exp(-cM_n^2g)
bound is also valid when M_n sqrt(g) is small, after increasing C.

For p=0,beta_s, multiplying by g^p and using any fixed sufficiently
large negative moment gives a power-decaying error in M_n. The packet
risk tends to 1/4 with an O(d_n^2) weighted error. This proves T11,
including its positive limiting relative clock. The affine-cap values
in section 6 change the packet contrast by O(L_n/H_n), which tends
to zero, so they preserve that static asymptotic.

There is an additional native receiving constraint worth keeping
distinct from the static phase-gap calibration. NSC37,
`../notes/challenge_native_spatial_compression_curvature.md`, exact
`3c25002c75675c48ebf4cf181153d97e07787417`, gives B_H(0)=H at a COMMON
physical position. Thus
if the TAS packet were realized by genuine native fields at its two
same-position sources, their heights O(n) and velocity gap
O(h_n^(1/sigma)/n) would force

    J_0(z_0)+J_1(z_1)>=c H_n h_n^(-1)n^sigma.

With packet mass epsilon_n=1/n and H_n=n^3, its actual own-curvature
mean would satisfy h_n J_own>=c n^(2+sigma). Consequently this exact
geometry cannot persist for a time slab of order h_n with a uniform
own-curvature budget. This is not a contradiction to TAS: the frozen
source explicitly does NOT construct full receiving fields, source
inequalities, action ledgers or a positive-age elliptic law. It also
does not by itself exclude a different packet with nonzero spatial
separation at the natural kinetic scale. No correction to the frozen
candidate is requested, and no native-history conclusion is imported
from its static obstruction.
