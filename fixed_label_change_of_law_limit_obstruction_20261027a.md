# A fixed visible label can be lost in a weak limit of equivalent laws

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete elementary auxiliary derivation; separate audit requested.
This is a measure-theoretic diagnostic, not an admissible kinetic
counterexample and not a refutation of the target Hölder estimate.

Motivation: LSP constructs an actual kinetic law with a nontrivial Borel
label I=chi(t,X_t) almost everywhere in observation time. Every absolutely
continuous finite-channel modification preserves that exact path property.
Passing to a weak limit of increasingly strong modifications is a separate
step. The example below shows that even a FIXED chi, equivalent laws, and
a power-law Gaussian information trace under the reference law do not by
themselves justify that step. It also records a precise sufficient condition.

Inputs:

- `limiting_spatial_label_partition_20261027a.md`, frozen blob
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0` (LSP).
- `sharp_profile_testing_channel_removal_20261027a.md`, frozen blob
  `ccecb74f87b8266b7c765b329549250ba84bb4ab` (TCR).

## FLO1. One fixed reference law and one fixed Borel partition

Let I be a fair binary label. Independently choose a positive integer N
with P(N=n)=2^(-n), n>=1. Given N=n, let U be uniform on the finite grid

    {k 2^(-n): k=0,...,2^n-1}.

Set

    X=U+I sqrt(2) 2^(-2N).

All these positions lie in [0,1]. For I=0 they are rational and for I=1
they are irrational. Hence the FIXED Borel function

    chi(x)=1_{x is irrational}

satisfies I=chi(X) P-almost surely. Both conditional position laws have
full topological support on [0,1]. The label is nonetheless exactly visible.

## FLO2. The reference law has a power-law Gaussian trace

Let G be an independent standard Gaussian and put

    R_P(r)=E_P Var(I | X+rG).

For a positive integer M, form the two finite color cores consisting of
all atoms from levels n<=M. Any opposite-color pair has distance at least

    delta_M >= (1/3) 2^(-4M).                         (FLO2.1)

Indeed such a distance has the form

    |k2^(-m)-l2^(-n)-sqrt(2)2^(-2n)|,
    m,n<=M.

Multiplying by 2^L with L=max(m,2n)<=2M produces |a-sqrt(2)b|, where a
is an integer with |a|<=2^L and b=2^(L-2n) is a positive integer at most
2^L. Since a^2-2b^2 is a nonzero integer,

    |a-sqrt(2)b| >= 1/|a+sqrt(2)b| >= (1/3)2^(-L).

After rescaling this proves (FLO2.1). Coincidences within a single color
do not affect the estimate.

Use the nearest-core classifier. It is correct whenever N<=M and the
Gaussian displacement is less than delta_M/3. Therefore

    R_P(r) <= P(N>M)+P(|rG|>=delta_M/3)
           <= 2^(-M)+C r 2^(4M).                    (FLO2.2)

Taking M equal to the integer part of (1/5)log_2(1/r), and adjusting the
constant for larger r, gives

    R_P(r) <= C r^(1/5),       0<r<=1.              (FLO2.3)

Thus the example has a stronger reference trace than LSP's reciprocal
logarithmic bound. Its later failure is not caused by a poor reference
zero-noise trace.

## FLO3. Equivalent bounded-density modifications lose the fixed label

Let P_n=P(. | N=n) and epsilon_n=2^(-n). Define

    Q_n=(1-epsilon_n)P_n+epsilon_n P.

Then Q_n is equivalent to P, its initial binary masses remain exactly
one half, and

    dQ_n/dP=epsilon_n+(1-epsilon_n)2^n 1_{N=n}.       (FLO3.1)

Each density is bounded above and strictly positive, but its upper bound
grows with n. Under EVERY Q_n the very same identity I=chi(X) still holds.
If one works directly on the compact canonical state space
{0,1} x [0,1], the density is the conditional expectation of (FLO3.1)
given (I,X). It retains the same upper bound and positive lower bound.
Thus the example does not depend on retaining the latent N coordinate
in a noncompact state space; all the tagged laws are tight on one fixed
compact canonical space.

Under P_n the grid U converges weakly to the uniform law on [0,1], while
the color-dependent shift sqrt(2)2^(-2n) tends to zero. Thus the tagged
law (I,X) under Q_n converges weakly to

    Bernoulli(1/2) tensor Uniform[0,1].              (FLO3.2)

In that limit I is independent of X. Its conditional variance is 1/4,
and chi(X)=1 almost surely, so the original visible-label identity fails.

This example uses a single fixed reference law, a single fixed Borel
partition, full support for both reference branches, equivalent bounded-
density modifications, and a power-law reference Gaussian trace. Those
properties still do not permit label visibility to pass through their
weak limit when the density bounds are not uniform. It is a static
probability example, not a kinetic controlled process.

## FLO4. Sufficient conditions and quantitative trace transfer

For a changed law Q with dQ/dP=L<=M, the optimal reference estimator at
noise scale r is also an admissible estimator under Q. Therefore

    R_Q(r) <= M R_P(r).                              (FLO4.1)

For binary classification, thresholding the reference conditional mean
at one half produces an error at most 2 R_P(r). If only relative entropy
D(Q||P)=E_P L log L<=H is available, the binary relative-entropy inequality
for that error event gives

    Q(error) <= [H+log 2]/log[1/P(error)].            (FLO4.2)

To verify it, apply data processing to the event, with p=P(error) and
q=Q(error). Then

    H >= q log(q/p)+(1-q)log[(1-q)/(1-p)]
      >= q log(1/p)-log 2.

If the event has reference probability zero, absolute continuity makes
its changed-law probability zero as well. These bounds apply after
adjoining the same independent observation noise to both laws, since
the path likelihood is unchanged by that product extension.

More generally, suppose all Q_n are laws on one fixed Polish canonical
space, Q_n<<P, and their densities are uniformly integrable in L1(P).
Every weak limit of the Q_n is absolutely continuous with respect to P.
One proof takes a weak-L1 convergent subsequence of the densities by
Dunford--Pettis; its integral against every bounded continuous test
identifies the given weak limit as L P. Equivalently, uniform absolute
continuity and compact approximation yield the same conclusion.

It follows that a fixed P-almost-sure label property IS preserved under
such a weak limit. A uniform entropy bound E_P L_n log L_n<=C is a useful
sufficient condition, by the de la Vallee Poussin criterion. In contrast,
having a finite bound separately for each n gives no such conclusion,
as FLO3 demonstrates.

For time-dependent path labels, apply this observation on the canonical
space of tagged paths. The property

    integral_0^T |I-chi(t,X_t)|dt=0

is measurable for Borel chi and is P-almost sure. Absolute continuity of
the limiting path law then preserves exactly the dt-a.e. assertion. No
continuity of chi is needed under this sufficient condition.

## FLO5. The exact cutoff cost in the finite-channel construction

TCR's no-selected-jump law has density

    L=exp(qT)1_{L_T=0}.

Since the selected count has deterministic intensity q, its zero-event
probability is exp(-qT), as also follows from the martingale density.
The relative entropy is therefore exactly

    D(Q||P)=qT.                                     (FLO5.1)

Suppressing a fixed fraction of all stable jumps above epsilon gives
q_epsilon comparable to epsilon^(-sigma). On a fixed positive horizon,
both the upper likelihood bound and this entropy cost consequently
diverge as epsilon tends to zero. Uniform trace transfer or uniform
absolute continuity does not follow from that construction alone.

The exact spatial-label theorem remains useful: each FIXED admissible
finite change of law preserves its zero deficit. To replace the changed
laws by a deterministic, Gaussian, or small-jump limit, one must still
prove either a uniform absolute-continuity condition, a uniform noisy-
label trace at the relevant scale, or another direct measurable-set
argument. The elementary diagnostic above neither proves nor disproves
the existence of the kinetic partition whose exclusion would close LSP.
