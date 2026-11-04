# A uniform chronological removal of the terminal signed-entropy strip

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary reduction; independent audit requested.
Abbreviation: CTE. The last physical-time strip of the EXACT signed
entropy excess can be made small uniformly over all admissible
deterministic additive references. The earlier buffered signed excess
remains unpaid. No target resolution is claimed.

## CTE1. Original population, buffers, and the order of parameters

Let P_alpha denote either the original MRP law P or the stronger
TSC law Q, with its OWN retained bit I, common ancient field, actual
source and energy bounds, and compact two-anchor initial law. Use the
reflection giving `X'=V`. Write `[k_-,k_+]` for its fixed actual stable
interval. Both initial tag masses are positive; in the canonical
application the mixture is balanced.

Fix once a deterministic terminal selection interval

\[
 J=[T_0,T_1]\subset(0,T_*),\qquad |J|>0.
                                                        \tag{CTE1}
\]

For this OWN actual population, define

\[
 \mathcal R_r(t)=E\operatorname{Var}(I\mid t,X_t+rG).
\]

GRB, respectively UCT, supplies the uniform bound

\[
 \int_0^{T_*}\mathcal R_{e^{-s}}(t)dt\le C_*\omega(s),
 \qquad s\ge s_*,\quad\alpha s\le1+\sigma,              \tag{CTE2}
\]

where one can take

