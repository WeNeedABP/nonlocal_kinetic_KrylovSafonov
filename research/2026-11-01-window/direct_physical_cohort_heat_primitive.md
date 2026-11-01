# A finite entropy primitive for one frozen physical cohort

Date: 2026-11-01. Author: `/root/direct_route`.
Status: exact monotone-cohort identity and its limitation. This pays a
lag integral, not a strip average, the signed response, or the target.

## PCP1. The physical cohort has extra structure

Freeze current physical time s and its actual past law. Let rho be its
phase law, let 0<=w<=1 be its old flag weight, and let z>=0 be its
physical recent weight, bounded by a finite constant C_h at fixed h.
Write the latent measures

    m_l=2 rho-gamma_l w rho,   gamma_l=exp(-lambda_A l/2),
    n=z rho,                         l>=0.             (PCP1)

Thus m_l is increasing as a measure, rho<=m_l<=2rho, and n<=C_h m_l.
The future non-A clock is independent of these past measures. Keep its
full label and let Gamma_l be its actual future Gaussian Gram on (0,l),
using either the original isotropic atoms or the directional atoms.
The future-birth remainder is excluded here; FGR pays that separate
bounded component. An arbitrary fixed common convolution K0 can remain,
including the rational velocity observation and a positive spatial blur.

Define

    U_l=K0*Gaussian_(theta Gamma_l)*(m_l,n),
    F(l)=E_clock H_log(U_l),
    D(l)=E_clock integral r_l d[K0*Gaussian_(theta Gamma_l)*m'_l]>=0,

where H_log(m,n)=integral n log(n/m). At a new future clock atom at lag
l, the pair acquires exactly the common heat in direction L_l. Therefore

    F'(l)=-mathcalL_(L_l)(U_l)-D(l)                    (PCP2)

in its integrated sense, and in particular

    integral_0^epsilon mathcalL_(L_l)(U_l)dl
       =F(0)-F(epsilon)-integral_0^epsilon D(l)dl
       <=F(0)-F(epsilon).                             (PCP3)

No different physical prior has been substituted: this is specifically
the one physical cohort at s, viewed through its successive future-clock
observations and the actual monotone old denominator in PCP1.

## PCP2. Justification without a formal infinite-clock derivative

First use positive spatial observation, a lower cutoff on future q, and
a positive logarithmic regularization. At fixed clock realization each
new atom decreases entropy by its exact common-heat loss. Between atoms
the unregularized denominator derivative contributes -integral r_l dm'_l.
For phi_delta(r)=(r+delta)log(r+delta)-delta log(delta), its exact
coefficient is -r+delta log(1+r/delta)<=0; the extra term tends uniformly
to zero on [0,C_h], so the same final identity follows as delta tends
to zero. Summing,
then applying the Poisson compensation identity, proves PCP3 at that
finite cutoff. The no-event survival contribution is included in this
Poisson identity; no second deletion deficit is introduced.

The Gaussian Gram converges almost surely as the lower cutoff decreases
to zero. Its total small-clock covariance is finite on a bounded lag
interval. Positive-observation pairs converge in L1, and their ratios
remain bounded by C_h. Entropy continuity on this bounded-ratio cone
follows by first replacing r log r by
(r+delta)log(r+delta)-delta log(delta): its perspective has bounded
derivatives for fixed delta>0, and the error tends to zero uniformly
on 0<=r<=C_h times the bounded old mass. This gives entropy convergence.

For an alternative direct argument on every [a,epsilon] with a>0, the
infinite stable clock gives a positive definite Gram at lag a almost
surely. Gaussian score bounds then make the entropy functional locally
Lipschitz in additional covariance; its pure-jump finite-variation chain
rule gives precisely the sum of its clock jumps plus the denominator
term. Letting a decrease to zero uses common-observation approximate
identity convergence of relative entropy. That convergence follows from
data processing for its upper bound and lower semicontinuity for its
lower bound, or from finite partitions followed by approximation.
This proves the integrated identity, with nonnegative clock losses.

These arguments also remove the positive spatial blur after first fixing
h. Indeed n<=C_h m_0 is retained in the zero-blur measure pair, so its
relative entropy is finite. The rational velocity convolution may stay.
Thus F(0)-F(epsilon) tends to zero as epsilon decreases to zero even
after zero spatial blur. No rate is asserted.

## PCP3. Budget, aging, and the missing strip-rate estimate

Let N=mass(n), M*=2mass(rho). Jensen gives

    F(l)>=N log(N/M*)

with the usual convention at N=0. Consequently the total lag heat is
bounded by the finite cohort entropy excess

    E0=F(0)-N log(N/M*)<=N log(C_h M*/N).               (PCP4)

For the actual aging factor eta_l=exp(-l/h), heat loss is homogeneous
of degree one in n, so the aged physical heat equals eta_l times the
unaged heat. If E(l)=F(l)-N log(N/M*)>=0, integration by parts yields

    integral_0^epsilon eta_l mathcalL_(L_l)dl
      =E0-eta_epsilon E(epsilon)
          -(1/h)integral_0^epsilon eta_l E(l)dl
          -integral_0^epsilon eta_l D(l)dl
      <=E0.                                             (PCP5)

This replaces the nonintegrable pointwise 1/l estimate by an actual
finite entropy primitive for one frozen physical cohort. It does NOT
bound epsilon^(-1) times the integral in PCP3 uniformly as epsilon
decreases to zero. The approximation-to-identity argument gives o(1),
not o(epsilon). The two-time physical-time derivative also changes the
underlying cohort when s changes; PCP3 alone does not justify freezing
that derivative. The signed add-one response in TTH remains separate.

## PCP4. Lag discount alone cannot make the entropy budget strictly smaller

Even with the exact future Gram, the coefficient one in PCP5 cannot be
replaced by a smaller universal coefficient using only arbitrary bounded
initial colors. Keep the old latent mass fixed in lag and equal to M*
(for example take w=0 in PCP1), and take the two spatial atoms at -a,+a
with colors 1 and 2, spatial observation variance
c a², and the fixed rational velocity observation. Their initial entropy
excess E0 is a positive constant independent of a by spatial rescaling.

For every fixed lag l>0, the future Gram has nondegenerate spatial
smoothing almost surely. As a decreases to zero the two observed atoms
coalesce in total variation, so their entropy excess E_a(l) tends to
zero. It is bounded between zero and E0 by data processing. At fixed
h, dominated convergence in the exponentially weighted lag integral
gives

    (1/h)integral_0^infinity exp(-l/h)E_a(l)dl ->0.

Here the old denominator is constant, so D=0. Applying PCP5 to the full
positive lag axis, its exponentially weighted boundary vanishes and
therefore

    integral_0^infinity exp(-l/h)mathcalL_(L_l)(U_a)dl ->E0. (PCP6)

All pairs have bounded finite masses and ratio in [1,2]. Thus entropy
can be consumed at arbitrarily small l where the aging factor is near
one. A strict physical gain needs more than the frozen-cohort primitive
and exponential discount by themselves. This countertest is not the
special old/recent source process and does not refute a signed estimate
using that process's additional structure.
