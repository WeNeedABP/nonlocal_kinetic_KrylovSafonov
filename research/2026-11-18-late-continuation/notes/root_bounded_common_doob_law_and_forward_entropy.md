# A genuine common Doob law with a bounded likelihood and forward entropy

**DBC31 v1, 18 November 2026.** Author: `/root`.
Status: proposed auxiliary actual-law construction; independent audit
requested. This does not prove the signed observation gate or the target.

The reverse entropy in NBL/CFR cannot be converted pointwise into forward
entropy. A different route is available: the bounded positive common
submartingale defines an actual probability change with a bounded
likelihood. Its forward entropy is then paid on that explicitly changed
law. The transformed jump row is generally asymmetric; this is not a
new law in the original increment-even coefficient class.

## 1. Exact common field, source absorption, and stopping convention

Start with CFR31 v1, frozen blob
`f90baeb3bc9fbc4d07eb387a0014198c73a03b51`, itself then under audit.
Its direct input is the actual CPB common folded law, the original bit,
and DFB's amplified deterministic barrier. All assertions below can
equivalently use those explicit sources directly. Fix the classical
index, positive alpha, theta, and finite strip `[0,H]`.

Absorb the original nonnegative source bound by adding

\[
 E_j(t)=\int_t^H e_j(s)\,ds
\]

to the barrier, and set

\[
 \widehat F_j=H_j^{\rm fold}+B_j+E_j,
 \qquad h_j=e^{-k\widehat F_j},\qquad k=\theta/\alpha.
                                                               \tag{DBC1}
\]

This is a current-time deterministic correction, with nonpositive time
derivative and zero jump generator. Before the true box exit,
`widehat F_j` is a nonnegative supermartingale with the original
nonnegative native curvature losses retained. Globally `0<h_j<=1`.
At the fixed compact entrance

\[
 \mathbb E\widehat F_j(0,Z_0)\le C_H\alpha+o_j(1),       \tag{DBC2}
\]

where `j->infinity` is taken at fixed alpha. At every true receiving
point outside the box, `h_j<=eta_(alpha,j)->0`.

Let `tau_j` be the actual box exit. In this note keep the process

\[
 H_t=h_j(t\wedge\tau_j,Z_{t\wedge\tau_j})
\]

constant at its **literal positive receiving value** after exit. Do not
replace it by zero. Then `0<H_t<=1`, and the full exponential chain
formula makes it a bounded submartingale on the original law `P`.
Write its Doob--Meyer decomposition as

\[
 H_t=H_0+M_t+A_t,\qquad A_0=0,\qquad dA_t\ge0.          \tag{DBC3}
\]

Here `A` is continuous and predictable. The jump compensators are
continuous-time compensators, and any retained fold/Tanaka finite
variation loss is continuous. The martingale has no continuous
martingale part. These facts also follow by the same local jump/Tanaka
approximation used in CPB. Positivity and local compact containment
make `1/H` locally bounded along every fixed-stage stopped path.

## 2. A bounded positive likelihood, including the initial tilt

Put

\[
 m_0=\mathbb E_P H_0>0,\qquad
 C_t=\int_0^t H_{s-}^{-1}\,dA_s,
 \qquad D_t={H_t\over m_0}e^{-C_t}.                     \tag{DBC4}
\]

Integration by parts, using continuity of `A`, gives

\[
 dD_t={e^{-C_t}\over m_0}\,dM_t.
\]

Thus `D` is a positive local martingale. It obeys the deterministic
bound `D_t<=1/m_0`; localization and bounded convergence make it a true
martingale with `E D_t=1` and initial value `D_0=H_0/m_0`. Define one
probability law on the whole finite path space by

\[
                  d\mathbb Q=D_H\,dP.                  \tag{DBC5}
\]

The initial probability is tilted by the common phase field `H_0`.
The bit is retained. The density process and every subsequent phase
characteristic are independent of that bit given the original phase;
this is a common transformation of the original phase family.

Jensen and DBC2 give

\[
 m_0=\mathbb E e^{-k\widehat F_j(0,Z_0)}
       \ge e^{-k\mathbb E\widehat F_j(0,Z_0)},
 \qquad -\log m_0\le C_H\theta+o_j(1).                  \tag{DBC6}
\]

The true box receiving value is kept precisely so the stopped density
remains a positive martingale. Nevertheless its actual exit probability
under the new law is small:

\[
 \mathbb Q(\tau_j\le H)
   =\mathbb E_P[1_{\tau_j\le H}D_{\tau_j}]
   \le {\eta_{\alpha,j}\over m_0}\longrightarrow0.       \tag{DBC7}
\]

Every nonnegative original path test transfers with factor `1/m_0`.
This is a proved bounded likelihood, not a comparison between unrelated
stable martingale selections.

The total-variation convention is `TV(Q,P)=sup_A|Q(A)-P(A)|`.
Since `D<=1/m_0`, one has `min(D,1)>=m_0 D`, and hence

\[
 \operatorname{TV}(\mathbb Q,P)\le1-m_0
       \le1-e^{-C_H\theta-o_j(1)}.                       \tag{DBC8}
\]

It is `O(theta)+o_j(1)` if theta is small. No small-theta assumption is
made when a different part of the research fixes theta large.

## 3. The new jump characteristics and the correct entropy direction

At a pre-exit actual jump, continuity of `C` gives

\[
 {D_t\over D_{t-}}={h_j(t,z+(0,w))\over h_j(t,z)}=:r_j(t,z,w)>0.
                                                               \tag{DBC9}
\]