\[
 \omega(s)=\sqrt{L(s)/s}\quad\hbox{on original P},
 \qquad\omega(s)=s^{-1/2}\quad\hbox{on TSC's own Q},
 \quad L(s)=1+\frac{\log(2+s)}{\log(e+\log(2+s))}.
                                                        \tag{CTE3}
\]

Choose a small strip length `0<h_0<T_0/2` and put

\[
 \ell_0=h_0^{(1+\sigma)/\sigma},\qquad
 s_0=\log\frac1{2\ell_0}.
                                                        \tag{CTE4}
\]

Assume `s_0>=s_*` and then take `alpha s_0<=1+sigma`. There is ONE
deterministic `tau=tau_alpha in J` such that

\[
 r_\alpha:=\mathcal R_{2\ell_0}(\tau)
               \le \frac{C_*}{|J|}\omega(s_0).
                                                        \tag{CTE5}
\]

This choice uses only the actual law, before any additive reference is
chosen. In particular the same tau works for the entropy-selected
reference and for two separate label-specific deterministic references.

The limit order is essential. At FIXED h_0 the right side of CTE5 does
not tend to zero merely by sending alpha to zero. Given a desired
error, first choose h_0 sufficiently small, and then choose alpha
sufficiently small to satisfy the displayed range. All later constants
may depend on that fixed h_0. No vanishing claim reverses this order.

## CTE2. One common smooth terminal test, with its actual receiver error

Let

\[
 b(y)=
 \frac{E[1_{I=1}g_{2\ell_0}(y-X_\tau)]}
      {E[g_{2\ell_0}(y-X_\tau)]},
 \qquad
 F(x)=\int b(x+y)g_{\ell_0}(y)dy.
                                                        \tag{CTE6}
\]

The denominator is positive. This is one common deterministic spatial
terminal test, regardless of the reference later used. It satisfies

\[
 0\le F\le1,\qquad
 \|D_x^mF\|_\infty\le C_m\ell_0^{-m}\quad(m\ge1).
                                                        \tag{CTE7}
\]

The receiving Gaussian in F is paid on the ACTUAL terminal law:
`g_(ell_0)<=2^d g_(2ell_0)`, and binary posterior linearity gives

\[
 E|F(X_\tau)-I|
  \le E|b(X_\tau+\ell_0G)-I|
  \le 2^{d+1}r_\alpha.
                                                        \tag{CTE8}
\]

There is no invocation of the unknown posterior after a new evolution.
The exact actual tagged Gaussian posterior in CTE6 is used throughout.

For `a=alpha/(1+sigma)<=1`, boundedness and the first derivative bound
also give

\[
 [F]_{C^a_x}\le C^a\ell_0^{-a}\le C_*,
                                                        \tag{CTE9}
\]

because `alpha log(1/ell_0)<=1+sigma+alpha log 2`. As a phase function
independent of v, F therefore has the uniform global kinetic alpha
modulus required in BOR/ERC/LER. It need not solve the original
equation, and none of those interfaces requires that extra premise.

## CTE3. Uniform additive spatial-tail estimate

Let a_t(w) be ANY deterministic measurable even additive multiplier
in one fixed positive interval `[a_-,a_+]`, and let

\[
 B^a_{t,\tau}=\int_t^\tau(\tau-s)\,dL_s^a,
 \qquad
 u^a(t,x,v)=E_aF(x+(\tau-t)v+B^a_{t,\tau}).
                                                        \tag{CTE10}
\]

The reference is independent of the actual incoming history. It may
be selected from the whole actual law by BOR/EOR; once selected, its
time/mark coefficient is deterministic. The argument is uniform over
all such selections. It also applies separately to a_0 and a_1 if
the two labels use different deterministic references.

For `h=tau-t<=h_0` and `K>=1`, the reference noise obeys

\[
 P_a(|B^a_{t,\tau}|>K\ell_0)
                 \le C_{d,\sigma,a_+}K^{-\sigma}.
                                                        \tag{CTE11}
\]

Indeed the image of the jump compensator under
`w -> (tau-s)w`, integrated in s, is bounded above by

\[
 a_+\int_t^\tau(\tau-s)^\sigma ds\ |b|^{-d-\sigma}db
       =\frac{a_+h^{1+\sigma}}{1+\sigma}|b|^{-d-\sigma}db.
                                                        \tag{CTE12}
\]

The large/small-jump split used in CGT gives a tail at b-radius r
bounded by `C h^(1+sigma) r^(-sigma)`. Evenness removes the annular
drift, so this is valid also when sigma<=1, without a finite first
moment. Substitution of `r=Kell_0` and
`ell_0^sigma=h_0^(1+sigma)` proves CTE11. The reference's full tail has
not been dropped; it will be paid explicitly below.

## CTE4. Actual near-bit purity of EVERY reference continuation on the strip

For a deterministic `t in [tau-h_0,tau]`, let `Y=X_t+(tau-t)V_t`.
CGT's conditional stable maximal argument, applied on the actual
remaining interval of length at most h_0, gives

\[
 E[g_{2\ell_0}(y-X_\tau)\mid\mathcal F_t]
       \ge c_*g_{\sqrt2\ell_0}(y-Y).                    \tag{CTE13}
\]

The constant depends only on the actual upper stable bound and fixed
dimension/order. Its proof uses a good actual displacement event of
conditional probability at least one half with displacement at most
`K_*ell_0`; K_* is fixed structurally. The tag belongs to F_t. The
good event is averaged out and never changes the final population.

On `|B^a|<=Kell_0`, Gaussian translation gives

\[
 g_{\ell_0}(y-Y-B^a)
       \le 2^{d/2}e^{K^2/2}g_{\sqrt2\ell_0}(y-Y).
                                                        \tag{CTE14}
\]

For each tag, the reference observed spatial subdensity restricted to
this event is therefore at most `C e^(K^2/2)` times the ACTUAL future
tagged density in CTE6, by CTE13. The loss `|b(y)-I|` is nonnegative.
Its actual future expectation equals `2r_alpha`. The omitted reference
tail has mass at most `C K^(-sigma)` by CTE11. Binary linearity for the
average defining u, or Jensen, consequently gives

\[
 \boxed{\quad
 \sup_{\tau-h_0\le t\le\tau}
 E|u^a(t,Z_t)-I|
       \le C_0e^{K^2/2}r_\alpha+C_1K^{-\sigma}
                  \qquad(K\ge1).
 \quad}                                                 \tag{CTE15}
\]

The supremum here is over expectations at deterministic times, not
the expectation of a pathwise supremum. That distinction is sufficient
for the deterministic entropy strip. All estimates are uniform in a,
including references chosen AFTER tau and F.

Define

\[
 \eta(r)=\min\left\{1,\inf_{K\ge1}
          [C_0e^{K^2/2}r+C_1K^{-\sigma}]\right\}.
                                                        \tag{CTE16}
\]

This is a deterministic modulus with `eta(r)->0` as `r->0`. For small
r choose `K^2=log(1/r)` to obtain

\[
 \eta(r)\le C[\log(e/r)]^{-\sigma/2}.
                                                        \tag{CTE17}
\]

For r=0 take the limit K to infinity in CTE15. For r on a remaining
compact subinterval of (0,1], enlarge C. Combining CTE5 and CTE17
shows that the right side of CTE15 tends to zero as h_0 tends to zero,
uniformly over all sufficiently small admissible alpha. For either
rate in CTE3 it is at most `C[log s_0]^(-sigma/2)` for large s_0.
This slow rate is stated honestly; no power of alpha is claimed.

## CTE5. The EXACT signed entropy strip, with positive heat retained

Fix `0<delta<=1/2`. For the immutable label i set

\[
 \phi_i^\delta(z)
  =-\log\frac{\delta+(1-i)(1-z)+iz}{1+2\delta},
                     \qquad0\le z\le1.
                                                        \tag{CTE18}
\]

Let the actual predictable generator at the actual history be L_k.
For the reference continuation in CTE10 write

\[
 G^a=(L_k-L_a)u^a,
\]

\[
 H^a_\delta(t)=E\int
 \{\phi_I^\delta(u^a(t,Z_t+(0,w)))
      -\phi_I^\delta(u^a(t,Z_t))
      -(\phi_I^\delta)'(u^a(t,Z_t))\Delta_wu^a(t,Z_t)\}
                        k_t(w)\nu(dw)\ge0.
                                                        \tag{CTE19}
\]

Define the actual signed excess density

\[
 \mathfrak e^a_\delta(t)
     =-E[(\phi_I^\delta)'(u^a)G^a]-H^a_\delta(t).
                                                        \tag{CTE20}
\]

This is the full actual quantity in LER/HSE: its markwise expression
is the additive paired response minus the actual paired convex-entropy
response. No positive part, Jordan upper bound, or row-alignment loss
has been substituted for it.

For fixed h_0,delta the terminal Gaussian smoothing makes all these
integrals finite. For example

\[
 |\delta_w^2u^a(t,z)|
       \le C\min\{(\tau-t)^2|w|^2/\ell_0^2,1\},
 \quad
 |\Delta_wu^a(t,z)|^2
       \le C\min\{(\tau-t)^2|w|^2/\ell_0^2,1\}.
                                                        \tag{CTE21}
\]

Their stable integrals are bounded by
`C (tau-t)^sigma ell_0^(-sigma)`, uniformly in the actual source and
reference. On the final strip this is at most C/h_0. The bounded
derivatives of phi on [0,1] add only fixed powers of delta inverse.
Thus the usual localized kinetic Dynkin formula passes without an
unpaid terminal layer. The material identity
`(partial_t+v.grad_x)u^a=-L_a u^a` is used together; no separate first
moment of `v.grad_x u^a` is required when sigma<=1.

The exact immutable-label Itô identity is

\[
 \int_{t_0}^{t_1}\mathfrak e^a_\delta(t)dt
   =E\phi_I^\delta(u^a(t_0,Z_{t_0}))
       -E\phi_I^\delta(u^a(t_1,Z_{t_1})).               \tag{CTE22}
\]

There is no original c source term because the label itself is fixed
in the initial filtration. The actual profile's source is retained in
the trace premises CTE2; it has not been silently set to zero.

For `e=|z-i|`, the endpoint chord of this convex logarithm gives

\[
 0\le\phi_i^\delta(z)
   \le\log\frac{1+2\delta}{1+\delta}
           +e\log\frac{1+\delta}{\delta}
   \le\delta+eL_\delta,
 \qquad L_\delta=\log\frac{1+\delta}{\delta}.
                                                        \tag{CTE23}
\]

CTE15--16 therefore bound EVERY deterministic endpoint in the last
strip by `delta+eta(r_alpha)L_delta`. Both terms in the right side of
CTE22 lie in this same nonnegative interval. In particular,

\[
 \boxed{\quad
 \left|\int_{\tau-h_0}^{\tau}\mathfrak e^a_\delta(t)dt\right|
              \le\delta+\eta(r_\alpha)L_\delta.
 \quad}                                                 \tag{CTE24}
\]

The same estimate holds on every deterministic subinterval of that
strip. The positive heat in CTE19 is ESSENTIAL to the left side.
CTE24 is not an absolute generator-work bound and does not imply that
either entropy drift or heat is individually small.

## CTE6. A genuine fixed-buffer residual consequence

Suppose the two additive endpoint laws from the original two initial
branches have their established uniform common spatial mass `m_*>0`
for `tau in J` and all reference rows in `[a_-,a_+]`. BOR supplies this
also for two different label-specific deterministic references. For
the balanced mixture and any common `0<=F<=1`,

\[
 E|u_I^a(0,Z_0)-I|\ge m_*/2,
 \qquad
 E\phi_I^\delta(u_I^a(0,Z_0))
                 \ge\frac{m_*}{2(1+2\delta)}.
                                                        \tag{CTE25}
\]

The first inequality integrates F against the lower branch's endpoint
law and 1-F against the upper branch's endpoint law, then uses their
common mass. The second uses `-log x>=1-x`. With unequal tag masses,
replace m_*/2 by `min_i P(I=i) m_*`.

Apply the exact identity only up to `tau-h_0`, and use CTE23 there:

\[
 \boxed{\quad
 \int_0^{\tau-h_0}\mathfrak e^a_\delta(t)dt
    \ge\frac{m_*}{2(1+2\delta)}
                       -\delta-\eta(r_\alpha)L_\delta.
 \quad}                                                 \tag{CTE26}
\]

This inequality is uniform over all references, including the one
selected by EOR after F is fixed. Given a desired small error, choose
delta first, then h_0 so CTE5 makes eta times L_delta small, and finally
alpha in CTE2's allowed range. Thus a full sharp-failure family must
retain a structural positive signed excess on an interval whose
remaining additive age is at least the FIXED h_0. Its required excess
cannot escape entirely into the terminal age singularity.

For these fixed parameters the common test F and all of its spatial
derivatives have alpha-independent bounds CTE7; the backward reference
has the corresponding uniform phase bounds. The excess in CTE26 is a
bounded smooth-test, actual-occupation quantity. Its numerical bound
may be very large as h_0 decreases; no uniform estimate in h_0 is
asserted. The task still requires showing that some admissible
reference has insufficient earlier buffered signed excess, or another
contradiction using the full common-profile geometry. TSC's small
absolute curvature of U by itself does not give that statement for
the different additive test u.

## Exact inputs and novelty boundary

- CGT, `defect_chronological_gaussian_outgoing_trace.md`, frozen
  `0e11029ab85935b3b8cc5f8e5ab319a01b6ae4ba`: conditional future density
  domination, actual tag filtration, and absolute-loss transfer.
- GRB, `defect_growing_receiver_ball_spatial_trace.md`, frozen
  `5c21d342bd6ff47b3630299a2bcce739583eb961`, or UCT,
  `defect_controlled_curvature_uncapped_spatial_trace.md`, frozen
  `1efa64a567829cba3b575c59c958dcdd58a5fbd6`: the appropriate OWN-law
  spatial trace and its exact original assumptions.
- CPT, `defect_copy_posterior_terminal_test_bridge.md`, frozen
  `88679e363b14bef4727aff52625aac92f1186ae0`: posterior terminal smoothing
  and binary absolute-error linearity were already available.
- BOR, `root_backward_original_law_reference.md`, frozen
  `cd1e99a4e8b648b3cf5dd735635c72c5d169aec9`, especially BOR6: the
  additive reference construction and common spatial endpoint mass,
  including two different label-specific references.
- LER/HSE: their immutable-label logarithm and EXACT signed excess
  are retained, rather than replaced by an absolute or Jordan budget.

The new step is the uniform-over-reference chronological purity
CTE15, including the entire stable reference tail, and its use to
remove the terminal signed-entropy strip with the stated order of
limits. The buffered residual CTE26 remains the mathematical obstacle.
