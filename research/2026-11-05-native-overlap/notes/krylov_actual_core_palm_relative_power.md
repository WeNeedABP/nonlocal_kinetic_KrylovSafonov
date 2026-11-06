# Relative powers from the actual constant-core Palm comparison

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: QPE.
Status: complete auxiliary consequence of QPS; independent audit requested.
It supplies actual relative superlinear bounds on a specified shrinking
core/age diagonal. The order-of-limits restriction is retained.

## 1. Inputs and the exact path moment

Use all hypotheses and the fixed rational velocity observation of
[QPS](krylov_actual_core_palm_final_block_comparison.md), frozen
cce1a32869d96a2932e4f4aefadfd079130d4699.
Write \(P_t=\overline P_t\) and \(\nu_h(t)=\overline\nu_h(t)\) in this
note only, and let
\[
                  f_{h,t}=\frac{d\nu_h(t)}{dP_t}.
\]
These derivatives exist without a phase density: the cohort is a
nonnegative weight of the same actual endpoint and independent
observation.

For the independent rate-\(\kappa\) source channel put
\[
       C_h(t)=\sum_{\substack{s\le t\\s\ {\rm source\ event}}}
                            e^{-(t-s)/h}.
\]
The actual source weights obey \(a_s\le a_*\), hence conditional
expectation at the observed endpoint gives
\[
 f_{h,t}\le a_* E[C_h(t)/h\mid Y_t].
\]
Poisson first and second moments are exactly
\[
 E C_h(t)=\kappa h(1-e^{-t/h}),\qquad
 \operatorname{Var}C_h(t)=\frac{\kappa h}{2}(1-e^{-2t/h}).
\]
Consequently
\[
 M_{h,t}:=\int f_{h,t}\,dP_t
                  \le \kappa a_*\min(1,t/h),
\qquad
 \int f_{h,t}^2\,dP_t
              \le a_*^2\{\kappa/(2h)+\kappa^2\}
              \le C/h\quad(0<h\le1).
 \tag{QPE1}
\]
This is the true unweighted source-count moment. No deterministic
\(1/h\) cap is assigned to the unbounded Poisson count. The same
inequality holds if the cohort has an extra path weight between
zero and one.

## 2. A positive residual turns TV comparison into a power bound

Let \(C_0=\kappa a_*A_0\), where \(A_0\) is QPS4. QPS15 says that,
for \(t\ge\delta\),
\[
 \int(f_{h,t}-C_0)_+\,dP_t
     \le \epsilon_{r,h,\delta}
     :=C\{\delta(1+r^{-\sigma})
                  +h\delta^{-1-1/\sigma}+e^{-\delta/h}\}.
 \tag{QPE2}
\]
If desired replace the right side by its minimum with the uniform
cohort mass bound; this only improves the estimates.

Put \(g=(f_{h,t}-C_0)_+\). Then \(0\le g\le f_{h,t}\), and for
\(1<p<2\), ordinary interpolation between the first and second
moments gives
\[
 \int g^p\,dP_t
       \le \left(\int g\,dP_t\right)^{2-p}
                   \left(\int g^2\,dP_t\right)^{p-1}
       \le \epsilon_{r,h,\delta}^{\,2-p}(C/h)^{p-1}.
 \tag{QPE3}
\]
Decomposing \(f=\min(f,C_0)+g\), one obtains
\[
 \boxed{\quad
 \int f_{h,t}^p\,dP_t
 \le 2^{p-1}
       \{C_0^{p-1}M_{h,t}
             +\epsilon_{r,h,\delta}^{\,2-p}(C/h)^{p-1}\},
        \qquad t\ge\delta.
        \quad}
 \tag{QPE4}
\]
There is no arbitrary entropy-continuity step here: the Poisson
second moment pays the possibly large density on the residual
measure from QPS.

The analogous positive entropy estimate is also explicit. For
\(e=\int g\,dP_t>0\), Jensen under \(g\,dP_t/e\) gives
\[
 \int g\log(1+g)\,dP_t
           \le e\log\left(1+\frac{\int g^2\,dP_t}{e}\right).
\]
Using
\((a+b)\log_+(a+b)\le
a\log_+(2a)+b\log_+(2b)\), QPE1, and the monotonicity of
\(e\mapsto e\log(1+A/e)\), yields
\[
 \int f_{h,t}\log_+f_{h,t}\,dP_t
 \le C_0\log_+(2C_0)
       +\epsilon_{r,h,\delta}
                \log\left(2+\frac{C}{h\epsilon_{r,h,\delta}}\right).
 \tag{QPE5}
\]
The residual contribution is zero when its mass is zero. Enlarging
the fixed constant in the logarithm covers harmless bounded
parameter ranges.

## 3. Optimized block length and simultaneous powers

