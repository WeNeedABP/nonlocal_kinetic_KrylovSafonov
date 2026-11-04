# Actual two-color calibration of the common-feedback action

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary calibration; independent audit requested.
Abbreviation: AFC.

The CFB common-feedback action cannot in general be bounded by the
original common profile's source, jump-energy, and absolute-curvature
budgets alone. This note proves that assertion on actual kinetic laws
with one fixed smooth original scalar feedback and one common bounded
classical profile. The completed laws converge back to the original
law in smooth tests and have uniformly bounded rank-two factors, but
their CFB action tends to infinity.

This is NOT a normalized sharp-family counterexample. Its horizon is
fixed and short, and its profile does not give the full alpha-to-zero
failure package on a fixed normalized horizon. The original scalar
coefficient class is already known to satisfy the target's Holder
estimate. The calibration diagnoses the strength of the proposed
action payment, not the truth of that estimate.

## AFC1. One common original classical profile and feedback

Fix d=1 and one order `0<sigma<2`. Choose a smooth monotone function
`c:R->[0,1]`, with all derivatives bounded, such that

\[
 c(v)=0\quad\text{for }v\le-\tfrac12,\qquad
 c(v)=1\quad\text{for }v\ge\tfrac12.
\]

Let

\[
 \kappa(v)=1+c(v)\in[1,2],\qquad
 \nu(dw)=|w|^{-1-\sigma}dw.                         \tag{AFC1}
\]

The ORIGINAL common row is `k^o(t,x,v,w)=kappa(v)`, independent of
the tag. The bounded smooth function

\[
 f(t,x,v)=c(v),\qquad h(v)=-\kappa(v)L_\nu c(v)       \tag{AFC2}
\]

is a global classical solution of `Tf=L_k f+h`. Its complete exterior
profile is the same c. Its source is bounded, since

\[
 \int|\delta_w^2c(v)|\nu(dw)\le C_c,
 \qquad
 \int|c(v+w)-c(v)|^2\nu(dw)\le C_c                 \tag{AFC3}
\]

uniformly in v, by bounded first/second derivatives and the bounded
range. No receiving velocity is excluded.

Construct the actual original law by the globally Lipschitz bounded
scalar Lévy SDE `dV=kappa(V_-)^(1/sigma)dL^sigma`, with its symmetric
truncation convention, and set `X_t=integral_0^t V_s ds`. This SDE
can be constructed by the usual small-jump L2 Picard argument and
finite interlacing of the large jumps; boundedness prevents explosion.
The scaled Lévy measure is exactly `kappa(V_-)nu(dw)dt`. Equivalently
one may use the existing scalar-row actual construction. Only this
smooth globally Lipschitz coefficient is used; no arbitrary-Borel
existence assertion is needed.

Take the balanced initial tag and phases

\[
 P(I=0)=P(I=1)=\tfrac12,
 \qquad X_0=0,\quad V_0=2I-1.                       \tag{AFC4}
\]

Thus the SAME original profile has exactly the two initial values
0 and 1. Fix a sufficiently small positive horizon T below. All
parameters, the original feedback, the profile, and the original
initial law are independent of the later approximation radii r,R.

The original row is bounded by 2, so conditional stable maximal
estimates give, for each tag and `0<t<=T`,

\[
 P\left(\sup_{s\le t}|V_s-(2I-1)|>\tfrac14\mid I\right)
                       \le C t,\qquad
 P(|V_t|>R\mid I)\le C t R^{-\sigma}\quad(R\ge4).
                                                        \tag{AFC5}
\]

On the first good event, `kappa(V_s)=1+I` for every s<=t and
`|V_s|<=2`, `|X_s|<=2t`.

## AFC2. The actual common-profile budgets

The actual jump formula for c(V_t) has drift `kappa(V_t)L_nu c(V_t)`
and quadratic variation paid by AFC3. Consequently, on the original
law,

\[
 E\operatorname{Var}_{[0,T]}(\text{finite-variation part of }c(V))
       +E\langle M^c\rangle_T
       +E\int_0^T\int|\delta_w^2c(V_t)|\nu(dw)dt
                            \le C_c T.                 \tag{AFC6}
\]

The bracket is the predictable bracket of the bounded-profile jump
martingale. For the immutable initial bit, binary linearity and the
zero initial wrong value also give

\[
                         E|c(V_t)-I|\le C_c t.          \tag{AFC7}
\]

