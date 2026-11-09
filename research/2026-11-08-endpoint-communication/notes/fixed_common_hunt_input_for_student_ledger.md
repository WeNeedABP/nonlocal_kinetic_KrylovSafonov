# The original-law Student ledger accepts the common pointwise Hunt family

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: FOS.
Status: **verified hypothesis transfer between the stated auxiliary
results; independent audit requested.** No new Markov uniqueness,
uniform Feller modulus, or communication estimate is asserted.

## 1. The exact input needed by OSW

The proof of OSW/VSW after the physical law is fixed uses the following
properties on the finite strip [0,3]:

1. One actual kinetic law Q with pure-jump velocity, zero symmetric
   truncation drift, and an even row in a fixed positive structural
   interval.
2. The unchanged initially tagged law, with both tag masses bounded
   below and the prescribed near-bit field values.
3. A common continuous field U_alpha and its clipped process
   F=clip_[0,1]U_alpha(t,Z_t)=F_0+M^F+B^F, where B^F is continuous
   predictable BV and the complete martingale bracket is retained.
4. Uniform phase moments and the native estimate

       sup_(t<=3) E|F_t-I|
          +E TV(B^F;[0,3])+E[M^F]_3<=C delta_alpha,
       delta_alpha->0.                                (FOS1)

These are all the physical-law inputs to the source split, live
variance identities, coarse overlap of the independent joint copy,
and actual fine common-field trace. In particular the proof does
not subsequently require the original TSC raw representation
U=martingale-(1-2I)A.

The unchanged-law implementation is essential for this observation:
it splits channels from Q but does not add a row perturbation that
would require a separate new-law curvature-margin proof.

## 2. FPR supplies these inputs on one fixed strip

Read in full the frozen FPR candidate

    pointwise_folded_pucci_row_native_realization.md,
    7c1ff7b4ed5a69584c75f81e158f04698308def3.

It supplies, for fixed alpha and fixed finite horizon 3, one common
strong Markov Hunt phase family from every birth with the explicit
pointwise row

    q_epsilon(t,z,w)
      =(Lambda+lambda)/2
          -(Lambda/2)psi(delta_w^2 d(U_alpha)(t,z)/
                              [epsilon(t)min(|w|^2,1)]),
    psi(a)=a/sqrt(1+a^2),       d(u)=min(u,1-u).

At every nonzero mark,

    lambda/2<=q_epsilon<=Lambda+lambda/2.               (FOS2)

The row is independent of the immutable tag and of hidden past
history. For fixed alpha and nonzero mark it is continuous in
phase and time. Mix the original prescribed initial (Z_0,I) law
through this ONE phase family.

FPR18 gives precisely the common clipped-field BV, full bracket,
and fidelity estimate FOS1, with

    delta_alpha=D_alpha(3)+int_0^3 eta(t)dt.

With FPR's choice epsilon(t)=alpha^2/(1+t)^2, this is

    delta_alpha=O(alpha)+O(alpha^2).                    (FOS3)

The raw source is controlled through FPR's folded supermartingale
and raw BV ledger. It need not have the original immutable-tag
TSC decreasing-drift form. The proof here uses FPR18, not an
unproved identification of those two source decompositions.

The bounded row gives the required actual phase moments. The
initial tagged law is unchanged, and the fixed-alpha continuous
field and actual terminal path give the common-field fine trace.
All four physical-law inputs of Section 1 therefore hold.

## 3. Split the two channels without changing the Hunt law

Apply OSW to this fixed Q with

    lambda_q=lambda/2,         Lambda_q=Lambda+lambda/2.

Choose the two pure additive source amplitudes so that

    f_p p_H^+ + f_G Gamma_H <= lambda_q nu/2
                                      =lambda nu/4.

The residual row is then

    k_(t,tau)=q_epsilon(t,Z_(t-),w)
                    -[f_p p_H^+ + f_G Gamma_H]/nu,
    k_(t,tau)>=lambda/4.                               (FOS4)

Choose the genuine copy amplitude A and the absorbed reference A_*
strictly below lambda/4, as in OSW7. Both sources are true disjoint
subchannels of the EXISTING Hunt law. Their marks do not change
that law, its common phase continuation, its exit values, or its
native source.

The complete physical field energies still partition exactly as
in OSW8 and sum to the original FPR bracket. Thus VSW28 and
OSW9 hold with error O(delta_alpha), and CRP's conditional
Gronwall criterion uses this same delta_alpha.

No source-preservation theorem for an added physical row is
needed. In particular this transfer does not use FSA to add
sources and does not silently borrow a TSC-specific drift margin.

## 4. What is now common, and what still differs

At every copy horizon, the physical population is the same

    mu_t=Law_Q(Z_t, I, F_t),

and the original coefficient covariance is literally

    Cov(F_t,q_epsilon(t,Z_t,w)|O_j).

The deterministic channel subtraction leaves it invariant, as
in OSW6. The physical generator is a single common pointwise
phase row, and the Q continuation at a given phase is the same
for either initial tag.

This does not make the conditioned receiving representatives
in PSR/HAR common across field labels. Conditioning on different
labels under a mixed observation can still produce different
eta_y. Their exact finite-mark covariance in VSW30 remains the
unpaid term.

Nor does fixed-alpha continuity of q_epsilon provide a uniform
modulus as alpha decreases. A coefficient potential differentiating
that row in physical time must still justify and pay its work.
The common Hunt family makes such a future test more concrete;
it is not itself a quantitative overlap estimate.

## Provenance and scope

This note transfers the explicit FPR18 hypotheses into the already
proved unchanged-law OSW/VSW mechanism. It does not independently
re-prove the FPR all-birth selection. That source has its own
separate audit scope.

Frozen ledger inputs:
OSW ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171;
VSW 83abcf0a852fb2d5de3db0c0ee7b8052f577771f;
CRP 3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5.

The strongest current interface is therefore an all-order
two-source Student entropy reduction on one fixed common
pointwise Hunt law, with O(alpha)+O(alpha^2) native error,
and a single exact receiving-covariance obligation. The
unrestricted target remains unresolved.

