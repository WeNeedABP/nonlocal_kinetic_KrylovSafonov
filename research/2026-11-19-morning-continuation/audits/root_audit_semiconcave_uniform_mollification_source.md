# Root review of SCM32

Date: 19 November 2026 UTC. Reviewer: `/root`.
Source: `../notes/alternative_semiconcave_uniform_mollification_source.md`,
Git blob `b4c68977385d1d6a635f03053c869feba41cf9d7`.
Verdict: **NO_GAP_FOUND in the all-order source approximation lemma.**
The actual-law estimate is conditional on the legitimate passage stated
in Section 5; this review does not remove that premise or establish
original-contact overlap.

The reviewer read the complete note and independently checked the main
new bound. For a=delta_w^2 U under compatible averaging, the two identities
for E|a|-|Ea| give respectively the bounds 4 A_Q |w|^2 and 4V. The
square-root metric inequality at the two literal receivers and sender
gives the third bound with eta(sqrt V+eta+sqrt(A_Q)|w|). The 4V bound
is essential on the full stable tail; a linear receiver majorant there
would not be integrable at orders at most one.

Under |w|=sqrt(V/A_Q)s and q=eta/sqrt V, the inner integral is bounded
by q^(1-sigma/2). The outer integral has respectively the powers
q^sigma, q log(1/q), and q in the three ranges split at sigma=1.
Thus beta=min(sigma,1-sigma/2) and
theta=(2-sigma-beta)/2 give exactly the stated height and eta powers.
For V<eta^2 the first two bounds alone give the remaining case. In
particular theta is positive and strictly below one for every fixed
0<sigma<2.

Compatible translation has time derivative a_v in its spatial component.
This exactly changes the material velocity v into v+a_v, so both T and
the physical paired velocity differences commute with the averaging.
The sign of the extremal Jensen defect is positive r G_eta/2, as in
SCM12. Phase semiconcavity supplies the local Hessian-measure L1 bound
needed at small marks; the stated subcritical growth supplies the full
large-mark Fubini bound. The original contact residue remains averaged,
not evaluated at the unshifted center.

At a fixed classical stage, the assumed local time Lipschitz bound and
phase convolution yield an absolutely continuous time derivative with
continuous phase representatives for almost every time. The averaged
source therefore extends from phase almost everywhere to every phase
at those times. Removing a null set of physical times is legitimate
under any dt occupation; no phase-density premise is being inserted.

The regularized row pays its explicit integrable epsilon source for
sigma<kappa<2. Jensen for the sublinear height power gives SCM16 on
the actual stopped law, with literal exit values retained. Replacing
the affine source by its terminal upper bound and integrating the
scalar comparison gives SCM17. At a genuine zero of U, smoothing costs
eta^2 at birth; it does not preserve exact zero birth.

This is a real strengthening of the cited local Lp residual conclusion
within its specified nonnegative compatible-envelope class. It proves
no generic regularity of all original rows, and no contact-image or
immutable-color conclusion without an additional argument.
