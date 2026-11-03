# A growing common receiver ball improves the original spatial trace

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: GRB. This refines OLU's exponent without changing the
actual law, its stable constants, or its original count/overshoot input.

## GRB1. Exact inherited input and the modified common average

Use all hypotheses of OLU1 for the original normalized sharp family on
one fixed horizon `[0,T_*]`. In particular retain the initially
measurable bit I, the ORIGINAL unclipped square-integrable martingale,
its O(alpha squared) squared overshoot control, bounded clipped common
color `c_alpha`, O(alpha) mean wrong color, and original moment

\[
 \sup_{t\le T_*}E|V_t|^\beta\le C_\beta,
                 \qquad 0<\beta<\min(1,\sigma).
                                                        \tag{GRB1}
\]

The sharp common spatial modulus is

\[
 |c_\alpha(t,x,v)-c_\alpha(t,x',v)|
       \le (1+C_1\alpha)|x-x'|^{\alpha/q},
                     \qquad q=1+\sigma.                \tag{GRB2}
\]

OLU marks the globally positive fixed finite channel

\[
 J(w)=j_0(1+|w|)^{-d-\sigma},\qquad q_J=\int J(w)dw<\infty,
\]

without changing the physical process. If N counts these selected
jumps, the exact capped receiver estimate OLU1.2 is

\[
 E\int_0^{T_*}1_{\{N_{t-}<n\}}\int J(w)
       |c_\alpha(t,X_t,V_t+w)-I|\,dw\,dt
                   \le C(n+1)\alpha.                   \tag{GRB3}
\]

All receiver overshoots and original terminal optional-sampling terms
have already been paid in GRB3. It is not a statement for an arbitrary
small-bracket process, a surviving subpopulation, or a modified row.

For R>=1 replace OLU's fixed unit receiver ball by

\[
 m_{\alpha,R}(t,x)=\frac1{|B_R|}\int_{B_R}c_\alpha(t,x,y)dy.
                                                        \tag{GRB4}
\]

This is still one common source-independent spatial field. It obeys
GRB2 with exactly the same constant, independently of R. For |v|<=R
and y in B_R,

\[
 \frac{1_{B_R}(y)}{|B_R|}
             \le C_{d,\sigma,j_0}R^\sigma J(y-v).
                                                        \tag{GRB5}
\]

The reason is `|y-v|<=2R`, so `J(y-v)>=c R^(-d-sigma)`, while
the uniform density is `C_d R^(-d)`. The growing volume cancels the
factor R to the power d in OLU2.1.

Because I is binary and c lies in [0,1], absolute error commutes with
this average. GRB3--5 give the improved capped original-time estimate

\[
 E\int_0^{T_*}1_{\{N_{t-}<n,\ |V_t|\le R\}}
                |m_{\alpha,R}(t,X_t)-I|dt
                  \le C R^\sigma(n+1)\alpha.
                                                        \tag{GRB6}
\]

No second source row is evaluated at y. The receiving value and the
actual pre-jump row are exactly those in GRB3.

## GRB2. Classification at a fixed spatial noise scale

Let `s>=s_0`, `alpha s<=q`, and set

\[
 r=e^{-s},\qquad \varepsilon=\frac{\alpha s}{16q}.
                                                        \tag{GRB7}
\]

The two level sets of `m_(alpha,R)(t,.)` at values at most epsilon
and at least `1-epsilon` have distance at least

\[
 D_s=\left(\frac{1-2\varepsilon}{1+C_1\alpha}\right)^{q/\alpha}
                         \ge e^{-qC_1-s/4}.            \tag{GRB8}
\]

Here `epsilon<=1/16`, `log(1-2epsilon)>=-4epsilon`, and
`log(1+C_1 alpha)<=C_1 alpha`. The distance estimate remains valid
when either level set is empty, with the classifier assigned the
nonempty label. Use a Borel nearest-level-set classifier of the noisy
position `X_t+rG`, observing exact time t. It observes neither N nor V.

If the current source is in the appropriate level set and
`|rG|<D_s/2`, this classifier gives the correct tag. Markov's inequality
with GRB6, the original beta moment, and the count-tail event yield

\[
 \int_0^{T_*}E\operatorname{Var}(I\mid t,X_t+e^{-s}G)dt
 \le C_*\left\{\frac{R^\sigma(n+1)}s+R^{-\beta}
                                  +e^{-3s/4}\right\}
                      +T_*P(N_{T_*}\ge n).
                                                        \tag{GRB9}
\]

For example the Gaussian error term follows from
`P(|G|>=D_s/(2r))<=C exp(-3s/4)` by the first Gaussian moment; its
actual tail is smaller. Squared Bayes loss is bounded by the error
of this binary classifier. The count cap is dropped only by its
unconditional tail probability. No posterior is conditioned on a rare
count event, and physical futures after the nth mark remain unchanged.

## GRB3. Optimize the genuine original-law estimate

The inherited count bound is

\[
 P(N_{T_*}\ge n)\le(e q_JT_*/n)^n\quad(n>q_JT_*).
                                                        \tag{GRB10}
\]

Put

\[
 L(s)=1+\frac{\log(2+s)}{\log(e+\log(2+s))}.
\]

As in OLU2, choose an integer `n(s)<=C_*L(s)` for which the right
side of GRB10 is at most `C_*(2+s)^(-2)`. Taking

\[
 R(s)=\max\left\{1,
           \left(\frac{s}{n(s)+1}\right)^{1/(\sigma+\beta)}
           \right\}
                                                        \tag{GRB11}
\]

in GRB9 proves

\[
 \boxed{\quad
 \int_0^{T_*}E\operatorname{Var}(I\mid t,X_t+e^{-s}G)dt
       \le C_*\left[\frac{L(s)}s\right]^{\theta_1},
 \qquad \theta_1=\frac{\beta}{\sigma+\beta}>0,
 \quad s\ge s_0,\quad \alpha s\le1+\sigma.
 \quad}                                                 \tag{GRB12}
\]

Enlarge constants on the bounded s range where the maximum in GRB11
equals one. All constants may depend on d, the stable bounds, beta,
the fixed horizon and its original moment bounds. The exponent no
longer contains d. It strictly improves OLU's
`theta_0=beta/(d+sigma+beta)` for every d>=1.

The radius R depends on the observation scale s. This causes no
quantifier difficulty: Bayes risk is bounded by the error of any
common measurable classifier at that scale. Both the count cap and
the radius are fixed before alpha tends to zero for a fixed s.
Their simultaneous dependence on s is also allowed in the explicit
range of GRB12. No new profile normalization is introduced.

## GRB4. A square-root logarithmic rate for the actual compact-anchor family

The beta-moment version above applies to the general MRP initial-law
interface. In the actual DSC sharp-failure application, both initial
velocity laws are supported in ONE fixed receiving annulus. Write
`|V_0|<=R_0` for this structural bound. The upper stable row and zero
symmetric drift then give the stronger tail estimate

\[
 P\left(\sup_{t\le T_*}|V_t|>R\right)
                  \le C_*R^{-\sigma}\qquad(R\ge2R_0+1).
                                                        \tag{GRB13}
\]

For completeness, split the actual jumps at R/4. The probability of a
larger jump by T_* is at most `C Lambda T_* R^(-sigma)`. On its
complement the displacement from V_0 is the compensated smaller-mark
martingale, whose quadratic variation has expectation at most
`C Lambda T_* R^(2-sigma)`. Doob at displacement R/2 proves GRB13.
Evenness removes every annular compensation drift. No sigma-th moment
or first moment at infinity is asserted. The same argument works for
every fixed `0<sigma<2`.

Replace the velocity-tail term in GRB9 by GRB13 and take

\[
 R(s)=\max\left\{2R_0+1,
              \left(\frac{s}{n(s)+1}\right)^{1/(2\sigma)}
              \right\}.
                                                        \tag{GRB14}
\]

The actual compact-anchor sharp family therefore satisfies

\[
 \boxed{\quad
 \int_0^{T_*}E\operatorname{Var}(I\mid t,X_t+e^{-s}G)dt
         \le C_*\sqrt{\frac{L(s)}s},\qquad
 s\ge s_0,\quad\alpha s\le1+\sigma.
 \quad}                                                 \tag{GRB15}
\]

This improves the exponent to one half for all dimensions and all
orders in the target range. It is a tail estimate for this actual
compact initial family, not a claim that the unrestricted MRP
beta-moment hypothesis implies a sigma-order tail. The constants and
lower scale threshold may depend on the fixed original receiving
annulus; that annulus does not grow with alpha or s.

## GRB5. Scope and dependencies

All original-law compactness, spatial-tag identification and common
forward-row conclusions OLU3--5 remain valid with this improved rate.
Their qualitative content was already established in OLU. The new
content is GRB5--6 and the stronger exponent in GRB12.

The estimates supply the improved rate to CGT's outgoing-position
trace and to RWT's selected-time domination. It does not supply a
positive lower bound on cross-color spatial overlap or a transport
chain rule for the limiting partition. A logarithmically decaying
classification error remains insufficient by itself to divide a
microscopic finite difference by its physical time length.

Exact sources:

- OLU, `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  frozen `dff516979027fa63cb85d0d789f7e5fd17514f06`, completely read;
  GRB3 and GRB10 are its actual-law inputs, with their original
  hypotheses and overshoot payments retained.
- FST, `defect_full_tail_spatial_terminal_test.md`, frozen
  `9bc387cfcbcfb491f385b17f5e9fb3ca1138378e`: the growing common
  receiver-ball comparison there is quadratic and uses the full-tail
  energy. GRB5 applies the same volume cancellation to OLU's stronger
  LINEAR capped receiver estimate, yielding the new fixed-s rate.
- MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  frozen `24bf43568433987c8b6f000bae1ca60d227d8b25`: the actual normalized
  family, retained tag, martingale, clipping and moment package is
  unchanged.
- DSC, `../../direct_same_time_contact_overlap_reduction_20261027a.md`,
  frozen `05030514477db8193b9b0181d14d1831ad114ec6`, DSC3.2: the two
  common initial receiving-velocity laws are uniform
  on one fixed compact annulus. GRB13--15 use this more specific
  sharp-target application of MRP.

The authoritative target is unchanged and remains unresolved.
