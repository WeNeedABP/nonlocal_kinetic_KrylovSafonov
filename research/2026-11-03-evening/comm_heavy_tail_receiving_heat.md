# Full receiving heat and absolute terminal-strip work for a heavy-tail posterior

Date: 2026-11-04. Author: `/root/communication2`, incorporating the
delta-uniform logarithmic refinement proposed independently by `/root`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: RHT.

The original law, terminal time and posterior remain those of HOC.
The new result bounds the positive receiving heat and the absolute
entropy work separately on the final strip. The bound is uniform down
to the unregularized logarithmic entropy. It does not control the
earlier buffered excess or the rough sharp profile at a receiving clock.

## RHT1. Kernel estimates inherited by a bounded convolution

Fix d>=1, 0<sigma<2 and 0<beta<=sigma. Write

\[
 p(z)=c_{d,\beta}(1+|z|^2)^{-(d+\beta)/2},\qquad
 \nu(dz)=|z|^{-d-\sigma}dz.
\]

For any measurable B with 0<=B<=1, put U=p*B. In addition to HOC's
absolute centered-generator inequality, the following estimates hold:

\[
 \int|\delta_z^2U(y)|\nu(dz)
                       \le C\min(U(y),1-U(y)),                 \tag{RHT1}
\]

\[
 |\nabla U(y)|\le C\min(U(y),1-U(y)),\qquad
 \int_{|z|>1}U(y+z)\nu(dz)\le C U(y),                         \tag{RHT2}
\]

and the final receiving inequality also holds with U replaced by 1-U.
Both functions have the two-sided shift comparison

\[
 C^{-1}(1+|z|)^{-D}U(y)
  \le U(y+z)\le C(1+|z|)^D U(y),\qquad D=d+\beta,             \tag{RHT3}
\]

and likewise for 1-U. Constants may change between displays.

For RHT1, convolve HOC2 with B and then with 1-B. The same argument
with |grad p|<=Cp proves the gradient assertion. RHT3 follows directly
from the polynomial shift ratio for p, by integrating the nonnegative
function B (or 1-B).

For the remaining full-tail assertion, it is enough to prove

\[
 \int_{|z|>1}p(y+z)\nu(dz)\le Cp(y).
\]

Put R=(1+|y|^2)^(1/2). For R bounded the assertion follows from the
bounded density and the finite mass of nu outside the unit ball. For
R large, split at |z|=R/2. The part 1<|z|<=R/2 is at most Cp(y)
times a fixed finite mass. On |z|>R/2, use the total mass of p to get
C R^(-d-sigma)<=Cp(y), where beta<=sigma is used. Convolution gives
RHT2. This includes every large receiving mark.

These bounds also yield

\[
 \int|U(y+z)-U(y)|^2\nu(dz)
                         \le C\min(U(y),1-U(y)).              \tag{RHT4}
\]

On |z|<=1, the relative gradient and local shift comparison bound the
increment by C|z|min(U(y),1-U(y)); integrate its square. On |z|>1,
the square is at most U(y+z)+U(y), and also at most
(1-U(y+z))+(1-U(y)); apply RHT2 to both choices.

## RHT2. A delta-uniform logarithmic receiving bound

Fix a bit i. Let w=|U(y)-i| be the wrong probability and c=1-w the
correct probability. Define

\[
 \Psi(w)=w\log(e/w),\qquad \Psi(0)=0,
\]

\[
 \phi_i^\delta(u)=-\log\frac{\delta+(1-i)(1-u)+iu}{1+2\delta},
                  \qquad 0\le\delta\le1/2.                    \tag{RHT5}
\]

For delta=0 suppose the relevant correct convolution is positive.
In the posterior application with both tag masses positive, both
convolutions are strictly positive everywhere. A degenerate single-tag
population has zero relevant error and can be omitted.

Let B_phi(u,u')=phi(u')-phi(u)-phi'(u)(u'-u). Then

\[
 \boxed{\quad
 \int B_{\phi_i^\delta}(U(y),U(y+z))\nu(dz)
                           \le C\Psi(w),
 \quad}                                                       \tag{RHT6}
\]

