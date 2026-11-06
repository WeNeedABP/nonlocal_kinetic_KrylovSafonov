# A final-block comparison for actual constant-core Palm cohorts

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: QPS.
Status: complete actual-law auxiliary comparison candidate; independent audit
requested. Its core-radius/age order is explicit and does not close the
unrestricted source-escape or OEG overlap interface.

## 1. Actual finite-proposal construction and source channel

Use a literal constant-core kinetic law as in
[OEG4](../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md),
blob 071c35ad2341df54ff0f8a12f5eabbf892149953. The complete source and
[its audit](../../2026-11-04-window/core_audit_upper_core_ordered_envelopes.md),
blob 773db4293cc75a30f91356ff98d740dc1dbdb43f, were read.
Write \(0<r\le1\). The actual even row equals a fixed multiplier \(u>0\)
times \(\nu(dw)=|w|^{-d-\sigma}dw\) on \(|w|\le r\), and lies between
fixed positive stable bounds outside that ball. Its outer acceptance
rule can depend on the entire actual past. Transport remains \(X'=V\).

Split off a fixed independent source channel of rate \(\kappa>0\)
and even increment probability density \(g(w)\), with
\[
       \kappa g(w)\,dw\le \ell_0\nu(dw)
\]
for a fixed lower bound \(\ell_0\) of the actual row. For example a
fixed compactly supported smooth density, with sufficiently small
\(\kappa\), works. Every event of this channel is an actual jump.
Other source acceptance factors below are weights, not deletion of
this actual source jump.

After this split, take as the additive core the translation-invariant
Levy measure
\[
 \nu_{\rm c}^r(dw)
   =u1_{\{|w|\le r\}}\nu(dw)
            -\kappa1_{\{|w|\le r\}}g(w)\,dw\ge0.
 \tag{QPS1}
\]
All remaining jumps, including the source channel, are realized by
a finite independent potential proposal clock of rate
\[
                     \Lambda_r\le C(1+r^{-\sigma}).
 \tag{QPS2}
\]
The source proposals are always accepted; the other proposals use
the original Borel acceptance rule with the fixed source part
subtracted. This constructs exactly the original actual row.

The full stable measure \(u\nu\) differs from QPS1 by a nonnegative
finite measure of mass at most \(C(1+r^{-\sigma})\). This observation
will allow a total-variation comparison with an additive full-stable
kernel, without a likelihood comparison between two infinite-activity
state-dependent rows.

Fix an independent velocity observation with probability density
\(R(v)>0\) satisfying
\[
             R(v-w)\le e^{L|w|}R(v)
                   \quad\hbox{for all }v,w.
 \tag{QPS3}
\]
A fixed rational density has this property. Assume
\[
       A_0=\int e^{L|w|}g(w)\,dw<\infty,\qquad
       A_1=\int |w|e^{L|w|}g(w)\,dw<\infty.
 \tag{QPS4}
\]
Both hold for the compact source example. The observation leaves
position exact and has a width independent of \(r,h\).

Let \(P_t\) be the actual conservative phase law, with any initial
probability law. Let \(\overline P_t=P_t*_{v}R\). All comparisons below
are uniform in the initial law and in the actual outer acceptance rule.

At each actual source event \(s\), attach a nonnegative causal
post-mark weight \(a_s\le a_*\). It may depend on the complete
incoming history and the source mark. Define the actual recent
cohort measure at time \(t\) by
\[
 \nu_h(t)=E\sum_{\substack{s\le t\\s\ {\rm source\ event}}}
       h^{-1}e^{-(t-s)/h}a_s\,\delta_{(X_t,V_t)} ,
      \qquad \overline\nu_h(t)=\nu_h(t)*_vR.
 \tag{QPS5}
\]
An additional terminal weight between zero and one, including a
stop, can be imposed on the cohort; the upper bound remains valid.
The reference in the theorem is the conservative old law. Replacing
it by a stopped old law needs its exit error separately.

## 2. Additive kinetic stable kernels have a spatial TV translation bound

Let \(K_\delta\) be the endpoint law at age \(\delta>0\) of the
additive full-stable kinetic process from zero:
\[
               \left(\int_0^\delta L_s\,ds,L_\delta\right),
\]
where \(L\) has Levy measure \(u\nu\). In the convention
\(\|P-Q\|_{\rm TV}=\sup_{0\le f\le1}|P(f)-Q(f)|\),
\[
 \|\tau_{(z,0)}K_\delta-K_\delta\|_{\rm TV}
                 \le C\min\{1,|z|\delta^{-1-1/\sigma}\}.
 \tag{QPS6}
\]
Here is a self-contained Gaussian-mixture verification of the bound.

Put \(\alpha=\sigma/2\). An isotropic stable process can be represented
as a Brownian motion subordinated by an independent positive
\(\alpha\)-stable subordinator \(S\), normalized so that
\(E e^{-qS_t}=\exp(-c_utq^\alpha)\). Conditional on \(S\), its kinetic
endpoint is centered Gaussian with covariance
\[
         2\int_0^\delta
           \binom{(\delta-s)I}{I}
             ((\delta-s)I,I)\,dS_s.
 \tag{QPS7}
\]
The conditional characteristic function, followed by the displayed
Laplace formula, gives
\(\exp[-c_u\int_0^\delta|\eta+(\delta-s)\xi|^\sigma ds]\);
thus this representation has exactly the desired endpoint law.

Take two fixed separated subintervals of length comparable to
\(\delta\), one near zero and one near \(\delta\), and let \(S_1,S_2\)
be their subordinator increments. For every pair of vectors \((a,b)\),
the two separated affine values
\((\delta-s)a+b\) cannot both be small relative to
\((\delta^2|a|^2+|b|^2)^{1/2}\) throughout those intervals.
Shrinking the intervals to fixed eighths if necessary gives
\[
 \int_0^\delta|(\delta-s)a+b|^2\,dS_s
        \ge c\,\min(S_1,S_2)
                    (\delta^2|a|^2+|b|^2).
 \tag{QPS8}
\]
For clarity, choose the first interval in \([0,\delta/8]\) and the
second in \([7\delta/8,\delta]\). If one affine value is not uniformly
large on either interval, there are points in both intervals with
small values; subtracting them bounds \(\delta|a|\), and then
\(|b|\), contradicting the chosen normalization. This proves QPS8
also for vector coordinates.

For any \(p>0\), the elementary Laplace representation of \(x^{-p}\)
gives
\[
 E S_i^{-p}
 =\frac1{\Gamma(p)}\int_0^\infty q^{p-1}
                      e^{-c|I_i|q^\alpha}dq
 =\frac{\Gamma(p/\alpha)}{\alpha\Gamma(p)}
                          (c|I_i|)^{-p/\alpha}.
 \tag{QPS9}
\]
The Gaussian shift bound from Pinsker and the exact same-covariance
Gaussian relative entropy, combined with QPS8 and QPS9 at \(p=1/2\),
is at most \(C|z|\delta^{-1-1/\sigma}\). Averaging the common latent
subordinator and using the trivial TV bound one proves QPS6.
This auxiliary Gaussian mixture concerns only an additive reference
kernel, never a state-dependent bracket.

Let \(K_\delta^r\) be the additive core endpoint kernel for QPS1.
Add to its Levy driver the independent finite difference
\(u\nu-\nu_{\rm c}^r\). With probability at least
\(1-C\delta(1+r^{-\sigma})\) there is no such extra jump.
Therefore
\[
       \|K_\delta^r-K_\delta\|_{\rm TV}
                            \le C\delta(1+r^{-\sigma}),
\]
and the triangle inequality gives
\[
 \|\tau_{(z,0)}K_\delta^r-K_\delta^r\|_{\rm TV}
       \le C\{\delta(1+r^{-\sigma})
                       +\min(1,|z|\delta^{-1-1/\sigma})\}.
 \tag{QPS10}
\]
Convolution with an arbitrary incoming phase law, its free transport,
or the fixed velocity observation can only decrease these TV distances.

## 3. Actual Palm insertion on a final block with no background proposal

The normalization and actual-insertion convention were checked against
[APG](../../2026-11-01-window/stable_diagnostic_actual_palm_gate.md),
blob 0e8ec7da652f85a20263b92bde52a9eb795c7d5a, and
[its audit](../../2026-11-01-window/stable_diagnostic_actual_palm_gate_audit.md),
blob 109fab0fc01cfc1b0fc019ae056700fc323c925b, both read completely.
QPS averages the independent finite proposal clocks; it does not claim
the same conclusion conditional on a fully revealed non-core clock.

Fix \(0<h,\delta\le1\) and \(t\ge\delta\). By the independent source
Poisson insertion formula, the unweighted version of QPS5 equals
\[
 \kappa\int_0^t h^{-1}e^{-u/h}
       P_t^{\,{\rm ins}(t-u)}\,du ,
 \tag{QPS11}
\]
where the inserted source mark has law \(g\), and every later
acceptance decision is recomputed from its genuinely changed
history. The actual weighted cohort is at most \(a_*\) times this
positive measure. No statement that an arbitrary insertion merely
translates the actual endpoint is being made.

For \(u\le\delta\), let \(\mathcal E_\delta\) be the event that the
background finite proposal clock has no point in \((t-\delta,t]\).
The forced inserted source point is not counted in that background
clock. The event has probability \(e^{-\Lambda_r\delta}\),
independent of the incoming history and additive core driver.
Before the insertion the two histories agree. On
\(\mathcal E_\delta\), there is no later non-core acceptance to
recompute. The two actual endpoints consequently differ exactly by
\[
                              (uw,w).
 \tag{QPS12}
\]
The core driver is unchanged because it is translation invariant.

Let \(B_{t,\delta}\) be the law of the free-transported actual state
at \(t-\delta\), convolved with \(K_\delta^r\). The original actual
law has the genuine submeasure
\[
                        P_t\ge e^{-\Lambda_r\delta}B_{t,\delta}.
 \tag{QPS13}
\]
On the same event, the inserted endpoint law is
\(e^{-\Lambda_r\delta}\tau_{(uw,w)}B_{t,\delta}\).

For \(0\le f\le1\), QPS3 gives
\[
  (\tau_{(uw,w)}B_{t,\delta}*_vR)(f)
  \le e^{L|w|}
          (\tau_{(uw,0)}(B_{t,\delta}*_vR))(f).
\]
Apply QPS10 to the last spatial shift and integrate the source mark.
The result is at most
\[
 A_0(B_{t,\delta}*_vR)(f)
        +C\{A_0\delta(1+r^{-\sigma})
                         +A_1u\delta^{-1-1/\sigma}\}.
 \tag{QPS14}
\]
Multiplying by \(e^{-\Lambda_r\delta}\) and using QPS13 replaces
the first term by \(A_0\overline P_t(f)\). The probability of the
complementary background-clock event is at most
\(\Lambda_r\delta\). The age tail \(u>\delta\) costs at most
\(e^{-\delta/h}\). Finally
\(\int_0^\infty u h^{-1}e^{-u/h}du=h\).

Thus the actual observed cohort satisfies the simultaneous test bound
\[
 \boxed{\quad
 \overline\nu_h(t)(f)
       \le \kappa a_* A_0\,\overline P_t(f)
          +C\kappa a_*
              \{\delta(1+r^{-\sigma})
                    +h\delta^{-1-1/\sigma}+e^{-\delta/h}\},
       \qquad 0\le f\le1,\quad t\ge\delta.
       \quad}
 \tag{QPS15}
\]
Equivalently the positive part of
\(\overline\nu_h(t)-\kappa a_*A_0\overline P_t\)
has total mass bounded by the displayed error. The constant is
independent of the actual coefficient feedback, native index, initial
law, and \(r,h,\delta\). It depends on the fixed structural and source
observation parameters.

The pointwise-in-\(t\) statement implies the physical-time-integrated
one for arbitrary Borel tests \(0\le f(t,x,v)\le1\).
For \(t<\delta\), the total cohort mass is at most \(\kappa a_*\);
hence that initial strip costs at most \(\kappa a_*\delta\).
All clocks and actual source future laws remain the original ones.

## 4. Exact simultaneous scales

For fixed \(r>0\), one can take
\(\delta=h^\zeta\) with \(0<\zeta<\sigma/(1+\sigma)\).
Every error in QPS15 then tends to zero as \(h\downarrow0\),
uniformly over the stated constant-core class.

For a simultaneous core limit, set
\[
          \delta=r^A,\qquad h=r^B,\qquad
          A>\sigma,\quad B>A(1+1/\sigma).
 \tag{QPS16}
\]
The error is bounded by
\[
 C\{r^{A-\sigma}+r^{B-A(1+1/\sigma)}
                             +e^{-r^{A-B}}\}\longrightarrow0 .
 \tag{QPS17}
\]
In particular \(B>\sigma+1\). This is a polynomial final-block
comparison, not a whole-horizon no-jump likelihood with exponential
cost in \(r^{-\sigma}\).

The small age in QPS16 is decisive. It does not supply a comparison
uniform in \(r\) at a fixed positive source age \(h\).
The source-escape arguments in FHD/RSE use a limiting actual law at
fixed positive age before sending that age to zero. Passing to the
diagonal QPS16 without a quantitative escape statement at that
diagonal reverses a material order of limits.

## 5. The exact OEG ledgers that must still be matched

OEG14 gives, on each envelope's own actual law,
\[
  \sup_t E|\operatorname{clip}F_{n,i}-i|
       +E\int\mathcal W_{F_{n,i}}
             \le C_T\alpha(1+b r^{2-\sigma})+o_n(1).
 \tag{QPS18}
\]
Its common spatial decoder uses the separate sharp gap
\[
   \Delta_{\alpha,b}\sim\alpha D_{b,T},\qquad
       D_{b,T}=\frac{1+\log(b(1+\sigma))}{2(1+\sigma)}
                           -\log C_T^\circ.
\]
After \(n\to\infty\) and then \(\alpha\downarrow0\), its proved risk is
\[
       C_T\left\{\frac{R^\sigma(1+b r^{2-\sigma})}{D_{b,T}}
                                           +R^{-\sigma}\right\},
 \tag{QPS19}
\]
and after optimizing \(R\),
\(C_T\sqrt{(1+b r^{2-\sigma})/D_{b,T}}\).
The useful choice \(b=r^{-q}\), \(0<q<2-\sigma\), gives only
\(C_T[\log(1/r)]^{-1/2}\).

One may choose the native index and then \(\alpha\) so that errors
proportional to \(\alpha/h\) are small at each previously fixed
\(r,b,h\). That does not remove the later independent ratios
\(b r^{2-\sigma}\), \(D_{b,T}^{-1}\), or any decoder/source error
that has already lost its factor \(\alpha\) after division by the
sharp gap. In particular QPS18 must not be replaced by a uniform
post-gap error \(o(h)\) unless a separate argument proves it.

QPS compares a source cohort with its own old law. It does not compare
the two different OEG tagged laws. It also does not show the
required source escape at \(h=r^B\), nor transfer a stopped
reference without an exit payment. These are the exact remaining
obligations for turning the actual comparison into a native
contradiction. The result is useful as a concrete local source
comparison, with all finite-clock and smoothing costs displayed.

