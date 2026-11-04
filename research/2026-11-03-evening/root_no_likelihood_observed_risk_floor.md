# Polynomial observed-risk floors without a common-feedback likelihood cost

Date: 2026-11-04. Author: `/root`.
Status: complete auxiliary theorem; independent reconstruction requested.
Abbreviation: ORF.

The final quiet potential-proposal interval in OJC/OAI does not use
equality of the two tagwise feedback rows. Its additive submeasure is
uniform over every incoming phase in one compact set. Applying that
construction separately to the literal tagwise finite-rate mimics
removes the likelihood action from SOC's deterministic-terminal
component criterion. Optimizing its paid quadratic completion error
gives the following Gaussian-observed risk floors. These are positive
auxiliary estimates, not a resolution of the sharp-profile problem.

## ORF1. Actual populations and the observed error

Fix 0<sigma<2, dimension d, a finite time interval with terminal
time T in [T_-,T_+], T_->0, and an actual upper/lower stable kinetic
law P with arbitrary predictable increment-even multiplier in
[lambda,Lambda]. The immutable bit I has balanced probabilities;
its joint initial phase law has compact support in a fixed set.
Different retained histories and different effective tagwise rows
are allowed. Constants depend on these fixed parameters.

For 0<=h<=H fixed define Y_h=X_T+hV_T. Let G be an independent
standard d-dimensional Gaussian and let R_a(h) be the Bayes error
for reading I from Y_h+aG, where 0<a<=1. This definition uses the
ACTUAL original tagged laws. Gaussian convolution supplies positive
observed densities even when the unobserved distributions are singular.

Choose a measurable Bayes classifier B_a(y) in {0,1}, and set

    F_a(y)=E[B_a(y+aG)].

Then F_a is smooth, takes values in [0,1], and

    ||D^2 F_a||_infinity<=C_d a^(-2),
    E_P |F_a(Y_h)-I|=R_a(h).                         (ORF1)

The second identity is exact: for either binary tag, its absolute
loss is linear in a [0,1]-valued prediction, so the independent
Gaussian average can be moved outside that loss. No regularity of
the Bayes classifier is assumed.

## ORF2. Actual small-only completion and tagwise finite-rate mimics

Use SOC to keep every original mark and add the missing intensity
Lambda-k ONLY on |w|<=r, 0<r<=1. The completed actual law Q^r has
the original stable interval, a deterministic row Lambda on that
core, and the original hidden-history row above r. Its added velocity
martingale M is centered conditionally on the entire original history.
For the outgoing coordinate the error is

    Delta Y_h=integral_0^T M_t dt+h M_T,
    E[|Delta Y_h|^2 | original history]<=C_(T,H) r^(2-sigma).

Taylor's formula and binary linearity therefore give

    E_(Q^r)|F_a(Y_h^r)-I|
            <=R_a(h)+C a^(-2)r^(2-sigma).             (ORF2)

The complete deterministic baseline is

    a_0^r(w)=Lambda 1_(|w|<=r)+lambda 1_(|w|>r).

The remaining nonnegative row is bounded by Lambda-lambda on
S_r={|w|>r}, which has finite stable measure. CFB's tagwise
conditional-row construction supplies two literal additive-baseline
plus finite-proposal Markov laws, with the same joint initial data
and exactly the same tagged ONE-TIME marginals as Q^r. Their potential
rate can be bounded by M_r<=C r^(-sigma). The remainder's unbounded
mark support is harmless: its total rate is finite and every proposal
is one finite mark. No first absolute velocity moment is needed.

This passage is used ONLY at the deterministic terminal time T.
One-time marginal preservation would not authorize transferring an
arbitrary stopping-clock joint distribution from Q^r to a mimic.

## ORF3. The common component does not require a common feedback row

