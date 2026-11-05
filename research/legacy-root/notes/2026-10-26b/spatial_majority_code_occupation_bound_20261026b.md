# Actual occupation cannot persist in a lacunary spatial majority code

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: complete auxiliary bound; independent audit requested.
This restricts the decoder of a proposed correlated relay, not the
unknown density of its actual occupation law. It allows arbitrary
exit and recovery, and assumes neither phase independence nor residence.

Inputs read in full: `multifocus_probe.md`, frozen
`1fd2bf4564b7e1a63f06ba3516b065afda978763` (MF1--3), and
`radial_relay_probe.md`, frozen
`c6d2ee13d55044886d25bfdcab9746a19d971b17` (RRP1--4).
MF3's existing result assumes an exact Riesz-product OCCUPATION DENSITY.
No such density ansatz is assumed here.

## MCO1. Actual-law Fourier input and the decoder

Use d=1 and an existing full-kernel kinetic law with the original even
stable bounds. Fix 0<T<=1 and stop at a time zeta<=T in a fixed bounded phase rectangle,
retaining exit endpoints in Dynkin formulas. Arbitrary initial points
in that rectangle and arbitrary predictable coefficient dependence
are permitted by MF1/RRP2. Their actual occupation estimate supplies
structural C,eta>0 such that

    |E integral_0^zeta exp[i k psi(r,X_r)]dr|
                           <=C |k|^(-eta),  |k|>=1.   (MCO1.1)

One may take `psi(r,x)=x`, or a fixed regular chirp
`psi(r,x)=a(r)x+c(r)` with |a| bounded below and uniform C2 bounds,
as in RRP2. Constants then also depend on those chirp bounds. Changing
the sign of kinetic transport changes no conclusion, by reflection.
For |k|<1, the trivial bound T is available.

Fix real positive frequencies `n_(j+1)>2n_j`, j=1,...,N-1, arbitrary
constant phases theta_j, a scale epsilon>0, and a threshold b>0. Put

    S_N(r,x)=sum_(j=1)^N [-cos(n_j psi(r,x)/epsilon+theta_j)],
    E_N(r)={x:S_N(r,x)>bN}.                         (MCO1.2)

For the standard IM2 decoder use b=m_*/2, where m_* is its fixed
microscopic bias. Shifted IM2 codes are included by the phases theta_j.
No independence or distributional assumption about these cosine
observations is made.

## MCO2. A direct second-moment estimate

Expanding S_N^2, each diagonal is

    cos^2 z=(1+cos(2z))/2,

and each off-diagonal pair is half the sum of cosines at frequencies
`(n_j-n_i)/epsilon` and `(n_j+n_i)/epsilon`. The arbitrary phases only
multiply the corresponding complex integrals by unit-modulus constants.
For i<j, `n_j-n_i>=n_j/2`. Applying (MCO1.1), with its trivial extension
at small frequencies, gives

    E integral_0^zeta S_N(r,X_r)^2 dr
       <=(N/2) E zeta
           +C epsilon^eta sum_(j=1)^N j n_j^(-eta)
       <=(N/2) E zeta+C (epsilon/n_1)^eta.          (MCO2.1)

The last sum is bounded uniformly in N because
`n_j>=2^(j-1)n_1` and `sum j 2^(-eta(j-1))<infinity`.
For small frequencies, `T<=C|k|^(-eta)` after increasing C, so the
display remains valid without requiring n_1/epsilon>=1.

Since `1_(S_N>bN)<=S_N^2/(b^2 N^2)`, the actual code occupation obeys

    E integral_0^zeta 1_(X_r in E_N(r))dr
       <=(E zeta)/(2b^2 N)
                     +C_b (epsilon/n_1)^eta/N^2.    (MCO2.2)

This estimate uses only the first and second Fourier moments of the
ACTUAL law. It applies to arbitrary receiving densities, including
ones with singular or highly concentrated limits. No regularity or
uniform integrability of that density has been inferred.

