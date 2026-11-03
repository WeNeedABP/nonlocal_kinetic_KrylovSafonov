# Source segregation in every dimension and its original-law mixture

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: auxiliary supplement to the independently audited BSS.
This is a measure calculation for actual first-source laws. It uses
no scalar moment chart and supplies no positive spatial overlap.

## SOT1. Arbitrary physical dimension

Let d>=1 and retain the full original increment-even stable lower
and upper bounds. For B>=1 choose

    Gamma_B(dw)=1_(|w|<B)dw/(omega_d B^d),
    j_B(w)=lambda_* B^(-sigma) Gamma_B(w),
    lambda_B=lambda_* B^(-sigma),                               (SOT1)

where omega_d is the volume of the unit d-ball and
lambda_*<=lambda omega_d/2. Then j_B is a finite deterministic
even channel below half the original lower row throughout its ball.
Its residual retains the uniform full lower and upper bounds.

Let beta_i be the two actual distinguished PREsource probability
measures on `(t,x,u)` from a common GSL slab, using this channel.
The receiving law is beta_i *_v Gamma_B. Write sigma_i^R for its
source `(t,x)` projection restricted to |u|<=R, with 0<R<B, and
epsilon_i for the paid original-U receiving L1 error against label i.
The Euclidean triangle inequality gives the exact common minorant

    beta_i^post >= (omega_d B^d)^(-1) sigma_i^R(dt,dx)
                                             1_(|v|<B-R)dv.

The Radon--Nikodym overlap argument of BSS2 now gives

    (sigma_0^R wedge sigma_1^R)(all)
                 <= [B/(B-R)]^d (epsilon_0+epsilon_1).          (SOT2)

No density of either spatial law is assumed. The same statement
with twice the right-side factor holds for the sum of receiving
squared errors. The full source-spatial overlap is at most SOT2
plus the two PREvelocity tails.

The actual weak-stable maximal tail in R^d and exact first-event
compensation give, just as in BSS10,

    beta_i{|u|>R}<=C R^(-sigma),                               (SOT3)

uniformly in B>=1 and the selected slab, from the corresponding
bounded or weak-sigma initial velocity hypothesis. All constants
may depend on d and the original structural data. The rare-channel
receiving cost remains C B^sigma Delta, since its RATE is SOT1.
Taking B=2R thus yields

    (sigma_0 wedge sigma_1)(all)
                    <=C[Delta R^sigma+R^(-sigma)],
    (sigma_0 wedge sigma_1)(all)<=C sqrt(Delta)                  (SOT4)

with R^sigma=Delta^(-1/2) and the fixed lower cutoff as in BSS.
The factor 2^d is fixed; no spurious B^d loss remains after the
common receiver volume is integrated. This is an all-dimensional
necessary condition, not an all-dimensional chart theorem.

## SOT2. Exact mixture with the ORIGINAL occupation on that slab

Fix B, h, and the common selected slab (s,t] contained in the
original macroscopic interval [a,b], of length T=b-a. Put

    k_h(r)=exp((r-s)/h),
    W_h=integral_s^t k_h(r)dr,
    z_h=integral_s^t k_h(r)lambda_B exp(-lambda_B(r-a))dr,
    p_h=z_h/(lambda_B W_h).                                    (SOT5)

Let P_i be the ORIGINAL law conditional on its initial label i.
Define the ORIGINAL time-position occupation probability

    m_i^h(dr,dx)=W_h^(-1) k_h(r) P_i(X_r in dx)dr,
                    s<r<=t.                                  (SOT6)

It has not been conditioned, tilted, or stopped. The first-channel
survival flag H_r is 1 when no B-event has occurred in (a,r).
Its probability under each label is the SAME deterministic value
exp(-lambda_B(r-a)). Predictable compensation shows that the
source-spatial probability of BSS/SOT1 is exactly

    sigma_i(dr,dx)
       =(lambda_B/z_h)k_h(r) E_i[H_r 1_(X_r in dx)]dr.           (SOT7)

Consequently there is a probability b_i^h such that

    m_i^h=p_h sigma_i+(1-p_h)b_i^h.                            (SOT8)

For p_h<1 its numerator is precisely the ORIGINAL occupation
weighted by 1-H_r. If p_h=1, the last term is zero and b_i^h can
be arbitrary. Nothing is asserted about its original postfuture.
The mixing coefficient is common to the two labels and satisfies

    exp(-lambda_B T)<=p_h<=1,
    1-p_h<=lambda_B T.                                       (SOT9)

In particular, with probability total variation defined as the
supremum over measurable sets,

    ||m_i^h-sigma_i||_TV<=1-p_h<=lambda_B T.                   (SOT10)

This is the exact source-to-original interface. No conditional
independence of the spatial state and the survival flag was used;
their dependence is retained inside the two mixture components.

## SOT3. Overlap transfer in both useful directions

The elementary minimum-of-densities inequalities applied to SOT8
give

    p_h (sigma_0 wedge sigma_1)(all)
        <=(m_0^h wedge m_1^h)(all)
        <=p_h (sigma_0 wedge sigma_1)(all)+2(1-p_h).             (SOT11)

Thus the SOT4 choice, for which lambda_B<=C sqrt(Delta), implies

    (m_0^h wedge m_1^h)(all)<=C sqrt(Delta).                    (SOT12)

This conclusion concerns an ORIGINAL occupation on a deterministically
selected common slab, with the explicit common time weight k_h/W_h.
It does not change the original generator. The slab and its weight
may depend on B, h, and the profile. No statement about every time,
every slab, or convergence of these changing classifiers is made.

Conversely an independently proved original-occupation lower bound
`(m_0^h wedge m_1^h)(all)>=c_*` would give

    (sigma_0 wedge sigma_1)(all)
                      >=[c_*-2(1-p_h)]/p_h                    (SOT13)

whenever the numerator is positive. Hence rare-source conditioning
would cost only its explicitly small survival error in such an
argument. The positive original overlap itself remains unproved.
The conditional overlap requirement is thereby reduced to an
ordinary actual-law overlap requirement, not established by fiat.

Growing B still makes the forced POSTvelocity large. SOT10 uses
only pre-event compensation; it supplies no uniform postvelocity
tightness, no fixed-channel limit, and no fixed-positive-time
ballistic approximation for the resulting source laws.

## SOT4. Precise provenance of the spatial-tag implication

The following saved arguments were read in full in their relevant
statement/proof sections before drawing SOT12:

* OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  blob `dff516979027fa63cb85d0d789f7e5fd17514f06`, sections OLU1--4.
  It already proves an original-row limit with a spatially readable
  nontrivial immutable label using capped finite-channel sampling.
* PST, `copy_original_profile_spatial_trace_poisson.md`, sections
  PST5--6. Its capped kernel-canceling receiver gives the uniform
  noisy spatial risk C[S^(-1/2)+sqrt(alpha)]. In particular its
  zero-noise limit already gives O(sqrt(alpha)) original spatial
  posterior risk in its sharp-family scope.

SOT12 is therefore not a first original-law spatial-tag theorem or
a first square-root risk rate. Its separate completed interface is
the EXACT mixture SOT8 for the actual GSL first-source law, together
with the all-dimensional common-ball overlap inequality SOT2.
This direct calculation needs the paid original endpoint L1 fidelity
and the original prevelocity tail; it does not use the sharp spatial
modulus or a spatial observation kernel. No graph closure or signed
entropy-work sign is added to the inherited conclusions.
