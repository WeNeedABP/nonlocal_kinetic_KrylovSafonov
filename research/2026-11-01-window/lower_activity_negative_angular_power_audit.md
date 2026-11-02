# Independent audit of the negative angular crossing power

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `root_negative_power_buffered_trace.md`, blob
`d07d51a366d181005bfd7698495ecf2fe94aa113`.
Verdict: **NO_GAP_FOUND** in NPT1--7 in their stated proper-class scope.

The compact logarithmic limit from q<0 is justified by the integrable
power-log majorant near the origin. The negative-power cosine coefficient
is positive and asymptotic to -q; applying L_sigma and dividing by the
negative q therefore gives the positive logarithmic limit used in NPT2.
The transport expansion likewise retains its factor q. Both signs in
the construction F_q=(M_*/q)E_q+O_q are correct: its regular generator
is positive, while the potential itself is nonpositive.

The weighted absolute-curvature proof is essential and checks. On a
large-u inner jump region, Gaussian-smoothed derivatives have the
stated |q||u|^(q-2) and |u|^(q-2) bounds. The even factor |q| can be
seen by differentiating the Gaussian kernel against
(|y|^q-1)/q; its near-origin contribution is a power-log integral
times an exponentially small Gaussian factor.

On the outer jump region scale w=|u|z before estimating. After dividing
the even difference by q|u|^q, the possible singularities near z=1 or
z=-1 are dominated by |z-1|^(-eta)|log|z-1|| and its translate. These
are integrable for eta<1. The scaled baseline Gaussian logarithmic
negative moment is uniformly bounded. At infinity the stable weight
pays the logarithm. This proves the uniform |q| gain, while the odd
case has the same integrable power without that gain. It avoids the
invalid alternative of averaging unregularized absolute curvatures
when q-sigma<=-1.

After the kinetic lift, the absolute generator has worst D exponent
(q-sigma)/(1+sigma)>-1 when q>-1. The Y derivative has worst exponent
(q-1)/(1+sigma)>-1 when q>-sigma. Thus choosing q> -min(1,sigma)
justifies D convolution of both the generator and Y derivative.
The D-convolved D derivative is globally Lipschitz in Y at each
fixed D width. Centered Y smoothing consequently produces only the
O(epsilon^2) transport commutator stated in NPT5. The same current
row is held fixed under these universal test inequalities.

The smoothed potential is globally bounded and nonpositive. In stopped
Ito its terminal expectation can be discarded as an upper bound
before removing localization. The initial negative value and the
finite-activity cutoff error are paid by the single spatial moment
E|D-c|^(q/(1+sigma)), uniformly in shifts, as soon as
-q/(1+sigma)<beta. No positive velocity moment is required for this
step. The prescribed order of removing the centered Y smoothing
therefore gives the positive crossing source by Fatou.

The retained regular margin is r^(-sigma)(r+|Y|)^q. Since r<=r+|Y|,
it controls the joint power (r+|Y|)^(q-sigma), proving NPT7. For q<0
it does not control r^(q-sigma) uniformly in Y, so the source correctly
declines a stronger pure-spatial exponent. Negative meeting-speed
weights and the joint potential remain separate from a Borel
ordinary-occupation to crossing-trace support theorem.
