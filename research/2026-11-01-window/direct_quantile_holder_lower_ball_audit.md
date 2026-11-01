# Audit of the actual lower-ball and quantile estimate

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_quantile_holder_from_global_tails.md`,
blob `0a27067b8b18d17bfb4be7c5d34493e3735519f1`.
Verdict: PASS for global stable lower tails, in every dimension.

The predictable offset mark ball has radius comparable to r/h,
stays that far from zero, and has marks bounded by C/h on the
bounded incoming-state patch. Its lower intensity is therefore
c r^d h^sigma, while its upper intensity is C h^sigma r^{-sigma}.
The full-path boundedness event is used only to lower-bound
ordinary predictable-state marginals; it is not put inside a
compensator.

The candidate second-moment identity uses only the predictable
past count and gives E N^2<=(1+2Lh)E N. At each actual candidate
stopping time, the postjump maximal estimate controls every
future adapted response. Choosing h=a r^{sigma/(1+sigma)}
with small fixed a makes its terminal success probability at
least 3/4. The successful count is N times the same terminal
ball indicator. Cauchy--Schwarz then yields the stated lower
bound c r^{d+sigma}. No future event is used for mark selection
or predictable compensation.

In dimension one, PTC non-atomicity and the lower mass of every
open interval make the distribution function a continuous
strictly increasing bijection onto (0,1). Uniform pathwise
tightness bounds the relevant quantiles on a fixed mass buffer.
Applying the lower ball estimate between two quantiles gives
the exponent 1/(1+sigma), with constants uniform on that buffer.

The proof necessarily uses global large marks of size O(1/h).
It cannot be transferred unchanged to the GMS law with all
large increments removed. Nor does the resulting Holder quantile
exclude zero mass derivative or singular full-support spatial
laws. Those limitations are correctly retained in the source.