uniformly in delta. Also

\[
 |(\phi_i^\delta)'(U(y))|
           \int|\delta_z^2 U(y)|\nu(dz)\le Cw,                \tag{RHT7}
\]

\[
 \int|\delta_z^2(\phi_i^\delta\circ U)(y)|\nu(dz)
                              \le C\Psi(w).                  \tag{RHT8}
\]

Here is the full-tail proof of RHT6. Write c'=1-|U(y+z)-i|,
q=delta+c and q'=delta+c', and set R=q'/q. The Bregman term is exactly

\[
                       R-1-\log R.                           \tag{RHT9}
\]

For |z|<=1, R is bounded above and below by fixed constants, by
RHT3 for c, with the added constant delta preserving the comparison.
The relative gradient and local comparison give

\[
 |R-1|\le C|z|\frac{\min(c,w)}{\delta+c}.
\]

If w<=1/2, the last ratio is at most 2w. If w>1/2, it is at most
one. Since R-1-log R<=C(R-1)^2 in the indicated compact range, the
near contribution is bounded by Cw int_(|z|<=1)|z|^2 nu(dz).

For |z|>1, RHT2 gives

\[
 \int_{|z|>1}c'\nu(dz)\le Cc,\qquad
 \int_{|z|>1}w'\nu(dz)\le Cw,
 \qquad w'=1-c'.                                             \tag{RHT10}
\]

Moreover RHT3, also after addition of delta, gives

\[
                  |\log R|\le C+D\log(1+|z|).                \tag{RHT11}
\]

If w>=1/4, the integral of R over this region is bounded by
C(delta+c)/(delta+c)=C, and the logarithmic bound has finite integral.
Thus the far Bregman integral is at most C<=C Psi(w).