Let
\[
                    c_\sigma=\frac{\sigma}{2\sigma+1}.
\]
For \(0<h\le r^{\sigma+1}\), choose
\[
                   \delta=(h r^\sigma)^{c_\sigma}.
 \tag{QPE6}
\]
Then \(\delta\le r^\sigma\le1\), and
\[
 \delta r^{-\sigma}
       =h\delta^{-1-1/\sigma}
       =\left(\frac{h}{r^{\sigma+1}}\right)^{c_\sigma}.
\]
The additional \(\delta\) term is smaller. Writing
\(q=h/r^{\sigma+1}\le1\), one has
\(\delta/h=r^{-1}q^{-(1-c_\sigma)}\); its exponential age tail is
also bounded by \(Cq^{c_\sigma}\). Thus
\[
 \epsilon_{r,h,\delta}
       \le C\left(\frac{h}{r^{\sigma+1}}\right)^{c_\sigma}.
 \tag{QPE7}
\]

Fix any exponent \(B>\sigma+1\), and take
\[
        h=r^B,\qquad
        A=c_\sigma(B+\sigma),\qquad
        \delta=r^A,\qquad
        e=c_\sigma(B-\sigma-1)>0.
 \tag{QPE8}
\]
Here \(A>\sigma\) and \(e=A-\sigma\). The residual power in QPE4
is at most
\[
              C r^{\,e(2-p)-B(p-1)}.
\]
It tends to zero for every fixed
\[
              1<p<1+\frac{e}{B+e}.
 \tag{QPE9}
\]
On the initial physical strip \(t<\delta\), QPE1 and interpolation
give
\[
 \int_0^\delta\int f_{h,t}^p\,dP_t\,dt
                         \le C\delta h^{-(p-1)}
                         =C r^{A-B(p-1)}.
\]
The exponent is positive under QPE9, since
\(e/(B+e)<A/B\). We conclude the actual uniform relative power
estimate on the full fixed physical horizon:
\[
 \boxed{\qquad
    \sup_{0<r\le r_0}\int_0^T\int
          \left(\frac{d\overline\nu_{r^B}(t)}
                     {d\overline P_t^{\,r}}\right)^p
                       d\overline P_t^{\,r}\,dt
                         \le C_{T,B,p}.
       \qquad}
 \tag{QPE10}
\]
The old law and all its feedback coefficients may vary with \(r\).
The constant is independent of them. A sufficiently small fixed
\(r_0\) ensures \(h,\delta\le1\); the remaining compact range can
instead be paid directly by QPE1.

Taking \(B\) large permits any fixed
\[
                        1<p<1+\frac{\sigma}{3\sigma+1}.
 \tag{QPE11}
\]
This last display means that after choosing such a \(p\), one chooses
a finite sufficiently large \(B\). It does not assert QPE10 for
all \(B>\sigma+1\) at that exponent.

The positive entropy bound follows as well from QPE10, or directly
from QPE5 since \(r^e\log(1/r)\to0\), and the initial strip costs
\(O(r^A\log(1/r))\). For each fixed core radius, the same reasoning
with \(h\downarrow0\) gives asymptotic relative superlinear bounds
uniform over the fixed-core acceptance rules.

## 4. Weighted old populations and projection

Suppose an old population \(m_t\) uses a path weight bounded below
by one, as in APG, so that \(m_t\ge P_t\). Then
\[
          \int\left(\frac{d\nu_h}{dm_t}\right)^p dm_t
                \le\int f_{h,t}^p\,dP_t.
 \tag{QPE12}
\]
Indeed \(\nu_h\ll P_t\), and on its support the integrand gains the
factor \((dP_t/dm_t)^{p-1}\le1\). Thus QPE10 also applies to those
old/recent pairs. The conservative old reference used by QPS must
not be replaced by a stopped subpopulation through this inequality:
a subpopulation has the opposite ordering.

Data processing under the projection discarding observed velocity
retains the relative power. Position and physical time are exact
throughout QPS/QPE. Consequently QPE10 is a real base relative
superlinear estimate on its stated diagonal, rather than an
absolute phase-density ceiling.

## 5. Why the remaining native order is substantive

The comparison requires \(h/r^{\sigma+1}\to0\). It does not bound
the source cohort at a fixed positive age uniformly as \(r\to0\).
The fixed-age limiting cohort is the one used by the inherited
RSE/TSE source-escape argument before its final \(h\downarrow0\)
limit. A weak limit of the diagonal \(h=r^B\) can instead be the
birth-source measure itself. That observation does not establish
the required positive-age escape from its carrier.

QPE10 is also a bound relative to the varying old laws \(P_t^r\).
These laws can themselves concentrate while \(r\to0\). A uniform
relative power does not turn them into a fixed Lebesgue reference
or automatically identify their limiting positive-age Palm law.

To use QPE10 for OEG, one must therefore prove either a quantitative
source-escape/near-bit statement at this same diagonal, with the
OEG post-gap factors retained, or a different comparison that
allows \(r\to0\) at fixed age. In particular the OEG ratio
\((1+b r^{2-\sigma})/D_{b,T}\) is not an \(O(\alpha)\) term that can
be removed by choosing the native exponent after \(r,h\). QPS5
records those exact ledgers. No target contradiction is concluded
from QPE10 alone.

