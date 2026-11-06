# Independent audit of singular compatibility with the cutoff table

Date: 2026-10-26 UTC. Reviewer: /root/phase_selection/audit_pas/audit_cantor.

## Frozen provenance, narrow repair, and verdict

The complete source cutoff_table_singular_compatibility_20261025c.md,
authored by /root/signed_transport, was initially read at:

- Git blob: 25a4fab261daa5806a8cb6b27d36fcf98ff3efc1.
- SHA256: e901ef7a6b752a72e805bc5e3023a4c92633a51459d73b114f38bf20330e2ef2.

The sole requested clarification was to choose explicitly the normalized
even exponential CFP kernel. Generic CFP1 positive kernels with the
relative derivative bound are not, by that bound alone, declared to
have exponential tails or to be even. Both conventions enter CTS2's
annulus proof and CTS3's exact unreflected convolution and decay rate.

The author made precisely that kernel specification. The fully checked
revised source is:

- Git blob: afd4e2a5da0164f224a6da9fb05a2b90b1b5f108.
- SHA256: c39628321a6b8b528b51a485efb88dff0aa6313e960a64bb991b15e331061384.

Replacing its new kernel paragraph by the initial paragraph reproduced
both original hashes exactly. No other source change occurred.

**Verdict: NO_GAP_FOUND in the revised source.**

A single fixed singular free-transport law satisfies every displayed
HKS density-cutoff inequality, for all its admissible mass degrees,
together with the stated pressure estimates, velocity slab powers,
and bounded moments. It has zero collision operator and does not
satisfy a positive lower stable collision bound. The conclusion is
only that these extracted estimates by themselves do not imply
arbitrary-spacetime-set uniform integrability.

The relevant HKS table was reread at
2c8b37bbf8bc401880ead2b226c98d7458fcf44d. The smoothing convention
and reflected-pair-kernel qualification were checked in complete
CFP's previously audited version, blob
a001312dcbf3918c4fdb8c662164700324e9e3be. The exact target in
launch_message.txt was consulted only to distinguish this auxiliary
scope from the lower-elliptic kinetic problem. No source, shared index,
checkpoint, or other audit was edited by this reviewer.

## 1. The Cantor interval bound and singular transport law

Fix 0<h<1 and h/(1+h)<=D<1. With contraction ratio
a=2^(-1/D)<1/2, the two endpoint similarities produce 2^n
disjoint level-n intervals of length a^n, each of probability 2^(-n).

For an interval I of length ell<=1, choose n>=0 with
a^(n+1)<ell<=a^n. It meets at most a fixed number of those equal-length
disjoint intervals; one may bound this number using their disjoint
interiors and the fact that ell<=a^n. Therefore

    nu(I) <= C 2^(-n)=C a^(nD)
                         <= C a^(-D)ell^D.

Here a^(-D)=2; endpoints cause no problem because their probabilities
vanish as the enclosing cylinder masses tend to zero. The support
C has Lebesgue measure zero, since its level-n covers have total
length (2a)^n tending to zero. This proves both the stated interval
bound and the needed non-atomic singularity.

For X_t=(1+t)Y, V_t=Y, the ordinary kinetic transport equation holds
as a measure equation: along every path dX_t/dt=V_t and dV_t/dt=0.
Positions lie in [0,2] and velocities in [0,1], giving all fixed
positive moment bounds. Uniformly in slab center,

    integral_0^1 P(|V_t-v_0|<r)dt <= C r^D.

The same upper bound holds for a deterministic time-dependent center,
by the pointwise-in-time interval bound.

The spacetime support E is the continuous image of the compact set
[0,1] times C under (t,y)->(t,(1+t)y), so it is compact and Borel.
Every time fiber (1+t)C is null. Fubini gives two-dimensional
Lebesgue measure zero for E, while the occupation measure assigns
it total mass one.

This example has a bounded mixed initial law, not a prescribed
deterministic initial phase point. The extracted cutoff/pressure
claims being tested do not encode either a lower collision bound
or such additional initial-point information.

## 2. Uniform convolution bound with the specified kernel

The repaired source chooses

    eta_l(x)=c l^(-1)exp(-sqrt(1+(x/l)^2)),

with c the fixed probability normalization. It is smooth, positive,
even, satisfies |eta_l'|<=l^(-1)eta_l, and has the uniform upper bound
C l^(-1)exp(-c_0|x|/l).

The spatial law at time t is the pushforward of nu under multiplication
by 1+t. Since 1<=1+t<=2, it has the same uniform interval estimate.
Extend that estimate to intervals larger than one by its mass bound.
For its convolution m_l, the contribution of |x-z|<=l is bounded by
C l^(D-1). The kth dyadic annulus has mass at most C(2^k l)^D and
kernel height at most C l^(-1)exp(-c 2^k). Thus

    m_l(t,x) <= C l^(D-1)
                    [1+sum_(k>=0) 2^(kD)exp(-c 2^k)]
               <= C_D l^(D-1).

