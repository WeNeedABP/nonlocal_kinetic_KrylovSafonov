# Inverse-image capture can replace forward-map absolute continuity

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **IFO31**, version 2.
Status: proved conditional scalar overlap gate and actual BPF application;
the additional native inverse-image estimate remains open.

The distinction is useful for the SOF route. A monotone endpoint map may
have jumps and still push parameter Lebesgue measure to an absolutely
continuous spatial measure. Forward-map absolute continuity is a
sufficient way to prove image coverage in SOF, but it is not necessary
for overlap. A sufficiently strong **upper** density estimate, together
with the native fan's subquadratic displacement budget, also forces a
common component. The BPF example does not obstruct this latter route.

## 1. Exact inputs and a stronger averaged SOF fan bound

SOF, `research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md`, source blob
`8722c1037b5281e83375a0a2b2e89c891a4c2300`, was read completely here.
Its actual source and realization are those of NSE, blob
`15ac751466206b6d6582058b09d1e3eaa28de537`; that source was also read
completely. In particular the following estimates concern their own
Brownian-center selector laws, not a transfer from the original CPB law.

Use the scalar hypotheses SOF1--2, with fixed `0<T0<T1`, `b>0`, and
the uniform bounds `M,S,A`. At the chosen actual good initial time,
each nonnegative deficit has a minimum `(x_i,v_i)` with

\[
 |x_i|+|v_i|\le M,\quad h_i(x_i,v_i)\le M,
 \quad\int_{|u-v_i|\le R_{rec}}
 [h_i(x_i,u)-h_i(x_i,v_i)]|u-v_i|^{-1-\sigma}du\le S.       \tag{IFO1}
\]

Choose `R>=2(M+1)` and then `R_rec>=2R`, before the native classical
index as required by SOF. Sample the initially independent parameter
`Z` uniformly on `[-R,R]`. Its actual center is
`C_t=Z+sqrt(2)B_t`, and its actual spatial velocity is an active
proximal winner, or the first moment of the retained active Young
measure. Let

\[
 D_i(t,x,c)=\inf_v[h_i(t,x,v)+b|v-c|^2].                    \tag{IFO2}
\]

At time zero use the competitor `v=Z`. Positivity and (IFO1) imply

\[
 E_Z D_i(0,x_i,Z)
 \le {1\over2R}\int_{-R}^R h_i(0,x_i,z)dz
 \le M+C_\sigma S R^\sigma.                              \tag{IFO3}
\]

For the last inequality, multiply the nonnegative integrand in (IFO1)
by `(2R)^(1+sigma)` before integrating on `[-R,R]`. The full finite
receiver margin is retained. This averaging avoids a pointwise height
bound at every individual remote center.

SOF6's actual stopped height inequality is linear in `D_initial+1`,
with a constant independent of `R`. Averaging that inequality over the
initial parameter, then removing its true height and source stops in
the established NSE/SOF limiting order, gives

\[
 \sup_{t\le T_1} E D_i(t,X_t,C_t)
       +bE\int_0^{T_1}|V_t-C_t|^2dt
       \le C(1+R^\sigma).                                \tag{IFO4}
\]

For a retained active probability measure, Jensen gives the same
bound on its mean spatial velocity. The curvature budget also remains
on this same law, though it is not needed for the following geometry.

Since `X_t=x_i+integral_0^t V_s ds`, Cauchy and Brownian maximal
moments yield

\[
 \boxed{\quad
 E\sup_{t\le T_1}|X_t-tZ|^2\le C(1+R^\sigma)=o(R^2).
 \quad}                                                   \tag{IFO5}
\]

The initial position and the integral of the common Brownian center
are included in `C`. This is an actual uniform-parameter fan estimate,
not a statement about every deterministic offset or every residual
outcome. It is available for both colors with the same constants.

## 2. A quantitative inverse-image overlap criterion

Retain SOF's jointly ordered actual endpoint maps

\[
 A_i(t,z;\omega)=X_t^{z,i},\qquad i=0,1,
\]

whose evaluation at the independent uniform `Z` agrees with the
actual selected mixture for almost every `(omega,t,z)`. Suppose, in
addition, that for almost every `(omega,t)` in `[T0,T1]`,

\[
 A_i(t,z_2;\omega)-A_i(t,z_1;\omega)
       \ge\kappa t(z_2-z_1)\quad(z_1<z_2),
 \qquad\kappa>1/2.                                       \tag{IFO6}
\]

This is an inverse Lipschitz bound. It permits jumps of the forward
map and does not assert that the map covers any interval.

For every interval `J`, its inverse image under a monotone map obeying
(IFO6) has length at most `|J|/(kappa t)`. By interval covering, the
same bound holds for every Borel spatial set. The conditional sampled
law, and hence its average, therefore has a density `p_i(t,x)` with

\[
                    0\le p_i(t,x)\le{1\over2\kappa Rt}.   \tag{IFO7}
\]

Fix a small `epsilon>0` and put

\[
 I_t=[-(t+\epsilon)R,(t+\epsilon)R],\qquad
 \eta_R={C(1+R^\sigma)\over\epsilon^2R^2}.
\]

From (IFO5), each law has mass at least `1-eta_R` in `I_t`, uniformly
for `T0<=t<=T1`. Since `max(p_0,p_1)` is bounded by the same density
cap in (IFO7),