Consider these two tagwise mimics separately. Uniform upper-stable
moments put at least 3/4 of EACH tag's phase law at T-s in the same
fixed compact set, for s=c_0/(1+M_r). Their feedback rows may differ
arbitrarily. In each literal construction, the independent potential
proposal clock has no points during [T-s,T] with probability
exp(-M_r s)>=exp(-c_0). On that event the last interval is the same
deterministic additive baseline, independently of its incoming phase.

OJC's additive one-jump spatial submeasure is common to EVERY such
compact incoming phase. OAI proves the corresponding outgoing
submeasure with mass c s(h+s)^sigma. The same submeasure therefore
occurs in BOTH tagwise endpoint laws. There is no subsequent dynamics
through which a spatial-only overlap must be propagated.

For every common Borel [0,1] terminal readout F, balanced binary
linearity now gives, on the completed endpoint marginals themselves,

    E_(Q^r)|F(Y_h^r)-I|
                 >=c r^sigma(h+r^sigma)^sigma.       (ORF3)

There is NO conditional-row likelihood action in this comparison.
Such an action is still relevant to CFB's different close-anchor
modulus for one common feedback. The weak compact-anchor component
used here is uniform over the two distinct feedback rows already.

Combining (ORF2) and (ORF3) gives the unconditional observed-error
constraint

    R_a(h)+C a^(-2)r^(2-sigma)
                 >=c r^sigma(h+r^sigma)^sigma,
                       0<a,r<=1, 0<=h<=H.            (ORF4)

## ORF4. Optimize the paid error in the ranges where its power suffices

First take h=0 and put p=sigma(1+sigma). If

    2-sigma-p=2-2sigma-sigma^2>0,
    equivalently 0<sigma<sqrt(3)-1,

choose r=kappa a^(2/(2-sigma-p)), with a fixed sufficiently small
kappa>0. The two terms r^p and a^(-2)r^(2-sigma) have the SAME power
of a; the ratio of their coefficients is C kappa^(2-sigma-p).
It can be made less than half the lower-bound coefficient. Thus

    R_a(0)>=c a^[2sigma(1+sigma)/(2-2sigma-sigma^2)].   (ORF5)

For outgoing age h>=h_*>0 fixed, (ORF4) has right side at least
c_(h_*) r^sigma. When 0<sigma<1, the same optimization with
p=sigma and r=kappa a^(1/(1-sigma)) gives

    R_a(h)>=c_(h_*) a^[sigma/(1-sigma)],
                               h in [h_*,H].          (ORF6)

Constants absorb the fixed parameter choices; the statements hold
for all sufficiently small a and can be extended to 0<a<=1 by
decreasing the constant, using monotonicity of Bayes error under
additional independent Gaussian noise. At the critical orders or
above them the displayed quadratic completion estimate alone does
not yield these optimizations. No impossibility of stronger bounds
there is inferred.

## ORF5. Scope and the unresolved sharp-profile comparison

These lower bounds concern noisy observed errors for compact tagged
initial laws. They neither assert unobserved endpoint density nor
exclude singular terminal spatial distributions. The inherited
sharp-profile trace bounds decay logarithmically with 1/a, much more
slowly than the powers in (ORF5)--(ORF6). Both kinds of estimates can
therefore hold simultaneously. This calculation does not close that
gap and is not a counterexample to the exact target.

The relevant exact inputs are SOC
`defect_small_only_common_feedback_criterion.md`,
`c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38`; CFB
`defect_finite_annulus_common_feedback_bridge.md`,
`1117cb9c7606cb67a7e2d1c282634a66c776588b`; OJC
`defect_one_jump_common_feedback_spatial_overlap.md`,
`666f7db8ca258d4d48e317c5272a918585fd1b8a`; and OAI
`defect_outgoing_observation_communication_interpolation.md`,
`b36fdf7ac51bc6d10f082b8a3b68926d1d68f938`. OJC/OAI stated a common
feedback as a sufficient hypothesis; ORF3 explicitly reconstructs
the same proof under the weaker tagwise finite-proposal hypotheses.
The unrestricted Holder problem remains unresolved.