All constants are uniform in t,x and 0<l<=1. Probability normalization
gives integral m_l(t,x)dx=1 exactly.

## 3. Simultaneous verification of every cutoff inequality

For an arbitrary HKS-admissible 1-h<gamma<=1, write

    zeta=2-gamma,       q=2-zeta/(1+h).

Then 1<=zeta<1+h and q>1. Set M_l=C_D l^(-(1-D)).
If 2H>M_l the relevant high-density set is empty. Otherwise
H<=M_l/2, so

    l^(-1)H^(-zeta)
       >= c_(D,gamma) l^(-1+zeta(1-D)).

Independently, mass one and the supremum bound give

    integral_0^1 integral_(m_l>=2H)m_l^q dxdt
       <= M_l^(q-1)
       <= C l^(-(1-D)(q-1)).

For 0<l<=1 the latter is bounded by a constant times the preceding
transport term precisely under the sufficient exponent comparison

    (1-D)(q-1) <= 1-zeta(1-D),
    equivalently (1-D)(q+zeta-1)<=1.

The actual parameters satisfy

    q+zeta-1 = 1+h zeta/(1+h) < 1+h,
    1-D <= 1/(1+h).

This proves the comparison for every admissible gamma, including
D=h/(1+h). It yields CTS2.2, with its harmless additional constant
one, uniformly for all l<=1 and H>=1.

The Cantor law and D do not depend on gamma, l, or H. Constants
are allowed to depend on the fixed parameters as in the claimed
table. No selection of a different law for different q is hidden
in this calculation.

## 4. The exact same-law pair pressure

The spatially convolved phase measure is

    f_l(t,x,dv)=integral eta_l(x-(1+t)y)delta_y(dv)nu(dy).

Writing it as m_l pi_l and expanding the product of the same
conditional law gives, by nonnegative Fubini,

    integral m_l(t,x)^2 D_p(t,x)dx
       = integral nu(dy)nu(dy') |y-y'|^p
           integral eta_l(x-(1+t)y)eta_l(x-(1+t)y')dx.

Because eta_l is even, the inner integral is exactly
(eta_l*eta_l)((1+t)(y-y')). This verifies CTS3.1, including its
normalization and its use of two independent copies of the same nu.

The exponential kernel bound gives

    (eta_l*eta_l)(z) <= C l^(-1)(1+|z|/l)exp(-c|z|/l)
                    <= C' l^(-1)exp(-c'|z|/l).

The pair difference satisfies

    P(|Y-Y'|<r) = integral nu((y-r,y+r))nu(dy) <= C r^D.

On |Y-Y'|<=l, the pressure contribution is therefore at most
C l^(p+D-1). On the kth dyadic annulus it is at most this same
factor times C 2^(k(p+D))exp(-c 2^k), using 1+t>=1.
Summing yields exactly

    integral m_l^2 D_p dx <= C_(D,p) l^(p+D-1).

For every p>1, p+D-1>0, so this is bounded uniformly in l and t;
integrating over the unit time interval preserves the bound.
In particular it covers the actual FDC pressure exponent p=1+beta.
No independent-posterior substitution or other law is used.

## 5. Uniform-integrability interpretation and exact limitations

The source's singular occupation already shows that its displayed
estimates do not imply absolute continuity. If UI is formulated
specifically for families of spatial occupation densities, the same
diagnostic can be read through ordinary smooth approximations:
replace nu by nu convolved with a compactly supported smooth
probability approximate identity and keep X_t=(1+t)Y, V_t=Y.

Translation averaging preserves the identical interval bound
nu_delta(I)<=C|I|^D. Hence all the cutoff and pressure proofs above
hold uniformly in delta. These spatial occupation laws have smooth
densities. Their supports lie in shrinking bounded neighborhoods
of the compact null set E, while their total occupation mass stays
one, so they are not uniformly integrable. This is an elementary
interpretation of the stated diagnostic, not a lower-collision
approximation or an actual-law construction for the target class.

The demonstrated slab power is D. If a finite collection of particular
subunit slab exponents is also to be matched, D may be chosen closer
to one so that it exceeds those exponents and h/(1+h). No assertion
of an endpoint exponent one is made.

The positive stable lower collision bound, the inverse-spread source
identity used inside HKS, and other dynamical information have not
been retained. The example does not refute HKS, its actual-law
concentration estimate, or the target regularity statement. It
isolates the insufficiency of the extracted density-cutoff table,
pressure outputs, and stated moments/slabs for arbitrary-set UI.
No further repair is required.
