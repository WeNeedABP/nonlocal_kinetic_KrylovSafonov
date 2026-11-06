# Factorized kernels: a same-physical-time phase comparison

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary theorem with written proof, self-checked; separate audit requested.

FKC's random clock comparison implies a same-time bounded phase-space
coupling, and hence total variation continuity AFTER an independent
Gaussian observation. No BV or continuity of the spatial clock factor
is needed. This strengthens the interval-occupation comparison in a
specific actual-time direction; it does not assert unsmoothed total
variation or compare the physical-clock-conditioned priors used by FCE.

Complete inputs read: FKC `factorized_kernel_clock_comparison_20261026.md`
(768c061ff4ba79bef0c1d1d5e7eccad9b08e53f4), WRT
`weighted_spatial_occupation_translation_20261026.md`
(0e57db429d73a893c02151adaee5501828eb7fd6), and TCG
`two_clock_gaussian_smoothing_20261025b.md`
(861db9db54b33cb30c83610f8904eae8525c6709).

## STP1. Setting and statement

Use FKC's existing nonexplosive autonomous scalar reference velocity
process V_s, started at a common |v_*|<=R_0, with zero symmetric-truncation
drift, no continuous martingale part, and predictable even jump density
bounded between lambda |w|^-1-sigma and Lambda |w|^-1-sigma,
0<sigma<2. Existence is assumed exactly as in FKC; it is not manufactured
for an arbitrary raw rough kernel here.

Let the spatial factor c(x) be Borel, with fixed 0<c_min<=c<=c_max.
Define phi(x)=integral_0^x c(z)dz, g(y)=1/c(phi^-1(y)), and for two
initial positions x_i set

    Y_s^i=phi(x_i)+integral_0^s V_rdr,
    t_i(s)=integral_0^s g(Y_r^i)dr,    tau_i=t_i^-1,
    X_t^i=phi^-1(Y_(tau_i(t))^i),    W_t^i=V_(tau_i(t)).

These are FKC's actual marginal laws for K(x,v,w)=c(x)k(v,w).
Fix T<infinity and suppose the established FKC clock estimate is

    E sup_(t<=T)|tau_1(t)-tau_0(t)|<=C_T |x_1-x_0|^theta.       (STP1.1)

FKC3.1 provides theta=kappa/(2kappa+kappa/sigma+2+sigma)>0.
Any independently proved stronger clock exponent can be used unchanged.
Put

    beta=min(sigma/(1+sigma),1/sigma),
    rho((x,v),(x',v'))=min(1,|x-x'|+|v-v'|).

Then for |x_1-x_0|<=1,

    sup_(0<=t<=T) E rho((X_t^1,W_t^1),(X_t^0,W_t^0))
                         <=C_T |x_1-x_0|^(theta beta).         (STP1.2)

The supremum is OUTSIDE the expectation. No uniform pathwise-distance
bound is asserted: time shifts of a jump path need not be uniformly close.
The joint physical-time coupling need not be co-adapted and is not used
as one. All martingale arguments below use the original common
OPERATIONAL filtration.

## STP2. The two inverse clocks are stopping times

For fixed physical t, tau_i(t) is a stopping time in the reference
operational filtration, because

    {tau_i(t)<=s}={t_i(s)>=t},

and t_i(s) is adapted and continuous. Also 0<=tau_i(t)<=c_max T=:S.
Thus a=min(tau_0(t),tau_1(t)) and b=max(tau_0(t),tau_1(t)) are bounded
stopping times in that SAME operational filtration. Put

    D_t=E(b-a)<=C_T |x_1-x_0|^theta.                            (STP2.1)

This is different from claiming that both physical paths have their
original compensators in a common physical filtration; FKC explicitly
does not assert that stronger, unnecessary property.

## STP3. Stable increment control on the random operational interval

For every r>0, count jumps larger than r/4 on (a,b]. Their expected
number is at most C r^-sigma E(b-a). The compensated martingale of
increments of size at most r/4, restricted to this stopped interval,
has expected quadratic variation at most
C r^(2-sigma) E(b-a). Symmetry removes the drift at this cutoff.
On the event with no larger jump, a velocity displacement larger than
r requires this martingale to exceed r. The stopped Doob inequality gives

    P(|V_b-V_a|>r)<=C D_t r^-sigma.                            (STP3.1)

The bound is capped by one. The compensator uses the predictable
indicator 1_(a<s<=b), and retains all endpoint-triggering jumps.
No independence of b-a from the path is needed. No first moment of
the large jumps is assigned when it is unavailable.