If w<1/4, then q>=3/4. On the part R>=1,
R-1-log R<=R-1<=(c'-c)_+/q<=Cw, which has total integral at most Cw.
On the part R<1 with w'<=1/2, both q and q' are bounded below, so
-log R<=C|c-c'|<=C(w+w'); RHT10 pays this by Cw.
It remains to consider E={|z|>1,w'>1/2}. Its nu mass is at most Cw
by RHT10. The stable tail of log(1+|z|) is exponentially decreasing:

\[
 \nu\{|z|>1:\log(1+|z|)>s\}\le C e^{-\sigma s}
\]

for all sufficiently large s. Layer cake consequently gives

\[
 \int_E[1+\log(1+|z|)]\nu(dz)
                        \le Cw\log(e/w).                     \tag{RHT12}
\]

Apply RHT11 on E. This proves RHT6 without a delta-dependent constant.

For RHT7, use RHT1 and

\[
 \frac{\min(c,w)}{\delta+c}\le2w.
\]

Finally, the centered chain identity is

\[
 \delta_z^2(\phi\circ U)
  =\phi'(U)\delta_z^2U+B_\phi(U,U_+)+B_\phi(U,U_-).
\]

Taking its absolute value and using RHT6--7 proves RHT8.

## RHT3. Application to one additive continuation

Retain HOC's actual original law (I,X,V), fixed deterministic terminal
time tau, strip length h_0, and independent observation with density
p_(beta,ell). Its two tagged observed densities define posterior b and
Bayes risk r. Put F=p_(beta,ell)*b.

Let a(t,w) be any deterministic measurable even additive reference row
with a fixed upper stable bound. Its backward expectation u^a of F has
the form

\[
 u^a(t,x,v)=(p_{\beta,\ell}*B_t)(x+(\tau-t)v),
                      \qquad 0\le B_t\le1,                   \tag{RHT13}
\]

because the additive terminal spatial noise can be convolved with b.
No derivative of that row or of B_t is required. Set

\[
             \gamma(t)=((\tau-t)/\ell)^\sigma.               \tag{RHT14}
\]

Scaling z=(tau-t)w/ell in RHT1--8 gives all those estimates in velocity
with the additional factor gamma(t). At t=tau, u^a is independent of
velocity and these receiving quantities are zero.

Let k be the ORIGINAL actual predictable row, with fixed upper bound.
Its receiving heat is

\[
 H_{i,\delta}^k(t,x,v)
   =\int B_{\phi_i^\delta}(u^a(t,x,v),u^a(t,x,v+w))
                                                k_t(w)\nu(dw).
\]

For the actual retained bit, put w_t=|u^a(t,X_t,V_t)-I|. Pointwise in
the source and its actual history,

\[
 \left|(\phi_I^\delta)'(u^a)(L_k-L_a)u^a\right|
                                   \le C\gamma(t)w_t,
 \qquad
 H_{I,\delta}^k\le C\gamma(t)\Psi(w_t).                       \tag{RHT15}
\]

Thus the absolute value of the local signed entropy excess, and also
the sum of the absolute coefficient work and positive heat, are bounded
by C gamma(t) Psi(w_t), uniformly for 0<=delta<=1/2. The same estimates
apply to any other actual row with the displayed upper bound. They
do not replace its compensator.

## RHT4. Absolute work and heat on the ordinary final strip

Assume h_0^(1+sigma)/ell^sigma is bounded by a fixed constant. HOC's
same-posterior comparison at every original stopping birth gives

\[
 E w_t\le\varepsilon:=\min(1,C_0r),
                          \qquad \tau-h_0\le t\le\tau.       \tag{RHT16}
\]

The function Psi is nondecreasing and concave on [0,1]. Jensen and
RHT15 therefore imply

\[
 \begin{split}
 &E\int_{\tau-h_0}^\tau
  \left[\left|(\phi_I^\delta)'(u^a)(L_k-L_a)u^a\right|
                          +H_{I,\delta}^k\right]dt\\
 &\hspace{15mm}\le
 C\frac{h_0^{1+\sigma}}{(1+\sigma)\ell^\sigma}
                                      \Psi(\varepsilon).
 \end{split}                                                \tag{RHT17}
\]

In particular, at HOC's choice ell=h_0^((1+sigma)/sigma),

\[
 \boxed{\quad
 E\int_{\tau-h_0}^\tau
  \left[\left|(\phi_I^\delta)'(u^a)(L_k-L_a)u^a\right|
                          +H_{I,\delta}^k\right]dt
                              \le C r\log(e/r),
 \quad}                                                       \tag{RHT18}
\]

with value zero when r=0. This controls positive heat separately and
controls the integral of the absolute local excess, not merely the
absolute value of its expected signed integral. Its constant is
independent of delta, the particular additive reference and the sharp
family index. The full receiving tail was included in RHT10--12.

## RHT5. Unregularized endpoint entropy and its exact ledger

Let Z be the independent observation noise defining the original
posterior, and let b_I mean b for I=1 and 1-b for I=0. The nonnegative
original log loss has expectation

\[
 H=E[-\log b_I(X_\tau+\ell Z)]
                 =E[h_{\rm bin}(b(X_\tau+\ell Z))]
                              \le C r\log(e/r).              \tag{RHT19}
\]

To verify the last bound, put m_B=E min(b,1-b). Then r<=m_B<=2r and
concavity of binary entropy gives H<=h_bin(m_B)<=C r log(e/r),
where e inside the logarithm is Euler's constant.

HOC compares every nonnegative observed loss, including this unbounded
log loss, by monotone truncation. Jensen first through the independent
observation and then through the additive continuation gives, for
EVERY original stopping time rho in the strip,

\[
 E[-\log c_I(u^a(\rho,X_\rho,V_\rho))]
                       \le C H\le C r\log(e/r).              \tag{RHT20}
\]

Here c_I(u)=(1-I)(1-u)+Iu. The same original terminal posterior is used
at every birth; no new posterior is fitted to the replacement law.

Consequently the regularized immutable-label Dynkin ledger on this
strip passes to delta=0. The endpoint entropies converge dominatedly,
since phi_i^delta(u)<=phi_i^0(u)+log 2. The coefficient work is dominated
by the first bound in RHT15. The Bregman heat increases as delta
decreases: for fixed positive c,c', differentiating RHT9 gives

\[
 \frac{d}{d\delta}B_{\phi_i^\delta}
                   =-\frac{(c'-c)^2}{(\delta+c)^2(\delta+c')}
                   \le0.
\]

RHT18 makes its limit integrable. Thus the inherited exact identity is
valid with the unregularized entropy and includes its positive heat:

\[
 E\phi_I^0(u^a(\tau-h_0,X_{\tau-h_0},V_{\tau-h_0}))
       -E\phi_I^0(F(X_\tau))
 =E\int_{\tau-h_0}^\tau
       [-(\phi_I^0)'(u^a)(L_k-L_a)u^a-H_{I,0}^k]dt.           \tag{RHT21}
\]

This passage does not claim an unregularized entropy bound on the
earlier buffered interval.

## RHT6. Continuous stopping clocks and the exact required weight

Let A be a continuous adapted increasing clock on the strip, starting
from zero, in a filtration in which the original characteristics remain
valid. Define the weighted clock

\[
 B_t=\int_{\tau-h_0}^t\gamma(s)dA_s,
 \qquad M=E B_\tau,
 \qquad L=|b(X_\tau+\ell Z)-I|.                              \tag{RHT22}
\]

Suppose M<infinity. The terminal observation Z is independent of the
whole original space and is absent from the clock filtration.

Inverse levels of B are original stopping times. For each level s,
use its hitting time capped at tau, with weight indicating that the
level is reached. That weight is measurable at the capped stopping
time. HOC's conditional comparison, or the proof of WPT2, gives the
loss comparison there. Integrate over the levels and use Tonelli and
the continuous time-change formula. The result is

\[
 R_B:=E\int_{\tau-h_0}^\tau w_t\,dB_t
                            \le C E[B_\tau L].               \tag{RHT23}
\]

Flat intervals of B have zero dB mass; the possible last attained
level is a null set in the level integral. This argument introduces
no anticipating physical compensator and no random terminal time.

Write epsilon_B=min(M,C E[B_tau L]). Jensen for the finite measure
dP dB, followed by RHT15, yields

\[
 \boxed{\quad
 E\int_{\tau-h_0}^\tau
  \left[\left|(\phi_I^\delta)'(u^a)(L_k-L_a)u^a\right|
                           +H_{I,\delta}^k\right]dA_t
       \le C M\Psi(\varepsilon_B/M).
 \quad}                                                       \tag{RHT24}
\]

The right side is zero when M=0. For 1<p<=infinity, WPT gives

\[
 E[B_\tau L]\le\|B_\tau\|_p(2r)^{1-1/p},                   \tag{RHT25}
\]

with the usual exponent one for p=infinity. Uniform integrability of
a family of B_tau also suffices for this receiving bound to vanish
when its original risks tend to zero: WPT's bounded-loss truncation
makes E[B_tau L] tend to zero, and M stays bounded. No moment of the
unbounded old log loss is needed for this argument.

The weight gamma is essential. At HOC's minimal observation width,

\[
                      B_\tau\le h_0^{-1}A_\tau.              \tag{RHT26}
\]

An unweighted bound on A_tau therefore does not automatically give
uniform integrability of B_tau as h_0 decreases. For the ordinary
clock dA=dt, B_tau=h_0^(1+sigma)/((1+sigma)ell^sigma) is deterministic
and structural, recovering RHT18. A singular geometric clock still
needs its OWN weighted-clock estimate.

## Provenance and remaining scope

HOC: `root_heavy_tail_conditional_density_comparison.md`, frozen
`f48f8b8558ed459614e476a29af5af268e0f3ce5`. WPT:
`root_stopping_clock_posterior_transfer.md`, frozen
`b6f067e40b3dd2e81150c0072da9d5a4898917eb`. The stopping-time and
immutable-label entropy conventions agree with SCT, frozen
`80c4f946edcb5c09caf5edc2f5f36aec0225bea2`.

RHT adds the delta-uniform receiving estimate and its absolute
terminal-strip consequence. It strengthens the terminal excision used
by CTE/HOC while preserving the fixed terminal time and original
population. It neither gives a receiver bound for the rough sharp U
on a changed population nor bounds the earlier FBC signed excess.
Positive incoming communication, or another estimate for that earlier
excess, remains necessary for the unrestricted target.
