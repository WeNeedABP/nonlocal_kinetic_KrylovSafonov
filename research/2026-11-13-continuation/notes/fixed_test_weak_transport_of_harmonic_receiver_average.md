# Fixed-test weak transport of the literal harmonic receiver average

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **HWT**, version 1.
Status: proved auxiliary weak-current reduction; independent audit requested.
The high-pass covariance remains open.

Exact inputs:
- HRP v1 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71,
  independently audited at b3e12cfb58d8330647660f00154678128490837b;
- BTR-H v1 45286c29866f9e90c407c830de4563570dc5a5e6;
- BTR-U v2 49bf86b86b85dc08703200a2a3753f6cdb52e1de;
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.

HRP correctly does not give a pointwise PDE or a uniform derivative bound
for its spatial average bar U. There is nevertheless a paid SIGNED weak
transport identity against fixed smooth tests. Its square renormalization
also has this property. The exact potential and true first source remain
visible. A time-active dictionary selector cannot be inserted for free;
a valid endpoint-selected implementation is given below.

## 1. The same natural law and two small difference fields

Keep the full natural generator
\[
 {\cal A}_S=\partial_t+v\cdot\nabla_x+L_{Q_S},
\]
its actual first-source population, and its SAME pre-reward harmonic
field U. Let
\[
 \bar U(t,x)=\int\eta(y)U(t,x,y)dy,\quad
 e_1=U-\bar U,\qquad e_2=U^2-\bar U^2.
\]
At each fixed classical stage these are legitimate smooth functions.
The derivatives may depend on that stage. The following estimates do not.

HRP and NLA give, on the fixed strip,
\[
 \int E^S|e_r(t,Z_t)|dt\le C d_j,\quad r=1,2,
 \qquad
 \int E^S\Gamma_{Q_S}U\,dt\le C d_j.                   \tag{HWT1}
\]
The same aggregate true first-source integral of |e_r| is at most
C d_j, by HRP8 and the triangle inequality. All finite source masses
and observed/hidden birth conventions stay as prescribed.

Because bar U is spatial, it has no physical velocity jump:
\[
 {\cal A}_S(\bar U^r)=T(\bar U^r),\qquad
 \Gamma_{Q_S}(\bar U^r,\chi)=0,\qquad
 T=\partial_t+v\cdot\nabla_x.
\]
Meanwhile
\[
 {\cal A}_S U=0,\qquad {\cal A}_S(U^2)=\Gamma_{Q_S}U,
 \qquad \Gamma_{Q_S}(U^r)\le r^2\Gamma_{Q_S}U.           \tag{HWT2}
\]
These are fixed-stage identities, not limiting differentiated equations.

## 2. Fixed smooth tests: exact potential and source

First take an ordinary fixed smooth natural-law test chi for which
chi, A_S chi and sqrt(Gamma_QS chi) are uniformly bounded.
The exact product rule gives
\[
 \begin{split}
 \int_a^b E^S[\chi\,T(\bar U^r)]dt
 ={}&-[E^S(e_r\chi)]_a^b
    +\int_a^b E^S[e_r{\cal A}_S\chi]dt\\
   &+\int_a^b E^S[\Gamma_{Q_S}(U^r,\chi)]dt
    +\int_a^b E^S[\chi\,{\cal A}_S U^r]dt
    +{\rm Src}(e_r\chi).
 \end{split}                                            \tag{HWT3}
\]
Src is the signed integral over the TRUE first-source measure during
the interval. The source is not replaced by a later product receiver.
Formula HWT3 follows by applying the full forward product rule to
e_r chi and retaining both endpoint faces.

By HWT1--2 the first bulk term is O(C_chi d_j), the U^2 generator term
is O(C_chi d_j), and the source term is O(C_chi d_j).
Cauchy--Schwarz for the FULL jump bilinear form gives
\[
 \left|\int E^S\Gamma_{Q_S}(U^r,\chi)dt\right|
 \le r\left(\int E^S\Gamma_{Q_S}Udt\right)^{1/2}
        \left(\int E^S\Gamma_{Q_S}\chi dt\right)^{1/2}
 \le C_\chi\sqrt{d_j}.                                 \tag{HWT4}
\]
No tail or non-even natural drift has been discarded. The endpoint
potential is kept exactly unless a separate endpoint payment is made.

Thus T(bar U) and T(bar U^2), tested on this SAME population against
a fixed test, have a vanishing signed bulk current plus a small
difference potential. This is not an estimate of their total variation.

## 3. Exact original-law endpoint weights

The tests needed for BTR are not inserted by identifying the original
and natural populations. Let s=g_S be the old Student ground,
a_S=int r_0 s the natural birth normalizer, and b_0 the fixed positive
normalizer of the JBP endpoint-weighted population. Fiberwise after
a true birth S, put
\[
 A_t=\int_S^t{\cal V}_S(r,Z_r)dr,\qquad |A_t|\le C,
\]
so that the natural path density is
s(V_t)a_S^{-1}e^{-A_t} relative to the original product-born law.

For an original smooth test chi(t,z;T,Y,Z), define on the SAME natural
path the adapted test weight
\[
 H_t^\chi={a_S\over b_0}\,e^{A_t}
                  {\chi(t,Z_t;T,Y,Z)\over s(V_t)}.       \tag{HWT5}
\]
Then for every integrable parent observable F,
\[
 b_0^{-1}E_{\rm original}[\chi F]=E^S[H^\chi F].         \tag{HWT6}
\]
The exponential path factor is retained. It is not replaced by a
new phase density.