Bayes' formula in the compensated jump identity, first on bounded
annuli and localizations, identifies the actual new mark density as

\[
 q_j^{,h}(t,z,w)=q_j(t,z,w)r_j(t,z,w).                  \tag{DBC10}
\]

The kinetic identity `X'=V` is unchanged before exit. There is no new
continuous velocity covariance. Relative to the original symmetric
small-mark truncation the new velocity drift is

\[
 b_j^h(t,z)=\int_{|w|\le1}wq_j(t,z,w)(r_j(t,z,w)-1)\nu(dw).
                                                               \tag{DBC11}
\]

At every fixed classical source localization the integral is legitimate
by the quadratic small-mark bound and evenness of the original row.
The transformed row generally is **not even** and has no claimed
structural pointwise lower or upper bound. Original coefficient-class
theorems cannot be applied to it without a new argument.

The entire path entropy has a direct upper bound:

\[
 \mathcal H(\mathbb Q\mid P)
   =\mathbb E_P[D_H\log D_H]\le-\log m_0.               \tag{DBC12}
\]

The exact jump-entropy chain formula is

\[
\begin{split}
 \mathcal H(\mathbb Q\mid P)
 &=\mathcal H(\mathbb Q_0\mid P_0)\\
 &\quad+\mathbb E_{\mathbb Q}
    \int_0^{H\wedge\tau_j}\!\int q_j(t,Z_{t-},w)
       [r_j\log r_j-r_j+1]\nu(dw)dt.                    \tag{DBC13}
\end{split}
\]

Here is a localization justification. The density is a pure-jump
stochastic exponential after its initial tilt, with jump ratio `r_j`.
Apply the jump formula to its logarithm on bounded annuli and where
`H` is bounded below. Under the law DBC5 the compensator is `q_j r_j`;
the compensator of the logarithmic expression is consequently
`q_j(r_j log r_j-r_j+1)`. This yields DBC13 on the stopped localization.
The initial entropy is nonnegative. The density remains bounded by
`1/m_0`, so the expectations of `D log D` pass by bounded convergence
as the localizations are removed (`x log x` is continuous at zero).
The nonnegative compensator integrals pass monotonically/Fatou, and
the usual exhaustion gives the displayed equality. In particular the
inequality needed below follows already from Fatou, without assuming
unproved uniform integrability of an unbounded logarithmic martingale.

Combining DBC6 and DBC12--13 proves

\[
 \boxed{\quad
 \mathbb E_{\mathbb Q}\int_0^{H\wedge\tau_j}\!\int
        q_j[r_j\log r_j-r_j+1]\nu(dw)dt
                       \le C_H\theta+o_j(1).\quad}       \tag{DBC14}
\]

This is forward entropy on the **new** actual law. It is not a bound
for this integrand under the old `P`, and it does not compare an even
state-dependent stable row with a constant stable baseline.

## 4. Paid small-mark drift and quadratic variation

Let `K` denote the left side of DBC14 and let `0<delta<=1`. For
`Psi(r)=r log r-r+1`, elementary convex duality gives, for `x>=0`,

\[
 x|r-1|\le\Psi(r)+e^x-1-x.                             \tag{DBC15}
\]

Apply this with `x=eta|w|`, integrate over `|w|<=delta`, and use the
unchanged original bound `q_j<=Lambda'`. When `eta delta<=1`,

\[
 \mathbb E_{\mathbb Q}\int_0^{H\wedge\tau_j}
  \left|\int_{|w|\le\delta}wq_j(r_j-1)\nu(dw)\right|dt
       \le {K\over\eta}+C\Lambda'H\eta\delta^{2-\sigma}.
                                                               \tag{DBC16}
\]

Choose the minimizing eta if it is at most `1/delta`, and otherwise
choose `1/delta`. This proves the uniform bound

\[
 \mathbb E_{\mathbb Q}\int|b_{j,\le\delta}^h|dt
 \le C\left[\sqrt{K\Lambda'H}\,\delta^{1-\sigma/2}
                              +K\delta\right].          \tag{DBC17}
\]

In the second case the defining inequality for that case absorbs the
remaining baseline term into `K delta`. Since `sigma<2`, the right side
tends to zero with delta at fixed K.

Similarly, the dual bound `rx<=Psi(r)+e^x-1`, applied with
`x=|w|^2/delta^2`, gives

\[
 \mathbb E_{\mathbb Q}\int_0^{H\wedge\tau_j}\!\int_{|w|\le\delta}
      |w|^2q_j^{,h}\nu(dw)dt
           \le K\delta^2+C\Lambda'H\delta^{2-\sigma}.    \tag{DBC18}
\]

These are actual transformed-characteristic bounds, not surrogate
characteristics for the original law. The bounded likelihood separately
transfers every original unconditional maximal moment by `1/m_0`.
No uniform conditional-in-birth estimate is inferred from that one
global initial normalization.

## 5. Exact scope and continuation point

The construction closes a specific entropy-orientation issue: a paid
forward jump entropy is available after an explicit common Doob change
of law with the initial tilt and true exits retained. It cannot be
inserted into the old native-current integrals without the corresponding
likelihood factors. Its transformed drift and asymmetric row remain
part of every subsequent argument.

The next executable action is to express the shared-receiver/Jensen
current on this law and determine whether DBC14--18 pay the compatible
observation dilation. Any such argument must keep the common initial
tilt, the positive finite-variation multiplicative functional, and the
actual receiver ratio. Neither bounded likelihood nor finite entropy
alone proves the target.