In particular the source variation, original jump energy, raw absolute
curvature, and wrong-color expectation can all be made as small as
desired by choosing one fixed T sufficiently small. They are finite
and unchanged as r,R vary. This does not claim they tend to zero
along a sharp family on a fixed unit horizon.

## AFC3. Complete the small and far marks, keeping the old path

Choose one fixed large K>2, to be fixed quantitatively after the
constants below. The declared stable interval is `[1,K]`; both the
old and the new actual rows lie in this one fixed interval.

For `0<r<1<R`, retain EVERY original velocity jump. Add independent
Poisson noise, on a causal enlargement, with predictable intensity

\[
 (K-\kappa(V_t^o))\nu(dw)dt
                  \quad\text{on }|w|\le r\text{ and }|w|>R.
                                                        \tag{AFC8}
\]

The added marks use independent randomness not read by the original
law. Its small component is the centered L2 Poisson integral; its
large component has finite activity. Denote the old path by Z^o,
the completed path by `Z^{r,R}=(X^{r,R},V^{r,R})`, and set
`X^{r,R}=integral V^{r,R}`. Retain the SAME initial tag. Coefficients
in AFC8 read the actual old predictable history, not a fictitious
new state. The actual new row is exactly

\[
 k^{r,R}_t(\omega,w)=
 \begin{cases}
 \kappa(V_t^o),&r<|w|\le R,\\
 K,&|w|\le r\text{ or }|w|>R.
 \end{cases}                                           \tag{AFC9}
\]

The row is even and has zero symmetric-truncation drift. It is a
genuine rank-two factorization with a bound independent of r,R:

\[
 a_{\rm out}(w)=1_{\{r<|w|\le R\}}+
                         K1_{\{|w|\le r\}\cup\{|w|>R\}},
\]

\[
 k^{r,R}=a_{\rm out}+(\kappa(V_t^o)-1)1_{\{r<|w|\le R\}}.
                                                        \tag{AFC10}
\]

For example source factor `(1,kappa(V^o)-1)` has norm at most sqrt2
and the increment factor `(a_out,1_annulus)` has norm at most
`sqrt(K^2+1)`. The source factor is adapted hidden history. It is not
asserted common state feedback for the completed phase.

This is the completion part of BMA, with identity annular marks; the
identity needs no finite grid here because the original scalar row
already gives the displayed finite factorization. Both clocks outside
the annulus are honestly added rather than replacing the old path.

## AFC4. The completed laws approximate the old one

Let M^r be the added small martingale and N^R the added far-jump count.
Conditionally on the entire old history, M^r is centered, the far
noise is independent of it, and their intensities are bounded by K.
Hence

\[
 E\sup_{t\le T}|M_t^r|^2\le CKT r^{2-\sigma},\qquad
                    P(N_T^R>0)\le CKT R^{-\sigma}.      \tag{AFC11}
\]

On `N_T^R=0`, the phase difference is exactly
`(integral_0^t M_s^r ds,M_t^r)`. Thus the completed paths converge in
probability to the old paths as r tends to zero and R to infinity.
Conditional centering pays the first Taylor term of a bounded C2
terminal phase test. The same argument as BMA gives, for fixed T,

\[
 |E G(I,Z_T^{r,R})-E G(I,Z_T^o)|
       \le C_{T,K}\left[R^{-\sigma}\|G\|_\infty
                          +r^{2-\sigma}\|D_z^2G\|_\infty\right]
                                                        \tag{AFC12}
\]

for functions with the displayed uniform bounds for each tag. The
no-added-tail event is conditionally independent of the small added
noise given the old history, so its inclusion does not destroy the
linear cancellation. In particular the same common profile c has
the old wrong-color fidelity up to this vanishing smooth-test error.

Independently, the new row's fixed upper bound K and AFC3 give its
OWN source-variation/bracket/raw-curvature bounds `C_(c,K)T` and
its OWN wrong-color mean `C_(c,K)t`, by the actual jump formula.
These are recomputed on the new law. The original equation AFC2 is
not claimed to have the same source under AFC9.

## AFC5. A common observed phase rectangle supplied by one added far jump

Work at `t in [T/2,T]`, and take R sufficiently large. Consider the
phase rectangle with slanted sides

\[
 D_t=\{(x,v):3R\le v\le4R,\quad tv/3\le x\le2tv/3\}.
                                                        \tag{AFC13}
\]

Its Lebesgue measure is `7tR^2/6`. A SINGLE independent added positive
far jump, with its random time retained, already has two-dimensional
phase density in d=1. This is why both x and v are included below.