If `E zeta>=m_0>0` and n_1/epsilon stays bounded below, the normalized
occupation fraction of the code tends to zero as N tends to infinity.
In particular a branch cannot be correctly decoded by membership in
this spatial code with probability tending to one at every physical
age of a fixed positive-mass observation window. This conclusion allows
arbitrarily many exits and recoveries between the deterministic ages.

## MCO3. A finite schedule of refreshed spatial codes

The bound also permits a deterministic partition of the observation
window into J subintervals. On each interval use a possibly different
lacunary N-term decoder with the same threshold b, uniformly controlled
chirp constants, and minimum physical frequency `n_1/epsilon>=Omega>0`.
The actual law and its coefficient may change arbitrarily within the
allowed class. Restart the stopped Dynkin/corrector estimate at each
deterministic partition point, conditioning on its admitted phase state.
The constants are uniform; dead paths contribute zero.

The diagonal constant terms sum to `(N/2) E zeta`, independently of J.
For each oscillatory term ending at index j, the contribution of an
individual segment is bounded BOTH by its length and by
`C Omega^(-eta) 2^(-eta(j-1))`. Summing the J segments therefore gives

    min(T,C J Omega^(-eta) 2^(-eta(j-1))).

There are at most Cj diagonal/off-diagonal terms ending at j. Put
`A=C J Omega^(-eta)`. Splitting the geometric sum at
`j_* = C_eta [1+log_+(A/T)]` yields

    sum_(j>=1) j min(T,A 2^(-eta(j-1)))
                 <=C_eta T [1+log_+(A/T)]^2.           (MCO3.1)

Indeed the terms below j_* contribute at most `T sum_(j<=j_*) j`,
and the remaining geometric tail is at most `C T(1+j_*)`. When A<T,
the entire sum is at most CA and the same display holds. Consequently

    E integral_0^zeta 1_(current spatial code)dr
       <=(E zeta)/(2b^2 N)
          +C_b T [1+log_+(C J Omega^(-eta)/T)]^2/N^2. (MCO3.2)

For fixed T, uniformly positive Omega, and `log J=o(N)`, the right side
tends to zero. More quantitatively, if the code is correct for a fixed
positive occupation amount m_0, then for sufficiently large N,

    J >= c T Omega^eta exp(c' N),                     (MCO3.3)

where c'>0 additionally depends on m_0/T and b. This exponential
necessary refresh count uses no independence or residence assumption.
It still is not a lower bound on the physical time needed for one
refresh; sufficiently fast genuine joint-phase encoding is not ruled
out by this count alone.

No assertion is made here for an unrestricted path-dependent switching
rule, uncontrolled chirp derivatives, varying thresholds tending to
zero, or a decoder depending on velocity as well as position.

## MCO4. Consequence for KTP-based correlated relays

KTP can concentrate terminal position in exactly these small spatial
sets at ONE prescribed physical age. That is consistent with (MCO2.2),
since a single age has zero occupation measure. What cannot be inferred
from that terminal result is long-lived spatial storage in the same
standard majority code, even if the process continually leaves and
repairs the code. MCO2 rules out such storage on a positive fraction
of a fixed window. MCO3 gives an exponential necessary refresh count for a finite
deterministic schedule of such codes.

A genuinely correlated input/output decoder on the full phase, such as
one depending on both `X+rV` and `X-(T-r)V`, is not reduced to (MCO1.2).
The pure-position Fourier cancellation does not control that general
joint decoder. Similarly, the refresh count in MCO3 does not by itself
prove an unavoidable physical-duration cost for each refresh. Those
are the remaining interfaces for a fixed-horizon no-residence relay.

Provenance: the parent requested an actual correlated-cycle test beyond
the residence bounds. The author noticed that the existing MF1/RRP2
Fourier estimate controls a lacunary MAJORITY DECODER by its second
moment, with no MF3 product-density hypothesis. The argument above
records that distinct scope explicitly. The child
`/root/clock_hessian/general_prior_passive` supplied the sharper
finite-schedule summation (MCO3.1), improving a first linear-in-J bound
to the logarithmic-square error and exponential refresh-count condition.
