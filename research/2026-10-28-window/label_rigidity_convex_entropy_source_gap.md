# Positive convex velocity sources and the mass-coordinate renormalization gap

Date: 2026-10-28. Author: /root/label_rigidity.
Status: exact actual-law identities and a checked limitation of an external
pressureless-Euler route. No source-to-monotone-piece theorem is claimed.

## CEV1. More than the quadratic source is available

Consider the actual one-dimensional bounded-jump law with compact initial
phase data used in NVC/TBR. Let eta be a C2 convex real function with
bounded second derivative (quadratic eta is allowed). The stable upper
bound and bounded jump radius make

    B_eta(t)=integral [eta(V_(t-)+w)-eta(V_(t-))-eta'(V_(t-))w]
                                                    K_t(w)dw

finite. Convexity gives B_eta>=0 pathwise. Evenness identifies this with
the centered velocity generator, without a remaining first-order drift.
For compactly supported smooth tests psi(t,x), Itô's formula and moments
therefore give the exact distributional identity

    partial_t mu_eta + partial_x j_eta = S_eta >=0,
    mu_eta(dt,dx)=dt E[eta(V_t)delta_(X_t)(dx)],
    j_eta(dt,dx)=dt E[V_t eta(V_t)delta_(X_t)(dx)],
    S_eta(dt,dx)=dt E[B_eta(t)delta_(X_t)(dx)].             (CEV1.1)

The martingale and finite-variation terms are integrable after routine
localization; bounded jumps and compact initial data provide all required
velocity moments. Smooth convex functions of polynomial growth are also
allowed when the corresponding finite moments are used. For eta(v)=v^2,

    a_* rho <= S_eta <= a^* rho,

with exactly the positive constants of TBR1.1 and unweighted projected
occupation rho. For affine eta the source vanishes.

If an initial tag I is exactly visible from (t,X_t), both tagged current
families and their source measures satisfy, for the same actual binary chi,

    mu_eta,1=chi mu_eta,  j_eta,1=chi j_eta,
    S_eta,1=chi S_eta,                                  (CEV1.2)

and similarly for tag zero. These are measure identities before spatial
observation. No receiving kernel has been replaced by a label-conditioned
surrogate.

## CEV2. What whole monokineticity would imply

If the ENTIRE occupation additionally obeys V=b(t,X) almost everywhere,
then (CEV1.1) becomes the full family

    partial_t[rho eta(b)]+partial_x[rho b eta(b)]=S_eta>=0. (CEV2.1)

The mass and momentum members are equalities with zero source, while the
quadratic member has source at least a_* rho. Reversing physical time and
velocity changes this to a dissipative pressureless-Euler family for every
convex velocity entropy, with strictly negative quadratic production on
the whole reversed occupation.

This is a genuine stronger consequence than positivity of the moment
matrix or the first two divergence equations. The free COG/SOC ridge
examples have zero source for every eta and do not reproduce it.

The word ENTIRE cannot be dropped: if monokineticity is known only on the
singular part of rho, restricting the distributional divergence to that
carrier is not justified. Flux from the complementary part can create a
source on the carrier. The branching example BGD makes this failure visible:
positive production on its waiting spatial atom is carried into moving
absolutely continuous occupation. An additional source-localization theorem
would be needed for such a restricted argument.

## CEV3. A primary-source check does not supply the missing theorem

Two plausible external routes were checked on 28 October 2026:

1. J. A. Carrillo and S. T. Galtung, Equivalence of entropy solutions and
gradient flows for pressureless 1D Euler systems, Mathematische Annalen
395, article 93 (2026), DOI 10.1007/s00208-026-03522-5,
https://link.springer.com/article/10.1007/s00208-026-03522-5 .
The introduction, Section 4.2, and Theorems 5.5--5.6 were inspected.
Their entropy solution uses a scalar equation for cumulative mass with
a prescribed Lagrangian flux and the corresponding Oleinik E-condition.
The cited direct pressureless uniqueness classes instead assume an
appropriate one-sided velocity condition. Neither premise has been
derived from (CEV2.1).

2. E. Marconi, The rectifiability of the entropy defect measure for Burgers
equation, Journal of Functional Analysis 283(6), 109568 (2022),
https://cvgmt.sns.it/paper/4648/ and the author's primary manuscript at
https://www.research.unipd.it/retrieve/e45f532a-591d-4e29-bfd1-4559cd1f226d/M-Rectifiability-JFA.pdf .
Its stated result concerns bounded weak solutions of the scalar Burgers
equation whose entropy productions are measures. The pressureless
measure-valued pair (rho,b) has not been reduced to that scalar equation.
Thus its defect rectifiability cannot be imported into the present carrier.

These are scope checks, not evidence that either theorem fails in its own
setting. In particular no sticky-particle selection or Oleinik bound may
be silently imposed on the actual martingale law.

## CEV4. The precise mathematical obligation

The promising extra input is the whole positive convex-source family
(CEV1.1), not merely a small observed covariance. A useful new theorem
would show that the positive source, or a positive part of it, is carried
by phase-space pieces satisfying one of MRE's finite one-sided inequalities,
or would justify a cumulative-mass renormalization strong enough to give
an equivalent conclusion.

The known first-order moment/convex-potential identities alone do not give
such pieces: COG already refutes that claim. Even the dissipative sign in
reversed time does not identify the prescribed cumulative-mass flux without
an additional chain rule. The exact missing link is therefore a
source-sensitive renormalization or geometry result. None is proved here.