Peel the added far intensity in AFC8 into a deterministic common part
`(K-2)nu(dw)dt` and a nonnegative residual
`(2-kappa(V_t^o))nu(dw)dt`, both on `|w|>R`. These can be constructed
with independent Poisson measures, independent of the added small
noise conditional on the old history. Require exactly one common
far jump and no residual far jump before t.

On the old good event from AFC5 and the added-small event
`sup_(s<=t)|M_s^r|<=1`, the phase before adding that one far jump has
some random terminal value `(x_0,v_0)` with
`|x_0|<=3t` and `|v_0|<=3`. The one jump at time s, mark w, gives

\[
             (x,v)=(x_0+(t-s)w,\ v_0+w).             \tag{AFC14}
\]

For every `(x,v) in D_t`, and every such `(x_0,v_0)`, the inverse
has `w=v-v_0` between fixed multiples of R and
`s=t-(x-x_0)/(v-v_0)` in `[t/4,3t/4]`, once R is large. The
Jacobian magnitude of `(s,w)->(x,v)` is |w|. Its unconditional
one-jump density is consequently bounded below by

\[
 c(K-2)e^{-C KtR^{-\sigma}}R^{-2-\sigma}
                             \ge c K R^{-2-\sigma}.     \tag{AFC15}
\]

The residual-no-jump probability is at least
`exp(-C tR^(-sigma))`, conditionally on the old history. AFC11 makes
the added-small event have conditional probability at least
`1-CKt r^(2-sigma)`. Choose T small and then r small, so the old-good
and small-added events together have probability at least a fixed
positive constant for each tag. No conditioning here changes a
physical compensator; these are submeasure estimates in the explicit
independent-noise construction.

Let `mu_i(t,dz)=P(I=i,Z_t^{r,R} in dz)`. Each mu_i therefore has a
submeasure on D_t with density at least

\[
                   g_t=c_0 K R^{-2-\sigma},             \tag{AFC16}
\]

where c_0 is structural and includes the tag mass one half. This
submeasure consists only of histories with
`kappa(V_t^o)=1+i`. The same D_t and the same g_t work for both tags.
Its mass is at least `c KtR^(-sigma)`.

## AFC6. Old wrong-core contamination does not erase the row difference

Define the old wrong-core event at time t by

\[
                    A_i(t)=\{\kappa(V_t^o)\ne1+i\}.
\]

Its original conditional probability is at most Ct by AFC5. Let
`beta_i(t,dz)=P(I=i,A_i(t),Z_t^{r,R} in dz)` be its completed-phase
submeasure. We claim

\[
 \beta_i(t,D_t)\le
 C tR^{-\sigma}+CKt^2R^{-\sigma}
                            +CKt r^{2-\sigma}R^{-2}.   \tag{AFC17}
\]

Indeed, on D_t the completed velocity is at least 3R. Unless the old
velocity has magnitude greater than R or the added small component
has magnitude greater than R, at least one ADDED far jump occurred.
The old velocity event costs `CtR^(-sigma)` by AFC5. Conditionally
on the old history, the probability of any added far jump is at most
`CKtR^(-sigma)`. Multiplying this bound by the OLD event A_i and
averaging gives `CKtR^(-sigma)P(A_i|I=i)<=CKt^2R^(-sigma)`.
The added-small exception costs `CKt r^(2-sigma)R^(-2)` by its actual
second moment. This proves AFC17 without an old transition-density
upper bound or an independence assertion about its own coefficient.

Divide AFC17, summed over tags, by the common lower mass
`g_t|D_t|>=cKtR^(-sigma)`. The ratio is bounded by

\[
                    C/K+C t+C(r/R)^{2-\sigma}.          \tag{AFC18}
\]

First choose one fixed K large enough, then one fixed positive T
small enough, and finally R large and r small. This makes that ratio
as small as needed, uniformly for `T/2<=t<=T`. These choices are
made once, and K,T do not vary in the final r,R sequence.

For completeness, this integrated contamination estimate gives the
needed conditional row difference, not just overlapping submeasures.
On the absolutely continuous part of D_t write mu_i density rho_i
and beta_i density b_i. Then rho_i>=g_t. Remove the set where
`b_0+b_1>eta g_t`, for a fixed sufficiently small eta, say eta=1/8.
Its removed g_t mass is at most
`(beta_0(D_t)+beta_1(D_t))/eta`; by AFC18 the retained set has at
least half the original lower mass. On it,

