# A growing gray penalty gives a finite-exponent conditional closing criterion

Date: 22 November 2026. Author: /root.
Identifier: **GRC36**.
Status: proved parameter-selection and first-zero implication.
The displayed actual-current premise is UNPROVED. This is not a
resolution of the target.

## 1. Actual native interfaces and fixed parameters

Use the complete JLD35 source
10ec603e4bd4e66118188500458521dd586da1cd, RTO35
b892602da21bb595d11a16dc13a3cc885e57455c, and CFC35
9b4d41fb047eb8281481c3d0de39505b6f4ad87a.
Keep B>0, the physical row interval, source allowance eta>0,
future terminal buffer, variance cap amplitude A and a terminal
band 0<T_0<T_1<S fixed. R may tend to infinity with H, subject
to R/H tending to zero and the stated JCL/NFR lower thresholds.

For each H,R, use ONE actual RTO law, and the exact averaged
shifted signed gauge F(t,T)=Fhatbar_R(t,T). Its future covariance
intensity is c_R=kappa_R a, with c_R in [a/2,a]. The random
covariance is independent of the physical law, and the entropy
is evaluated before averaging over covariance.

The native coarse entrance is bounded below by a constant z_*>0
when R/H tends to zero, after the permitted classical-stage choice.
Here all constants must be uniform in the displayed H,R sequence.
For the covariance part, this uniformity follows by coupling
Poisson intensities c_R between a/2 and a: with positive probability
bounded below uniformly, the lower-intensity covariance has a
positive lower eigenvalue and the upper-intensity covariance has
a finite upper eigenvalue. On that compact covariance band the
native normalized two-anchor coarse gap has its positive uniform
bound. The actual entrance gray and common-buffer costs are O(R/H).

## 2. A sufficient random-observer negative strip, uniform in R

JLD's low-height classifier gives a separation

    d_(H,R)>=c exp(-C H/R)

for large H/R, and its shifted bound is valid at EACH covariance.
The shifted negative constant is at least c_1 R/H throughout
the terminal band, because the common future buffer has a fixed
strictly positive lower bound.

CFC's FIRST positive covariance moment already gives, uniformly
for c_R in [a/2,a],

    E Tr Gamma_t^T <=C (T-t)^(2/sigma).

Conditional Gaussian second moments and Markov therefore imply

    E P(|N_Gamma|>=d_(H,R)/2)
           <=C d_(H,R)^(-2) (T-t)^(2/sigma).

Applying the JLD bound before averaging shows that, for suitable
fixed constants c_2,C_2>0,

    F(t,T)<0 whenever 0<T-t<=tau_(H,R),
    tau_(H,R)=c_2 exp(-C_2 H/R)(R/H)^(sigma/2).              (G1)

One may decrease c_2 so the tail is at most half the negative
constant. This is a guaranteed all-prior strip, uniform in the
classical approximation and in the stated R sequence. It uses
only a first moment; no deterministic-Gaussian tail denominator
is transplanted to the random covariance.

The sharper exponential-mixture tail obtainable from CFC can
improve the polynomial factor in G1. It is not needed below.
The decisive feature is the logarithmic scale H/R.

## 3. The precise unproved current premise

Fix any finite constants gamma>=0 and q>=0, INDEPENDENT of H,R
and the classical stage. Suppose that on the SAME actual law,
for one fixed terminal T in the band, F is continuous on [0,T),
locally absolutely continuous before T, and on its positive set
satisfies the measure inequality

    dF(t,T) >= -gamma F(t,T)/(T-t) dt
                         - (C/H)(T-t)^(-q) nu_(H,R,T)(dt),  (G2)

where nu is a positive calendar measure with total mass at most
C_0, uniformly in H,R and the stage. One can equivalently assume
the local distributional/BV version with the same continuous F.
The constant C is uniform as well.

G2 is an EXTRA PREMISE, not an estimate established by NCA, NLR,
NFR or RTO. It includes all actual physical excess-current,
source/material and observer terms that remain after their
proved comparisons. It is not obtained by dropping the selected
negative part or replacing the original kernel.

The actual source-free ZBF completion is retained. In particular
an error with prefactor R/H must not be renamed C/H, and a
relative coefficient growing with R is not the fixed gamma in G2.
Those distinctions are load-bearing.

## 4. First zero and explicit parameter choice

Let t_* be the first zero of F. It exists because F(0,T)>=z_*
and G1 is strictly negative near T. Continuity and G1 give

    0<t_*<=T-tau_(H,R).

On [0,t_*) multiply G2 by (T-t)^(-gamma). The relative term
cancels exactly. Taking the limit at t_* and using positivity
before it yields

    z_* T^(-gamma)
       <=(C/H) int_[0,t_*] (T-t)^(-gamma-q) nu(dt)
       <=(CC_0/H) tau_(H,R)^(-gamma-q).                     (G3)

No integrability of a terminal singularity is assumed: t_* lies
strictly before the known negative strip.

Choose

    R(H)=H/[k log H],                                        (G4)

with a fixed k>0 small enough that

    C_2 k(gamma+q)<1/2.

If gamma+q=0, any fixed positive k works. For large H, R tends
to infinity, R/H tends to zero, and all fixed JCL/NFR thresholds
hold. G1 gives

    tau_(H,R)>=c H^(-C_2 k)(k log H)^(-sigma/2).

Consequently the right side of G3 is at most

    C H^[-1+C_2 k(gamma+q)]
                          (k log H)^[sigma(gamma+q)/2] ->0.

This contradicts the fixed positive entrance. Thus G2, with its
EXACT uniformity and prefactor, would exclude the native failure
family. There is no gamma<1 restriction in this conditional
criterion, and any fixed finite inverse-age power q is allowed.

The order is H, then R(H), then the legal native classical stage
and finite implementation parameters. The actual law is constructed
for those fixed choices; the asserted constants in G2 would need
to be proved uniform in them. No interchange of an unknown
large-R current bound with the classical limit is used.

## 5. What the new criterion asks for

The preceding first-moment repair bound still saturates at the
critical scale and does not imply G2. The result makes a sharper
executable target:

    prove a complete selected-excess-current estimate with a
    genuinely R-independent H^(-1) paid-history prefactor and
    finite R-independent relative/inverse-age exponents.

A stronger estimate with a different vanishing prefactor could
also be tested directly in G3, retaining its true R dependence.
A merely R/H paid error with q>0 or gamma>0 does not automatically
vanish under G4. A relative estimate for the unshifted gauge
likewise leaves its shifted-baseline debit and is insufficient.

GRC36 is a conditional native contradiction, not a proved
propagation inequality and not a new target theorem. Its value is
the explicit parameter regime and the exact missing quantitative
obligation, now using the proved low-height face and actual
revealed observer together.

This source was preserved through the GitHub connector during the
observed execution-environment outage; no local write is claimed.