The exact gauge identity gives the drift and jump bracket of H:
\[
 b_H={a_S\over b_0}{e^{A_t}\over s(V_t)}
          (\partial_t+v\cdot\nabla_x+L_q)\chi,
\]
\[
 \Gamma(H)
 =({a_S/b_0})^2 e^{2A_t}
       \Gamma_{Q_S}(\chi/s).                            \tag{HWT7}
\]
The extra finite-variation term V_S from exp(A_t) cancels the
ground-state reaction in precisely this formula.

Use now the actual BTR tests
\[
 G=g(v)h(x+(T-t)v+\epsilon Z),\qquad
 \chi_0=G,\quad \chi_1=G\Phi(x+(T-t)v+\epsilon Z,v-Y),
                                                               \tag{HWT8}
\]
with Phi one member of a FIXED finite dictionary. Along transport,
both G and Phi have their exact ballistic cancellation.

For these tests, and for fixed smooth time cutoffs multiplying them,
\[
 |H^\chi|+|b_H|+\sqrt{\Gamma(H^\chi)}
       \le C_{\mathcal D}(1+|Y|)^k                      \tag{HWT9}
\]
for some fixed k, uniformly in the hidden phase, Gaussian sample,
native classical stage, and horizon in its fixed compact range.
Here the right side has every required finite auxiliary moment.

To check HWT9, first and second physical velocity derivatives of the
complete test have only polynomial growth in F,D. The factors h(F)
and g(v)/s(v) absorb that growth, leaving a polynomial in Y.
Original small marks are paired and use their finite second moment.
For the original full large drift in HWT7, the bounded predictor
gives |chi(v+w)|<=g(v+w)<=C s(v+w); the Student convolution bound
int_[|w|>1]s(v+w)nu(dw)<=C s(v) supplies the required division by s(v).
The natural large rate in the bracket is uniformly finite, and the
function chi/s and its first velocity derivative have the same
polynomial-in-Y bound. No q derivative or native U derivative is used.

The product formula HWT3 remains exact with the semimartingale test
H^\chi: replace A_S chi by b_H and Gamma(U^r,chi) by the predictable
jump cross term with H. Its right side still has bulk bound
C_D(d_j+sqrt(d_j)) after auxiliary averaging, by HWT9.
By HWT6 its left side is exactly the required ORIGINAL
endpoint-weighted transport pairing.

## 4. How the endpoint potentials are paid

At an individual arbitrary deterministic time, HRP7 alone does not
bound |E^S e_r H| by C d_j. We do not assert that stronger statement.

For a fixed positive copy floor tau_f, however, the fine endpoint is
t=T-tau_f. Integrating the horizon over a fixed interval and using
HWT9 gives
\[
 \int_T |E^S[e_r(T-\tau_f)H^\chi_{T-\tau_f}]|\,dT
      \le C_{\mathcal D}\int_t E^S|e_r(t,Z_t)|dt
      \le C_{\mathcal D}d_j.                           \tag{HWT10}
\]
The physical population and U are the same for every horizon.
At the zero-population initial edge the potential is zero.
If one instead starts at the true product-birth edge, its aggregate
source value is paid by HRP8. These are the endpoint conventions
needed here; a generic moving endpoint with uncontrolled time
multiplicity is not covered.

Therefore, for source-to-fine intervals and a fixed floor as above,
\[
 \left|\int_T\int
       E_{\mathcal N}[T(\bar U^2)-2\Phi\,T\bar U]
                   \,dt\,dT\right|
       \le C_{\mathcal D}(d_j+\sqrt{d_j}),               \tag{HWT11}
\]
where the two terms use chi_0 and chi_1 respectively.
This is the exact explicit transport contribution to the
bar U squared-loss ledger. It is a SIGNED integrated bound.
It does not give a pointwise PDE, a spatial modulus, or a bound on
the absolute transport variation of bar U.

## 5. Select at the fine endpoint, then keep the predictor fixed

A pointwise-in-time active finite-dictionary selector cannot be
substituted into HWT3 without further work. Its switches differentiate
the test weight and can create an additional variation. Uniform bounds
for each fixed test do not control arbitrarily many such switches.

There is a valid implementation that needs no switching claim.
For each fixed fine floor and each horizon T, select a dictionary
member minimizing the desired fine-endpoint risk, with a fixed tie
rule. Hold that SAME member fixed along the whole source-to-fine
characteristic at that T. Its choice may depend measurably on T,
but there is no time derivative of that choice inside a characteristic.

BTR-U gives the required uniform fine approximation from one finite
dictionary chosen before the native limit. Its argument also applies
to the bounded target bar U. The initial population is zero for
every predictor. The binary source lower bound is valid for every
predictor; HRP's aggregate source comparison transfers it to bar U.
All HWT test estimates are uniform over the finite dictionary.
Thus the endpoint-selected implementation preserves the source and
fine faces and makes HWT11 legitimate.

For several deterministic floors, repeat this construction at each
floor. All fixed model parameters precede the native limit. Averaging
a fixed normalized floor family does not require differentiating
its selected model along time.

## Remaining obstruction

This result makes one limited use of the fixed future reward stronger:
its literal reset fidelity permits a weak spatial-label transport
payment against fixed dictionary tests, without uniform U derivatives.

It does NOT pay the original physical current of that spatial label.
The coefficient remains correlated with the hidden spatial state
after conditioning on (F,D). The exact spatial high-pass covariance
and the finite-model refit term identified in HRP13 remain. The true
source, full physical receiver, and any retained BTR-H negative forms
must still be kept in an eventual closing estimate.