\[
 \left|E[\kappa(V_t^o)\mid I=i,Z_t^{r,R}=z]-(1+i)\right|
                   \le b_i(z)/\rho_i(z)\le\eta.         \tag{AFC19}
\]

The bound uses `1<=kappa<=2`. The conditional rows of the two tags
are therefore separated by at least `1-2eta` there. Singular parts
of mu_i are harmless: this lower bound uses only the shared Lebesgue
submeasure, and the action is nonnegative on all other parts.

## AFC7. The exact CFB action diverges

CFB's OLD population in this application is the completed law
`P^{r,R}` of AFC9, not the law P^o of the original path. Its tagwise
Markov mimics retain precisely its one-time tagged marginals. For
`r<|w|<=R`, their conditional rows are

\[
 k_i^{r,R}(t,z,w)=E[\kappa(V_t^o)\mid I=i,Z_t^{r,R}=z],
                                                        \tag{AFC20}
\]

independent of w inside this annulus. Off it both rows are K.
Let pi_i be the posterior tags of mu_0+mu_1 at the completed phase.
The exact ambiguity-weighted CFB action is

\[
 \mathcal A_{r,R}=\int_0^T\int\pi_0\pi_1
      \int_{r<|w|\le R}|k_1^{r,R}-k_0^{r,R}|^2\nu(dw)
                                   (\mu_0+\mu_1)(t,dz)dt.
                                                        \tag{AFC21}
\]

On the retained set from AFC19, the between-tag row difference is
at least a fixed positive number. Also

\[
 \frac{\rho_0\rho_1}{\rho_0+\rho_1}\ge g_t/2
                    \quad\text{since }\rho_0,\rho_1\ge g_t.
\]

Integrating first on that set, then in time from T/2 to T, and using
`nu{r<|w|<=R}>=c r^(-sigma)` gives the explicit lower bound

\[
 \boxed{\qquad
                 \mathcal A_{r,R}\ge c K T^2
                                      r^{-\sigma}R^{-\sigma}.
 \qquad}                                                 \tag{AFC22}
\]

All the row conditioning and action occupation in this expression are
on the SAME completed population required by CFB. The original law
entered only the explicit coupling and the independently proved
old-core/tail estimates.

Choose `R_n->infinity` and `r_n=R_n^(-m)` with any fixed m>1. Then

\[
 \mathcal A_{r_n,R_n}\ge cKT^2 R_n^{(m-1)\sigma}\longrightarrow\infty,
 \qquad r_n^{2-\sigma}+R_n^{-\sigma}\longrightarrow0.     \tag{AFC23}
\]

Thus smooth weak fidelity converges and the original common-profile
budgets remain the fixed `C T` values, while the exact common-feedback
action, and hence its minimal common-feedback path KL in CFB8--9,
diverge. Even the factor bound stays uniform in n. The divergence
comes from a vanishing far-jump ambiguity mass multiplied by fine
marks whose conditional row difference is order one; it is not
manufactured by a bad upper estimate for A.

## AFC8. Precise implications and limitations

This rules out a universal estimate of the form

`CFB action <= finite structural function of the original source,
jump-energy, raw-curvature and wrong-label budgets`

for all actual completion approximants, even with a common smooth
original profile, one common original feedback, arbitrarily small
fixed short-horizon budgets, vanishing smooth approximation error,
and uniformly bounded finite factors. The completed laws' OWN
corresponding profile budgets are also bounded uniformly.

It does not rule out a specially chosen better approximation or a
reference-dependent cancellation in the earlier FBC signed residual.
In particular, this original row is already scalar: using it directly
as the common feedback would incur no such replacement cost. CFB's
action is the price of a PARTICULAR hidden-history completion followed
by its prescribed conditional averaging. It is not an intrinsic
measure of difficulty of the original equation.

The calibration also does not satisfy all normalized failure premises.
The profile and horizon are fixed while r,R vary. Sending T to zero
to make its budgets tend to zero changes the physical horizon; scaling
that horizon back to one sends the two initial velocity anchors apart.
No family with all sharp alpha-to-zero budgets, a fixed normalized
horizon and compact normalized opposite anchors is claimed. The scalar
class's established Holder theorem is fully consistent with this result.

The useful remaining question is whether a profile-aware approximation
or a direct signed argument controls the normalized failure package
without paying this full ambiguity-weighted likelihood action. The
present countercalibration shows why the original scalar/energy budgets
alone do not automatically pay the proposed action for arbitrary
actual approximants.