Integrating the tail for r in (0,1) gives, for 0<D_t<=1/2,

    E min(1,|V_b-V_a|) <=
        C D_t,                         0<sigma<1,
        C D_t log(e/D_t),                   sigma=1,
        C D_t^(1/sigma),                    1<sigma<2.         (STP3.2)

This is stronger than first bounding the probability of a large random
clock gap and then using a deterministic time window.

## STP4. Position comparison uses the bounded metric and a velocity tail

Write Delta=phi(x_1)-phi(x_0), with |Delta|<=c_max |x_1-x_0|.
The two operational positions differ only by Delta, so

    |Y_(tau_1(t))^1-Y_(tau_0(t))^0|
       <=|Delta|+(b-a) M_S,   M_S=sup_(s<=S)|V_s|.             (STP4.1)

The standard large-jump/small-martingale split used in WRT2 proves
P(M_S>R)<=C_S R^-sigma for R>=2(R_0+1). Since phi^-1 is uniformly
Lipschitz, for every such R,

    E min(1,|X_t^1-X_t^0|)
                  <=C[|x_1-x_0|+R D_t+R^-sigma].              (STP4.2)

This uses (b-a) M_S only on M_S<=R and the trivial bound one on its
complement. It does not use an unavailable moment of M_S or a false
independence between the velocity maximum and the clock gap.
Take R comparable to max(2(R_0+1),D_t^-1/(1+sigma)) to obtain

    E min(1,|X_t^1-X_t^0|)
                  <=C[|x_1-x_0|+D_t^(sigma/(1+sigma))].       (STP4.3)

The D_t=0 case follows directly from coincident inverse clocks.
Combining (STP3.2) and (STP4.3) gives
E rho<=C[|x_1-x_0|+D_t^beta]. At sigma=1 the velocity cost
D_t log(e/D_t) is bounded by C D_t^(1/2), so no logarithm remains in
this final phase bound. For larger D_t the trivial bounded metric
suffices. Inserting (STP2.1), with theta beta<1, proves (STP1.2).

## STP5. Gaussian observations give actual same-time total variation

Let mu_t^i be the UNCONDITIONAL physical law of (X_t^i,W_t^i).
For any positive covariance matrix Sigma, Gaussian translation and the
fundamental theorem of calculus give

    ||N_Sigma(. -z)-N_Sigma(. -z')||_1
       <=C min(1,|Sigma^-1/2(z-z')|)
       <=C max(1,||Sigma^-1/2||) rho(z,z').

Mix this inequality using the actual coupling from STP1. For each
physical t, and uniformly over 0<=t<=T,

    ||mu_t^1*N_Sigma-mu_t^0*N_Sigma||_1
       <=C_T max(1,||Sigma^-1/2||)
                             |x_1-x_0|^(theta beta).          (STP5.1)

If Sigma=2a C_h is the independent stable copied covariance and a is
in a fixed positive compact interval, TCG3's two-interval argument also
gives E||C_1^-1/2||<infinity. Kinetic scaling therefore yields for 0<h<=1

    E_copy ||mu_t^1*N_(2aC_h)-mu_t^0*N_(2aC_h)||_1
       <=C_T min(1,h^(-1-1/sigma)
                             |x_1-x_0|^(theta beta)).         (STP5.2)

The harmless numerical upper bound two is absorbed into C_T. The copied
covariance is independent of the actual pair and can be revealed as
part of this Gaussian observation.

For an initial binary population label with any fixed mixing weights,
its posterior variance after observing this Gaussian-smoothed physical
state is bounded by a constant times the L1 distance in (STP5.1).
Indeed the binary formula is a weighted integral of
(p_1-p_0)^2/[(1-pi)p_0+pi p_1], which is bounded by a constant times
integral|p_1-p_0|. Thus the corresponding coarse initial-label information
has a positive-power same-time bound in this subclass.

## STP6. Exact limitations for the clock research

This is an actual-time comparison, not merely an interval-occupation
bound. It is nevertheless only a bounded phase metric before Gaussian
smoothing, and does not compare arbitrary bounded unsmoothed solution
tests. It requires scalar factorization c(x)k(v,w), an autonomous reference
kernel, a common initial velocity, and the existing FKC reference law.
No general time-dependent or spatially changing radial shape is covered.

Most importantly, mu_t^i in STP5 is UNCONDITIONAL. Revealing an entire
physical actual-clock history may add information about the population
label and changes the conditional priors. FCE explicitly uses those
clock-conditioned priors, so (STP5.2) is not silently substituted for its
unpaid coefficient/color Hessian estimate. The result supplies a concrete
same-time control for the factorized mechanism and a rigorous test of
frozen coding examples, while that conditioning interface and the full
nonfactorized target remain open.
