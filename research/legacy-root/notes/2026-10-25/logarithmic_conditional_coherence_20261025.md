# Exact multiscale collision and conditional logarithmic coherence

Author: `/root/compactness_rigidity`, 2026-10-25. Author-checked auxiliary
estimate. This uses one fixed spatial smoothing radius delta for all
velocity scales. It does not replace delta by the kinetic radius at
each scale and does not prove projected uniform integrability.

## LCC1. Scope and finite-scale potential

Use the smooth conservative actual-law setting of NDP: d=1, a kinetic
probability law with finite first velocity moment, positive spatial
convolution `f=m pi` satisfying `|f_x|<=C delta^(-1) f`, and its actual
source-conditioned increment-even stable kernel. Its ellipticity
constants remain lambda,Lambda. All integrations are on the full spatial
line, with the first moment justifying cutoff removal. For bounded killing
the extension is specified below; arbitrary boundary killing is excluded.

Choose an even smooth function psi with `0<=psi<=1`, equal to one on
[-1,1] and zero outside (-2,2). Put r_j=4^(-j) and

\[
 P_N(A)=\sum_{j=0}^{N-1}r_j^\sigma\psi(A/r_j),\quad
 c_N=P_N(0),\quad G_N(A)=c_N-P_N(A).
 \tag{LCC1.1}
\]

Uniformly in N,

\[
 0\le P_N\le C_\sigma,\qquad
 0\le G_N(A)\le C_\sigma\min(|A|^\sigma,1).
 \tag{LCC1.2}
\]

Indeed scales r_j>=|A| contribute zero to G_N; the sum of the
remaining r_j^sigma is at most C|A|^sigma. The global bound is the
geometric series. No monotonicity of psi outside its plateau is needed.

## LCC2. Exact collision summation has a negative logarithm

For a posterior pair at a fixed spatial point, A=v-w. The actual
two-copy generator acting on a function of A has an even increment
kernel between 2lambda and 2Lambda times |z|^(-1-sigma). Its amplitude
may depend arbitrarily on both source velocities and the spatial base.
There are structural c,C>0 such that pointwise at every source pair

\[
 \mathcal L_{\rm pair}P_N(A)
 \le C-c\min\{N,\log_4^+(1/|A|)\}.
 \tag{LCC2.1}
\]

At A=0 the logarithmic expression is interpreted as N. To check the
bound without interchanging any infinite sum:

* If r_j>=|A|, the base value of psi(A/r_j) is its global maximum.
  Every centered jump contribution is nonpositive, and the annulus
  `4r_j<|z|<5r_j` gives a strictly negative bound
  `L_pair psi(A/r_j)<=-c lambda r_j^(-sigma)`. Its weighted contribution
  to P_N is therefore at most a fixed negative constant.
* If `r_j<=|A|/4`, the base value is zero and all contributions are
  nonnegative. A nonzero receiving value requires `|A+z|<2r_j`.
  On that interval |z| is comparable to |A|, so the positive contribution
  to P_N is at most `C Lambda (r_j/|A|)^(1+sigma)`. These contributions
  form a geometric series bounded independently of N and A.
* There are only a fixed number of intervening scales. The C2 bound
  for psi gives an absolute weighted contribution at most C at each.

There are at least `min(N,log_4^+(1/|A|))` large scales, up to an
immaterial fixed endpoint convention. This proves LCC2.1. For a
first-large-jump killed reference process, use a fixed r_0<R_*/5,
then r_j=r_0 4^(-j); the same argument uses the retained annuli and
`log_4^+(r_0/|A|)`. Constants and LCC1.2 scale with the fixed r_0.

## LCC3. The constant coherence cancels from transport

Define

\[
 I_N(t)=\int m(t,x)E_{\pi_x\otimes\pi_x}P_N(V-W)\,dx.
\]

This is the q=1 normalized coherence, summed with its actual r_j^sigma
weights. Its endpoint satisfies `0<=I_N<=C_sigma`. The constant
coherence c_N integrates to conserved total mass. Therefore the
transport derivative of I_N is the negative transport derivative of
the same functional with G_N in place of P_N.

Put `b=E_pi V` and

\[
 w_\sigma(a)=\min(a^{1+\sigma},a),\qquad a\ge0.
\]

The q=1 identity from NDP, valid for any bounded even smooth pair test,
and `|f_x|<=C delta^(-1) f` give

\[
 |(I_N)'_{\rm transport}|
 \le {C\over\delta}
      \int m E_{\pi_x\otimes\pi_x}w_\sigma(|V-W|)dx,
 \tag{LCC3.1}
\]

uniformly in N. Here is the full reduction. For the G_N test the first
term of that identity is `2 int m E G_N b_x`, and
`|b_x|<=C delta^(-1) E|V-W|`. Since a and min(a^sigma,1) are increasing,
the elementary covariance inequality gives

\[
 E\min(|A|^\sigma,1)\,E|A|
       \le E w_\sigma(|A|).
\]

The other term is bounded by

\[
 {C\over\delta}\int m
   E_{U,V,W}\big[\min(|V-W|^\sigma,1)|V-U|\big]dx.
\]

The pointwise inequality

\[
 \min(a^\sigma,1)b
       \le C_\sigma[w_\sigma(a)+w_\sigma(b)]
 \tag{LCC3.2}
\]

finishes the proof. When a,b<=1 it is Young's inequality with
exponents (1+sigma)/sigma and 1+sigma. If either variable exceeds one,
split the two remaining cases and use w_sigma(z)=z for z>=1. The
three copies are sampled independently from the same posterior, so
both pair marginals on the right have the desired distribution. No
moment of order 1+sigma at large velocities is needed.

## LCC4. Integrated logarithmic bound and its exact limitation

Combining LCC2.1 and LCC3.1, integrating over [0,T], and using the
uniform endpoint bound yields

\[
 \begin{split}
 &\int_0^T\int m E\min\{N,\log_4^+(1/|V-W|)\}\,dx\,dt\\
 &\hspace{8mm}\le C(1+T)
       +{C\over\delta}\int_0^T\int m
                E w_\sigma(|V-W|)\,dx\,dt.
 \end{split}                                      \tag{LCC4.1}
\]

All tests used before this point are finite smooth sums, so no singular
generator at A=0 has been inserted into the weak equation. Monotone
convergence on the nonnegative left side now gives the same estimate
with the full positive logarithm. The right side is finite under the
first velocity moment assumption at fixed delta.

A bounded killing rate Q adds at most Q I_N to the q=1 coherence
derivative: killing decreases its pair numerator, while differentiating
the inverse spatial mass costs at most Q times the integrand. Thus it
adds at most C Q T to LCC4.1. This extension still uses the global
reference law, not a reference law killed at a physical spatial boundary.

LCC4.1 is a positive cancellation statement: summing the exact collision
operators retains logarithmic coherence dissipation that is lost by
summing the separate rough bounds `-c+C P(|V-W|>r_j)`. Its transport
cost is the critical conditional dispersion exponent 1+sigma at small
velocity gaps, rather than a first moment alone.

The factor delta^(-1) remains. A merely monokinetic singular limiting
projection supplies no rate making the right side uniformly bounded
as delta tends to zero. Also, the single fixed delta in this proof
cannot be replaced within the sum by delta_j proportional to
r_j^(1+sigma): that changes both the posterior and the normalization
at every summand. No scale-dependent posterior comparison, density
bound, or target estimate is asserted.
