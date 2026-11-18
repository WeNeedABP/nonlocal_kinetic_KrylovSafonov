# Independent audit of PCS28 v1

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Outcome: **NO_GAP_FOUND** in the stated scope.

Source reviewed in full:
`notes/product_small_power_conditional_copy_clock_calibration.md`,
blob `e1dc90d389bc3c50e600f9f1736af87e0afc425e`.

## 1. Product limit and both derivative terms

The original product is conditional on one balanced immutable bit.
At the initial densities the product likelihood is S_k=sum L_j and
[u(1-u)]^(c/k)=exp[-(c/k)2log(2cosh(S_k/2))]. The difference between
2log(2cosh(s/2)) and |s| is bounded. The law of large numbers under
each original color, followed by bounded convergence, proves PCS2.

The first variation has BOTH terms in PCS4. They can equivalently
be obtained directly by differentiating the homogeneous binary
functional at its initial arrays, so no unsupported differentiation
of a future logarithm under an arbitrary L1 perturbation is needed.
At each fixed k the initial posterior is uniformly interior because
L is bounded. The first variation is therefore bounded on that base
cone; its remainder is O of the L1 perturbation and is o pointwise.
The L1 expansion supplies uniform integrability and proves the stated
nonlinear derivative.

For the sampling-score term, E_i l_i=0 allows the exact leave-one-out
centering. The difference is the integral of F_k' over the interval
of length L(Y1). Since k|F_k'|<=c and the likelihood and scores are
bounded, dominated convergence gives the displayed limit including
E_i(l_i L). The likelihood-score term uses the same bound and the
law of large numbers for l1-l0. The signs s0=-D0 and s1=D1 then give
PCS3 with precisely PCS1. Omitting the sampling-score term would
change the answer, and the source does not omit it.

## 2. Cauchy signs and the actual common row

The Poisson integral gives the two directed Cauchy divergences
D=log[(a+b)^2/(4ab)]. Differentiating gives

    D'=2(A0+A1)/(a+b)-A0/a-A1/b
       =(b-a)(A1 a-A0 b)/(ab(a+b)).

For (a,b,A0,A1)=(1,2,1,4), this is 1/3 and D=log(9/8). Hence the
negative relative limit is -c/3 while p_k sqrt(k) tends to zero
and E_k stays positive. This verifies the claimed failure of a
generic O(p sqrt(k)) bound in this observer/current class.

I checked the continuity reductions in Section 3 against NAC v2.
Truncated initial Cauchy priors keep uniformly bounded density
ratios; the fixed observer bounds its generator derivative relative
to itself. Observed densities and their generator derivatives
converge in L1, so both KL derivative signs persist. Broad spatial
Cauchy ratios tend uniformly to one. All transport terms in both
KL derivatives integrate to zero because the velocity flux is odd
and the remaining densities, ratios and logarithms are even.
The fixed finite-annulus excess approximates the original velocity
current and keeps its strict sign. On the two fixed spatial source
plateaus the common row q=A0+b(x)1_E has exactly those source rates.
Its baseline, finite-channel and transport score bounds are finite
and uniform in k. This is a fixed actual common full-stable law,
not permanent bit-dependent dynamics.

The observer is the fixed product Cauchy kernel. No FRA oblique
or native fixed-future-strip current is inferred from this realization.

## 3. Exact point-color scalar check

For the balanced Cauchy-smoothed point colors, the Brier density is
h/[4pi(v^2+a^2+h^2)], whose integral is h/[4sqrt(a^2+h^2)]. The total
density and the stated Cauchy logarithmic expectation give
S=log(1+h/sqrt(a^2+h^2)). Writing b=sqrt(a^2+h^2), direct
differentiation yields

    h S'=h(b-h)/b^2=(h/b)(1-h/b)=4B(1-4B).

Thus the fine ratio tends to 1/4, whereas the coarse reverse ratio
is unbounded as B tends to 1/4. The conclusion is correctly limited
to this scalar stable observation and does not claim a universal
kinetic reverse inequality.

The audited conclusions are method calibrations with all observer,
row and native-history limitations retained. They do not establish
a counterexample to the original target.

Fixed deadline: 2026-11-18 04:39:15 UTC.
