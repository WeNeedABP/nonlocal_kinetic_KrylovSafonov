# Root audit of the optimized Airy inverse-gap exponent

Date: 2026-10-28. Reviewer: /root.
Source: entropy_uniform_threshold_quarter_exponent.md, blob
3877a6defe146621cc9f8cb480a2f80f0ac61ea4.
Verdict: NO_GAP_FOUND in the geometric corollary, conditional only on the
already independently primary-checked EUT construction and its stated
Liu--Maly inputs. It supplies no actual positive source or kinetic law.

I read EUQ in full and reconstructed its changed step. For
L=log2(1/r)>=0, j=max(1,ceil(sqrt(L))) satisfies j<=sqrt(L)+1 and
2^(-j^2-10)<=r/1024. The frozen-cell argument is therefore valid at
stage j, even if the actual chosen mesh is much finer. Its Hessian lower
bound depends on the stage index, not on mesh size. The elementary
inequality eta L-2sqrt(L)>=-1/eta gives
4^(-j)>=2^(-2-1/eta)r^eta. Together with the separated frozen endpoints
this proves directional gradient increase at least c_eta r^(1+eta).

All added requirements are upper smallness constraints on freely
shrinkable errors. They are compatible with the primary construction's
stage convexity, W2,p bound for a prescribed p<2, and C1,3/4 choices.
The conclusion is an almost quadratic monotonicity modulus, not a
positive lower ordinary Hessian bound in the limit. There is no conflict
with rank-one Hessian almost everywhere.

The pulled-back slope/intercept ball gives a directional gradient band
of width Cr. Dividing by sqrt(1+b0^2) keeps its width bounded uniformly
in the center. The monotonicity modulus bounds every directional
section by C r^(1/(1+eta)); Holder with the trace Hessian in L^p gives
Frostman exponent a=(1-1/p)/(1+eta). For any prescribed q<1/4 one can
choose p<2 near2 and eta>0 with2q<a, then2q<2beta<delta<a. Finite
delta-energy and EUT's averaged projection estimate yield uniform
interval bounds of exponent beta for almost every graph-shear parameter.
Layer cake pays the q-potential uniformly in every threshold.

The same full-measure parameter intersection retains the nonzero L2
projection of the singular Monge--Ampere piece. The graph-shear formulas
are unchanged and all integration domains are controlled by the larger
fixed patch. Consequently the previously audited positive-length-level
weak-Sard failure survives. No endpoint exponent1/4 or a single example
for allq<1/4 is claimed. Comparison with q>sigma-1 is numerical only;
it does not supply the actual source or deterministic-time hypotheses.
