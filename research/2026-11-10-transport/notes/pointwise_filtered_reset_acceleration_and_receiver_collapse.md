# Pointwise filtered reset acceleration pays its literal field jumps

Date: 2026-11-10 UTC. Authors: /root and /root/repository_recovery.
Abbreviation: **PFA**.
Status: auxiliary actual-law construction and calibrated limitation;
independent audit requested. Version 2 adds the explicit nonexplosion
hypothesis for the optional time-dependent rate extension in Section 6.
Version 1 `e6d2ed1a8291a0a5a17bfdfb7e84ebc80396e726` is preserved at
`../versions/pointwise_filtered_reset_acceleration_and_receiver_collapse_v1.md`.

The original pointwise CPB equation permits certain arbitrarily fast
FINITE reset perturbations without a path likelihood. The receiver
must be filtered using the SAME raw field. Its literal field-jump
clock is paid by the fold. The resulting receiver need not retain
any fixed product mass or velocity variance, even for an exact
original PDE solution on a fixed interval.

This note also records the legitimate finite concatenation of RRP
controls. Concatenation does not enlarge the instantaneous coercivity
radius.

## 1. Fix the pointwise field and a controlled even base

Use CPB source
`../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
Use RRP v2,
`pointwise_folded_comparison_uniform_row_perturbations.md`,
blob `af4902ae2fb3a7182a5275638cf8fa503bb8298c`, audit
`2bc2ff726f8528f99720c5a74737627548100c76`.

At fixed classical j and alpha, write W=W_j and
\[
 H=\min(W,1-W),\qquad f=\operatorname{clip}_{[0,1]}W.
\]
The original pointwise comparison is
\[
 TW+L_{k^*}W=g_j,\qquad |g_j|\le h_j,\quad
 \lambda\le k^*\le\Lambda .
\]
Let the EVEN base row be
\[
 q^b=q^{fold}+b,\qquad |b|\le\lambda/4 .
\]
RRP supplies, on any actual realization in its scope, a folded
loss with pointwise coercivity
\[
 (T+L_{q^b})H\le h_j+\eta(t)-c_\lambda{\cal A}_W ,
 \qquad c_\lambda=\lambda/8,\quad \eta(t)=O(\alpha^2).
 \tag{PFA1}
\]
The stronger separated fold/cusp losses in RRP remain available.
At the cusp, this means the same finite-annulus Tanaka inequality.

Fix a probability receiver density \(\rho_R\), supported in a
fixed ball B_R and strictly positive in its interior. R is fixed
before the native limits. Choose finite \(M>0\) and \(\delta>0\).
They may depend on alpha, but are fixed while j tends to infinity.

## 2. The relative raw-fold filter and its exact inequality

For a live incoming phase (t,x,v), write W_v=W(t,x,v), H_v=H(t,x,v).
Admit a receiver y precisely when
\[
 (W_v-\tfrac12)(W_y-\tfrac12)\ge0,\qquad
 H_y\le H_v+\delta .
 \tag{PFA2}
\]
The first condition means the same CLOSED fold branch. At W_v=1/2
it permits both branches, as it should.

For all admitted receivers, including raw values outside [0,1],
\[
 (H_y-H_v)+|W_y-W_v|
        =2(H_y-H_v)_+\le2\delta .                    \tag{PFA3}
\]
On either one branch the raw difference is plus or minus the
folded difference. At W_v=1/2, H_y-H_v is nonpositive and
\(|W_y-W_v|=H_v-H_y\), so the equality still holds. The same
calculation covers a receiver exactly at the fold cusp.

Let \(p_\delta(t,x,v)\) be the \(\rho_R\)-mass of PFA2. Either of
the following finite kernels is allowed:
\[
 J^{un}_{M,\delta}(t,x,v,dy)
        =M\,1_{\{PFA2\}}\rho_R(y)\,dy,
 \tag{PFA4}
\]
or the normalized version
\[
 J^{norm}_{M,\delta}(t,x,v,dy)
 =M\,1_{\{p_\delta>0\}}
       {1_{\{PFA2\}}\rho_R(y)\over p_\delta(t,x,v)}\,dy .
 \tag{PFA5}
\]
At p_delta=0 the normalized kernel is zero.
Both have rate at most M. In either case,
\[
 JH+\int J(dy)|W_y-W_v|\le2\delta\,{\rm rate}(J)
                                                     \le2\delta M .
 \tag{PFA6}
\]
Unlike filtering only by a decrease of H, PFA6 pays the absolute
raw field jump as well as the fold drift.

At fixed j, p_delta is Borel. If v lies in the interior of the
receiver ball, continuity of W gives p_delta>0 for every delta>0:
away from the fold cusp a small neighborhood of v stays in the
same branch and changes H by less than delta; at the cusp every
receiver satisfies the height bound. Thus the normalized kernel
has rate exactly M there. This is positivity at each fixed state,
not a uniform lower bound for p_delta or a uniform product component.

## 3. Actual construction and moments uniform in the proposal rate

Start from the common even base Hunt family in RRP's realization
scope. Interlace a Poisson clock of rate M. At a proposal use the
Borel reset kernel PFA4 or PFA5, and otherwise leave the state
unchanged. Every receiving velocity is in B_R. All later base
jumps are retained. The resulting common continuation uses the
field and the state, not the immutable initial tag.

For PFA5 one samples its Borel probability kernel at a clock
ring; a density bound by M rho_R is neither asserted nor needed
for finite-rate interlacing. There are finitely many proposals
on each finite horizon for each fixed finite M.

Let B_t denote the COMPLETE zero-symmetric-truncation base-jump
driver accumulated along this new law. Its predictable even
compensator is still bounded above by the structural stable row.
It has the usual uniform maximal beta-moment for
\(0<\beta<\min(1,\sigma)\). We do not call it an integrable
martingale when the full stable large-jump first moment is infinite.

If S is the last accepted reset before t, then exactly
\[
 V_t=Y_S+B_t-B_S,\qquad |Y_S|\le R ;
\]
if no reset occurred, use \(V_t=V_0+B_t\). Therefore
\[
 \sup_{t\le T}|V_t|
       \le \max(|V_0|,R)+2\sup_{t\le T}|B_t| .        \tag{PFA7}
\]
The stable maximal estimate for B uses only its predictable
base compensator and zero symmetric-truncation drift. It is
uniform over M, the acceptance filter, and the admissible base
control. The same is true of the position maximal beta-moment
because \(X_t=X_0+\int_0^tV_s\,ds\).

This is the reason bounded RECEIVING velocities matter. A sum
of M possible bounded increments would not give PFA7; these
events reset the actual velocity into a bounded set.

Consequently CPB's pointwise range-envelope argument gives,
on this new law and uniformly in M,
\[
 E O_j\le C_{T,R}\alpha+o_j(1),\quad
 E O_j^2\le C_{T,R}\alpha^2+o_j(1),\quad
 P(\tau_j\le T)=o_j(1).                              \tag{PFA8}
\]
Here tau_j is the ACTUAL first exit from the original growing
box and O_j includes its true raw overshoot. A filtered source
may cause a physical exit; its actual receiving value is kept.
The uniform maximal moments also keep the cutoff-error powers
from CPB7 vanishing at fixed alpha.

## 4. One folded clock pays curvature and all accepted field jumps

On the actual law with generator \(T+L_{q^b}+J\), use PFA1,6
in the localized folded formula. Its deterministic upper
forcing can be taken to be
\[
 h_j+\eta(t)+2\delta M .
\]
The resulting increasing predictable clock K satisfies
\[
 dK_t\ge
 c_\lambda1_{\{t<\tau_j\}}{\cal A}_W(t,Z_t)\,dt
 +1_{\{t<\tau_j\}}\int J_t(dy)|W_y-W_{V_t}|\,dt .
 \tag{PFA9}
\]
Indeed the new fold term is JH, so replacing it by 2 delta M
adds the nonnegative loss \(2\delta M-JH\), which dominates
the literal absolute-jump intensity by PFA6.

Taking expectations and using the initial near-bit input and
PFA8 gives
\[
 E K_T\le C_{T,R}\,[\alpha+\delta MT]+o_j(1).
 \tag{PFA10}
\]
There is no likelihood factor and no M-dependent maximal-moment
constant in this estimate. Constants may depend on the fixed R.
The two contributions in PFA9 are separately paid.

The original equation also gives the pointwise base bounds
\[
 |TW|\le h_j+C{\cal A}_W,\qquad
 |L_{q^b}W|\le C{\cal A}_W .
\]
The complete raw drift includes JW, with
\(|JW|\le\int J|\Delta W|\). Hence its total variation is paid
by PFA9--10. In particular this construction does not rely
only on a small fold value while ignoring large raw bit jumps.

## 5. Clipping, actual bracket, and receiving fidelity

Set \(D_{\alpha,M,\delta}=\alpha+\delta MT\), and suppose D<=1.
The two convex clipping compensators have expected total at
most the raw overshoot plus the raw drift variation, hence
\(C_{T,R}D+o_j(1)\). This includes their genuine J remainders;
receiving raw overshoots have not been truncated away.

The even base lower bound still dominates the paired clipping
remainders needed for the centered clipped curvature. The
additional J compensator is nonnegative and does not remove
that domination. The actual stopped clipped field F consequently
satisfies
\[
 \begin{split}
 &\sup_{t\le T}E|F_t-I|
   +E\,{\rm TV}(B^F;[0,T])
   +E[M^F]_T\\
 &\quad+
 E\int_0^{T\wedge\tau_j}
     ({\cal A}_W+{\cal A}_f+|TW|+|L_{q^b}W|)\,dt
   +E\int_0^{T\wedge\tau_j}\int J_t(dy)|\Delta W|\,dt\\
 &\hspace{40mm}\le C_{T,R}D+o_j(1).
 \end{split}                                             \tag{PFA11}
\]
One direct way to check the bracket term is to first obtain
the clipped drift variation and near-bit error. The bounded
square identity for F then pays its entire martingale bracket.
For the filtered channel,
\((\Delta f)^2\le|\Delta f|\le|\Delta W|\), independently of
any raw overshoot. Every base and filtered jump, including
the one causing the true exit, is retained.

All identities may be localized at fixed j,M, where the original
smooth field and finite proposal clock justify their formulas.
The uniform bounds then remove the localization. No classical
derivative norm multiplies D. The inner stable cutoff and j,
alpha ordering remain CPB's ordering.

There is also an original genuine product receiver still
reserved inside the EVEN base. Choose
\[
 K_{even}(v,dy)=g_0(v)[r(y)+r(2v-y)]\,dy\le q^b(v,d(y-v))
\]
uniformly beneath all base rows, and let \(J_0=g_0(v)r(y)dy\)
be its product part. Binary affinity and even pairing give
\[
 E\int_0^{T\wedge\tau_j}\int J_0(V_t,dy)|f(t,X_t,y)-I|\,dt
                                      \le C_{T,R}D+o_j(1).
 \tag{PFA12}
\]
This receiving estimate is on the NEW actual law; it follows
from PFA11 and the pointwise even-pairing identity. It is not
a claim that the fast FILTERED channel J is a product source.

For example, if \(g_0(v)\asymp\langle v\rangle^{-m}\), the
uniform maximal beta-moment and truncation at |v|<=L imply,
for \(\theta_r(t,x)=\int r(y)f(t,x,y)dy\),
\[
 E\int_0^T|\theta_r(t,X_t)-I|\,dt
 \le C_{T,R}\{L^mD+L^{-\beta}\}+o_j(1).
\]
Choosing \(L=D^{-1/(m+\beta)}\) gives
\[
 E\int_0^T|\theta_r(t,X_t)-I|\,dt
 \le C_{T,R}D^{\beta/(m+\beta)}+o_j(1).              \tag{PFA13}
\]
The postexit extension is paid by its bounded field and PFA8.
No natural ground-state change of this enlarged generator,
or linear unweighted spatial fidelity, is asserted.

## 6. Finite controlled concatenation has one global budget

A finite collection of RRP base controls can be pasted at
stopping times, provided every instantaneous row remains
within the SAME perturbation ball
\(|q^b-q^{fold}|\le\lambda/4\), and an actual common controlled
realization is retained. Finite pasting of the corresponding
common families supplies such a realization; a history-dependent
policy may be recorded in an enlarged state. The policy must
not use an unobserved initial tag.

Apply the pointwise inequality along the SINGLE pasted path.
There is one folded clock and one initial height. Neither
PFA10 nor the unfiltered RRP bound acquires a factor equal to
the number of switches. The same statement holds with a
predictable rate cap M(t) and filter tolerance delta(t), PROVIDED a
nonexplosive finite-rate interlacing is actually constructed; for example,
one may assume \(\int_0^T M(t)\,dt<\infty\) almost surely and carry out
that construction. Replace delta MT by a deterministic upper bound for
\(\int_0^T\delta(t)M(t)\,dt\). Finite weighted forcing alone is not a
nonexplosion condition: infinitely many resets must not be inferred to
exist from that bound.

This is a genuine controlled-family consequence of the
pointwise equation. It does not permit adding the perturbation
radius afresh after each switch. No infinite switching limit,
successful coupling of two descendants, or enlargement to an
arbitrary homogeneous row is inferred.

## 7. A full original PDE calibration: the normalized receiver can collapse

The following example tests a proposed product/variance
conclusion under the pointwise original equation itself.

In dimension d=sigma=1 normalize
\(L_1\cos v=-\kappa\cos v\), with fixed \(\kappa>0\).
On a FIXED interval \(0\le t\le T\), put
\[
 W_\alpha(t,v)=2\alpha^2-
       \alpha^2e^{\kappa(t-T)}\cos v .                \tag{PFA14}
\]
Then
\[
 TW_\alpha+L_1W_\alpha=0,\qquad
 \alpha^2\le W_\alpha\le3\alpha^2,\qquad
 {\cal A}_{W_\alpha}\le C_T\alpha^2.                 \tag{PFA15}
\]
For small alpha its raw fold is W itself. The single immutable
bit I=0 has uniformly small phase and receiving error. The
field is independent of position and its original equation
holds at every phase point for the entire interval.

Take \(\rho_R\) supported in [-1,1], with positive smooth density
near zero. At incoming velocity v=0, the relative filter reads
\[
 1-\cos y\le
       {\delta\over\alpha^2e^{\kappa(t-T)}} .
 \tag{PFA16}
\]
If \(\delta/\alpha^2\to0\), its support lies in
\[
 |y|\le C_T\sqrt{\delta/\alpha^2}.
\]
The normalized receiver's second moment, and hence its variance,
is at most \(C_T\delta/\alpha^2\). Its unnormalized acceptance
mass is of order \(\sqrt{\delta/\alpha^2}\), uniformly on the
fixed interval when the reference density is positive at zero.

In particular choose
\[
 M=\alpha^{-2},\qquad \delta=\alpha^3 .
\]
Then \(\delta MT=T\alpha\), so PFA11 remains O(alpha), but the
normalized receiver variance at v=0 is O(alpha) and its support
shrinks to zero. It has no fixed positive product submeasure
on any fixed receiving interval away from zero. Thus even an
arbitrarily fast accepted clock and a full original pointwise
equation do not justify a uniform broad-receiver assertion.

If compact classical prelimits are desired, cut PFA14 off in
phase outside growing boxes, keeping it unchanged on twice
the original box. The original interior residual is a full-tail
error \(O(\alpha^2R_j^{-\sigma})\to0\), and the displayed local
filter calculation is unchanged. No target counterexample is
being constructed: this calibration has one near-zero bit and
no nontrivial two-anchor oscillation.

## 8. Exact gain and remaining geometric premise

PFA constructs an actual fast filtered-reset law with all
later base jumps retained, uniform true-exit control, and a
literal field-jump budget. It also proves that finite
concatenations of pointwise admissible controls spend one
global native budget, rather than a fresh budget at each stage.

The fast source is field-filtered. Its full-velocity product
content, a common component for opposite colors, and a
successful controlled coupling remain unproved. PFA14--16
show why no uniform receiver variance or product minorization
may be inferred solely from the paid work and clock rate.
The unfiltered base source in PFA12 remains available, but
its original receiving/communication problem has not been
replaced by the fast source. The target remains unresolved.
