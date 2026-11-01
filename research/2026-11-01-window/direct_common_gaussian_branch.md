# A common scalar Gaussian branch of the same actual jump law

Date: 2026-11-01. Author: `/root/direct_route`.
Status: exact causal marking lemma. This is not independence of the
physical path from the residual dynamics, and it supplies no temporal
entropy comparison by itself.

Assume an existing pure-jump actual law has predictable compensator
k_z(w)|w|^(-d-sigma)dw dt, with lambda<=k_z<=Lambda and k_z even.
Write alpha=sigma/2 in (0,1), and use DGC's constants and scalar
covariance-q Gaussian density gamma_q.

## CGB1. Direct lower-kernel extraction

At each actual nonzero jump w, independently of previously supplied
auxiliary uniforms, assign the common branch with conditional probability
lambda/k_z(w). This is a probability in [0,1]. Its marked compensator is
exactly

    lambda |w|^(-d-sigma)dw dt.

The complementary marked compensator is
(k_z(w)-lambda)|w|^(-d-sigma)dw dt. No physical jump or endpoint is
changed. Using DGC1 to attach direction and scalar Gaussian clock marks
to the common branch gives its compensator

    lambda C_(d,sigma) dt u_d(dtheta)
                          q^(-1-alpha)dq gamma_q(r)dr,
    w=r theta.                                          (CGB1)

This deterministic marked compensator identifies the common branch
as a Poisson random measure in the causal enlarged filtration, first
on finite clock sets and then by exhaustion. Its Gaussian endpoint at
each selected (theta,q) atom is independent of the pre-atom past and
has exactly the common scalar law gamma_q. The residual endpoint law
can depend on all previous common-branch outcomes. Thus this is a
common Gaussian jump branch, not an independent additive Gaussian
summand of the final physical endpoint.

## CGB2. Extraction from DGC's normalized deterministic clock

If the DGC reparametrized clock is already in use, its full endpoint law
is p_(z,theta,q)(r)=k_z(r theta)gamma_(Q_z)(r)/a_z(theta,Q_z), with

    a q<=Q_z<=b q,
    a=lambda^(1/alpha), b=Lambda^(1/alpha).

For every r,

    p_(z,theta,q)(r)>=eta gamma_(a q)(r),
    eta=(lambda/Lambda)sqrt(a/b)>0.                     (CGB2)

The lower Gaussian comparison follows because Q_z>=a q makes its
exponential ratio at least one, while its prefactor is at least
sqrt(a/b). Therefore

    p_(z,theta,q)=eta gamma_(a q)+(1-eta)h_(z,theta,q),

where h is a normalized even nonnegative density when eta<1. If eta=1
the full endpoint law already is that Gaussian. On the existing marked
law one realizes this split by adding a branch mark whose conditional
success probability, given the endpoint r, is
eta gamma_(a q)(r)/p_(z,theta,q)(r). Its branch compensator is the
deterministic DGC clock intensity times eta gamma_(a q)(r)dr.

Both constructions provide genuine common-variance Gaussian branches.
The direct lower-kernel extraction has the simpler exact coefficient
lambda; the normalized-clock version is useful when retaining DGC's
full event clock is part of a previously fixed bookkeeping scheme.

## CGB3. Exact scope for using the scalar heat-gain theorem

For predictable pre-jump weights, the branch transition acts by common
rank-one Gaussian convolution on their measure pair. For terminal Doob
weights, however, post-jump terminal expectations can depend on the
Gaussian endpoint through later accepted births. Integrating that
endpoint into an incoming pair then retains the signed future response
identified in MHI. The branch marking removes state dependence of the
Gaussian row; it does not remove that future-weight dependence.

Likewise, a Gaussian branch at a later physical time acts in an oblique
direction when viewed from an earlier time. CGB does not identify its
earlier prior with the current physical prior or compare their entropy
productions. Those remain separate obligations.
