# Independent audit of the evolving reference and uniform small-power tensors

Date: 2026-11-17 UTC. Reviewer: /root/receiving_exit.
Candidate: notes/product_evolving_reference_uniform_small_power_tensors.md.
Frozen v2 blob: 26f10ae6d60fdf826302cda310551bfc3f53124a.
Verdict: **NO_GAP_FOUND in EPT1--22's stated reference/source/face scope**.
The corrected generic FND stress paragraph is checked below. No complete common-flow or target conclusion is inferred.

## Inputs and exact law scope

I read the candidate in full and checked it against RPS28 v1,
2c59307f40489142159437438eb8b049ea892435; WFD28 v1,
545381dd1254d0f655763ce4c9d4eab0ecba59da; LLS28 v2,
12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0; NFI28 v1,
040f8c6b715545b29c935fd4468f87581242210e; and OGQ28 v2,
145d6b46de510e0bc0c8dd5dad341936d9149aab.

The physical law is the unchanged original law on its declared
ellipticity interval. The new reference is a separate explicitly
specified lambda-stable kinetic law, used only as a positive component
of the auxiliary arrays. CPB's actual wider structural interval must be
used when that law supplies the native budget. Reference, original and
live-color components all retain their literal equations and masses.

## Verified mathematical points

1. The free-coordinate stable reference is
rho_t=rho_0*Law(int_0^t L_r dS_r). Its full paired generator has
uniform L1 norm because the first two L1 derivatives of rho_t are
bounded by those of rho_0 and int min(|L_r w|^2,1)nu(dw)<infinity.
The weak equation consequently gives the asserted L1 integral
equation. No finite first moment of the large stable marks is used.

2. The reference lower bound R_(t,C)>=c rho_0 is uniform over
0<=t<=H and every 0<C<=C_max. The stated stable maximal-tail proof
provides a common fixed ball for Y_t; the Gaussian family is uniformly
tight by its second moments. Polynomial Student shift ratios give the
pointwise lower bound. No positive lower covariance eigenvalue occurs.

3. The added epsilon rho_t has exactly the assigned nominal row lambda.
It therefore cancels its physical generator defect identically, unlike
the static reference in RPS. The added epsilon mu has the original
uncolored equation; its two opposite live sources cancel exactly.
The observation derivative of a varying covariance still acts on the
reference and is explicitly retained.

4. In the first color variations, the factor a=p/2 is retained.
The inequalities epsilon T<=P_i^epsilon<=(1+epsilon)T and
rho_0^(1-p)T^(p-1)<=C are uniform for 0<p<=p_0<1.
They give C p epsilon^(p/2-1), hence C p/epsilon.
Gaussian back-projection and the exact LLS/NFI product source then
give EPT9--11 with this same p factor. The reference contributes
no additional epsilon^(p/2) term.

5. Both partial derivatives of xy/(x+y) lie in [0,1]. Therefore
positive padding changes Brier risk by at most
2epsilon mass(T)<=4epsilon, while total padded mass is at most
1+4epsilon. Holder applied directly to
[Brier density]^(p/2)[total density]^(p/2)rho_0^(1-p)
gives EPT13. Raising this DIRECT estimate to k separately observed
copies gives EPT14 without a C^k loss. The linear Brier endpoint
bound specifically uses kp/2>=1, as stated.

6. The coarse compact color masses and two-sided positive coarse
Gaussian covariance give lower Gaussian bounds on BOTH P_i.
Because rho_0 has finite second moment, their logarithms are
rho_0-integrable and bounded below uniformly after integration.
Jensen yields E_(p,epsilon)>=exp(-Cp), and k products retain a
structural positive lower bound whenever kp is bounded.
These are explicit coarse assumptions, not consequences for
arbitrary subprobability priors.

7. Each affinity has upper bound 3^p from the padded color masses.
Thus products of k-1 other overlaps are bounded by 3^(kp).
The exact product rule retains k contributions each of size Cp,
so the product source bound has kp, not a bare k or C^k.
This statement uses unnormalized positive product arrays. It does
not divide by evolving conditional color probabilities or replace
actual product masses by probabilities.

8. WFD's paired full-tail weight error is CpE per block uniformly
over p<=p_0, since the lower log-Hessian constant of
rho_0^(1-p) is uniform and the exact WFD prefactor includes p.
Summing gives C(kp)F. No spatial-weight term is silently omitted.

9. With Delta=O(alpha), K<=C alpha^(-b), the NFI source is bounded
by a logarithmic multiple of alpha^(gamma(1-b)),
gamma=1/max(1,sigma). Multiplication by epsilon^(-1)=alpha^(-r)
vanishes under EPT20. The partition source scales as
alpha^[b(u-1)-r], proving EPT21, with its stated logarithm.
These estimates remain uniform for p tending to zero and k
growing with kp in a fixed interval. They do not pay any additional
unspecified rank-dependent factor.

10. The diagonal-product warning EPT22 is exact:
partial_eta[k L E^(k-1)] contains the additional
k(k-1)L E^(k-2)E_eta. The displayed reserve condition is sufficient
only with the indicated sign, and the weighted case retains its own
weight correction. Independently parameterized products are not
silently replaced by this diagonal.

## FND stress-test scaling checked in version 2

The example E_p(r)=[1+log(1/r)]^(-u p/2) has
beta(r)=rE_p'(r)/E_p(r)=up/[2(1+log(1/r))].
If one also asks for the SAME prescribed FND ellipticity interval and
a fixed positive reserve, its maximum slope must fit that interval.
Arbitrary u>1 need not fit near r=1 at small contrast.

For a stress test retaining a finite native width budget at every
fixed nonzero contrast, use instead

    E_p(r)=[1+log(1/r)/Z_0]^(-u p/2), u>1,

with a sufficiently large fixed structural Z_0. Then beta<=up/(2Z_0),
E_p(1)=1, and the numerical Brier proxy
B_z=(1+z/Z_0)^(-u) has finite integral Z_0/(u-1).
The required FND coefficient ratios are obtained by the same stream
function, choosing Z_0 so the maximum slope fits their interval.
Version 2 makes exactly this correction. I checked the revised paragraph;
EPT1--22 are unchanged. No mathematical repair remains outstanding.

## Retained open obligations

No common finite-rank flow, diagonal tensor closure, covariance side
payment or physical moving-label derivative estimate is proved here.
The actual dependence of a later current on rank and copy count must
be inserted explicitly before using these bounds. The positive evolving
reference removes a real source obstruction, while the original exact
problem remains unresolved.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.

Version record: the audit of v1 is preserved at
../versions/receiving_audit_evolving_reference_small_power_v1.md,
blob 5e353583ece6f198fdcd19348f709bac79c31a85.
