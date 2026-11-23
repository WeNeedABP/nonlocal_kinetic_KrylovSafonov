# Independent audit of the extreme native decision fine face

Date: 22 November 2026.
Reviewer: /root/proof_challenge.
Source: JFD35, exact Git blob
**e464489feb7334c92d9ae3ddd0171bf1a6dbb576**.
Dependencies read completely: NCF35
**6e9d78fadc0ca0422e358a267e57f2a5f27a593c** and ZBF35
**f406000a830a2ce23c582918ed7f6df7c1128edd**.
NCF was authored by this reviewer; its exact native constants were
reopened and checked for this audit.
Verdict: **NO_GAP_FOUND in the signed observation/fine-face scope.**

## 1. Exact extreme-decision algebra

At an own-color source (t,ell), the correct decision gives

    t sqrt(ell)+sqrt(ell)-2 sqrt(ell t)-R(1-t)
      =sqrt(ell)(1-sqrt(t))^2-R(1-t).

Since (1-sqrt(t))^2<=1-t, D2 follows. Changing to the opposite
decision adds exactly
(ell^-1/2-ell^1/2)(t-ell).
It vanishes when t=ell, so both-inactive sources require no
classification statement and still have the stated negative
gray contribution.

The nearest-set rule is Borel after a measurable tie choice.
For a source in one active set, a noise displacement smaller than
d_*/2 leaves it strictly closer to that set than to the other.
The nonsmooth extreme trial is legal in the variational formula
for sqrt entropy. Integrating the exact correct loss and bounded
wrong surcharge gives D4 for the ACTUAL prior and channel.
No regularity or absolute continuity of the prior enters.

The Gaussian coordinate union bound gives D5 with its displayed
factor 8n. It depends only on the maximal covariance eigenvalue.

## 2. The native distance has the stated H scale

NCF uses K=1/(16 alpha), H=c_phi K, and its actual active caps
lie entirely in the valid complete approximation box. The exact
unit modulus and the cap threshold give d_0^alpha>1/2 on opposite
active pairs. Continuity gives >=1/2 on their closures.

For Euclidean phase separation e<=1,

    d_0=(|Delta v|^8+|Delta x|^(8/(1+sigma)))^(1/8)
        <=2^(1/8)e^(1/(1+sigma)).

Consequently every opposite closure pair satisfies

    e>=2^(-(1+sigma)/8)
                    exp[-(1+sigma)log(2)/alpha].

Since 1/alpha=16H/c_phi, this is exactly c exp(-C H),
with structural constants. Larger Euclidean separations cause
no problem. Thus D6 follows from the authoritative native
normalization and the INPUT cap threshold, rather than from
an arbitrary capped-range assumption or a classical gradient
bound.

## 3. Future buffer and the size of the negative strip

ZBF's common scaling gives
Fhat=s[F_R+R(1+ell)M]-R(1+ell)M. Inserting D4 gives D7,
including both its negative original-gray term and its separate
fixed future-buffer shift.

For b(t)>=b_*>0 and fixed B,R,b_*, large H gives
1-exp(-B b_*/H)>=c/H. It therefore suffices to make the Gaussian
wrong-decision tail at most c'/H. D5 ensures this when

    lambda_max(Gamma)<=c d_*^2/(1+log H).

For a fixed-amplitude natural kinetic covariance at sufficiently
small age tau, lambda_max(Gamma)<=C tau^(2/sigma).
Hence an admissible negative-strip width is
c d_*^sigma/(1+log H)^(sigma/2). Substituting the native
distance lower bound gives the stated
c exp(-C H)/(1+log H)^(sigma/2), after changing structural
constants.

This lower strip width is independent of the classical
approximation's gradient size. The bound is uniform over every
competing finite positive prior, as required by the ZBF actual
objective construction.

## 4. Scope

The result sharpens the signed fine face and the uniform diagonal
cutoff. It does not estimate a physical/observer current, control
the NCA decision-repair term, or turn an unshifted relative clock
into a shifted one. The full original native geometry is essential
for D6. Arbitrary complementary caps do not satisfy it automatically.

This audit was preserved as a GitHub blob during the execution
environment outage. No local save, branch update, or target
resolution is claimed.