\[
\begin{split}
 \int_{I_t}\min(p_0,p_1)dx
 &=\int_{I_t}(p_0+p_1-\max(p_0,p_1))dx\\
 &\ge2(1-\eta_R)-{1+\epsilon/t\over\kappa}\\
 &\ge2(1-\eta_R)-{1+\epsilon/T_0\over\kappa}.              \tag{IFO8}
\end{split}
\]

Choose `epsilon` so `(1+epsilon/T0)/kappa<2`, then choose one finite
`R` sufficiently large. The right side is a fixed positive number.
All these choices precede the native index. Integration in physical
time gives a nonzero common component of the two actual time-retaining
spatial occupations. SOF/FLR's existing native finite-level separation
would then contradict it.

Thus (IFO6), if proved from the shared native source, closes the scalar
overlap gate without the forward-map absolute continuity used in SOF.
No such native estimate is proved here.

The criterion also permits a common residual event of probability at
least `p_*>0`, independent of the sampled parameter, on which (IFO6)
holds. Restrict both mixtures to that event. Their common density cap
is `p_*/(2kappa Rt)` when the event probability equals `p_*` (use its
actual probability otherwise), and (IFO8) becomes
`p_*[2-(1+epsilon/T0)/kappa]-2eta_R`. This is still positive for large
`R`. More generally, an upper-density cap after deletion of a small
mass suffices; an everywhere pathwise co-Lipschitz assertion is only
one way to obtain that cap.

## 3. The actual BPF family passes this different gate

BPF31 v3, `communication_brownian_proximal_feedback_parameter_jump.md`,
blob `61d7cd74763a7cad02ebc896b4ed8b8d2f617fb8`, has a unique smooth
selector at each finite index, with

\[
 g_c\ge2/3,\qquad g_x\ge0,\qquad |g(t,x,c)-c|\le a.        \tag{IFO9}
\]

For two offsets, let `Delta X=X^{z_2}-X^{z_1}`. Comparison gives
`Delta X>=0`, and the two derivative signs in (IFO9) imply

\[
 {d\over dt}\Delta X
 =g(t,X^{z_2},C+z_2)-g(t,X^{z_1},C+z_1)
 \ge(2/3)(z_2-z_1).
\]

Hence every retained limiting endpoint map satisfies (IFO6) with
`kappa=2/3`. The bound on `g-c` also gives (IFO5), in fact with a
constant independent of the parameter radius. These inequalities hold
for two such BPF families with bounded initial positions and the same
uniform parameter mixture. Formula (IFO8) then gives them a common
time-retaining spatial component for a sufficiently broad fixed
parameter interval.

This is compatible with BPF's positive-probability endpoint jumps.
Those jumps create holes in a conditional image; they do not collapse
parameter mass. Broad source mixtures and the inverse-image density
cap force overlap despite those holes. BPF therefore blocks the stated
SOF forward-AC sufficient premise but does not block (IFO6)--(IFO8),
and is not an overlap counterexample.

## 4. Why a weaker unquantified inverse bound is insufficient

There is an elementary sharp obstruction to deleting the numerical
capture condition. Fix `0<kappa<=1/2`, a cell width `ell`, and write
`z=k ell+s`, `0<=s<ell`. Define two increasing maps

\[
 A_0(z)=k\ell+\kappa s,\qquad
 A_1(z)=k\ell+(1-\kappa)\ell+\kappa s.                     \tag{IFO10}
\]

Each satisfies `A_i(z2)-A_i(z1)>=kappa(z2-z1)` and
`|A_i(z)-z|<=ell`. Each has an absolutely continuous inverse on its
image, and each pushes parameter Lebesgue measure to a bounded density.
Nevertheless their image cells are the disjoint first and last
`kappa` fractions of every spatial cell. Their pushforwards are mutually
singular as measures (both are Lebesgue absolutely continuous with
disjoint supports). Enlarging the parameter interval gives simultaneous
outward bracketing of any fixed interior target interval. Sending
`ell` to zero gives arbitrarily strong near-identity moment bounds,
while the common component remains zero.

This is a geometric diagnostic, not an actual native PDE family.
It shows that monotonicity, outward range, a subquadratic displacement
budget, and some finite inverse Lipschitz constant do not alone suffice.
The quantitative density cap in (IFO8), or another genuine mechanism
controlling image holes/compression, must be retained.

## 5. Exact native obligation

The source-dependent missing estimate can now be posed as an inverse
capture problem rather than a forward regularity problem: prove a
sufficiently strong upper bound on the spatial mass of the actual
broad-center NSE/SOF mixture, possibly after a small paid deletion.
The shared native field and its two source inequalities may prevent
the simultaneous compression needed to evade (IFO8). Neither ordinary
proximal monotonicity nor the old mean-square selector displacement
does so. The CPB stable-law budget has not been transferred to this
Brownian selector law at any step above.

Version 1, blob `7400dbb4910f063e8f70b012dd9aa4fb8f1292a0`, is
preserved in `../versions/communication_inverse_capture_overlap_gate_v1.md`.
Version 2 corrects only the SOF source path, verified against the Git
tree at its stated immutable blob; the mathematical statements are unchanged.
