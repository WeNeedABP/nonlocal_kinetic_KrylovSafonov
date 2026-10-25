# Conservative core damping and the exact core-entry flux

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary continuation of KCD/RKC. The positive damping
inside a core is established under the stated local root hypotheses. The
core-entry term is retained explicitly and is not estimated away.

## CEF1 — A compatible canonical high-core branch

Use the one-dimensional bump `psi` from KCD, with `psi(0)=1`, compact support,
and `psi(z)=1-c_psi z^2` near zero. Its compatible robust score is
`chi(z)=-psi'(z)/(2c_psi)`, so `chi(z)=z` near zero. For fixed `r,delta`, set

\[
 Z(t,x,b)=\int\psi((v-b)/r)\phi_\delta(x-y)\,d\mu_t(y,v),
 \qquad m=m_\delta.
\]

For each fixed base point, `Z(b)` tends to zero at infinity and attains a
maximum. Fix a sufficiently small core width `gamma`. Since psi is strictly
below one away from zero, there is `c_gamma>0` such that

\[
 {Z(t,x,b)\over m(t,x)}\ge1-\epsilon
 \quad\Longrightarrow\quad
 P_{\delta,t,x}(|V-b|>\gamma r)\le\epsilon/c_\gamma.
 \tag{CEF1.1}
\]

Choose epsilon so this is within the small near-total-core thresholds of
KCD and the RKC implicit-root construction for this **same score**. A global
maximizer in this regime is stationary in b. Two global maximizers would
each have nearly total gamma-r cores, hence their centers differ by at most
`2 gamma r`. Throughout the intervening segment the second b-derivative of
Z is strictly negative: its core part is the fixed negative quadratic
curvature, and its uniformly bounded outside part is made smaller by the
chosen core-error threshold. Thus the maximizer is unique.

On any open base region where the maximal fraction is above this fixed
high-core threshold, the implicit-function theorem gives a single compatible
local branch `b(t,x)`. Overlapping branches agree by uniqueness. All later
identities are asserted on regions with the base regularity needed for the
ordinary or AC chain rule; the moment-smoothed AEK setting supplies such
regularity. This is not a global smooth root assertion outside the high-core
region. Write `Z(t,x)=Z(t,x,b(t,x))` and `q=Z/m` there.

The RKC derivative estimate for this score is

\[
 |b_x|\le C(\gamma+\epsilon_0)r/\delta,
 \tag{CEF1.2}
\]

where epsilon_0 is the posterior outside-core mass. Profile-dependent
constants include the factor `2c_psi`; the score is not changed without
changing those constants.

## CEF2 — Compression inside a core is already absorbed

KCD gives

\[
 (\partial_t+b\partial_x)Z\le-c\lambda r^{-\sigma}m.
\]

Adding `b_x Z` and using CEF1.2, with `delta>=L r^(1+sigma)` and L enlarged
if needed, yields

\[
 S_Z:=\partial_tZ+\partial_x(bZ)
 \le-\kappa r^{-\sigma}Z
 \tag{CEF2.1}
\]

on the high-core branch, for a uniform positive kappa. No separate unsigned
compression variation is needed inside that region.

For a constant density threshold `M>0`, the exact positive-part
renormalization on a smooth branch is

\[
 \partial_t(Z-M)_++\partial_x\{b(Z-M)_+\}
 =\mathbf1_{\{Z>M\}}(S_Z-M b_x).
 \tag{CEF2.2}
\]

The same derivative bound, absorbed once more, gives a negative right side
at most `-kappa' r^(-sigma) Z 1_(Z>M)` wherever the high-core condition also
holds. Equation CEF2.2 by itself does not localize to that condition.

For a smooth spacetime subdomain A contained in one high-core branch, the
divergence theorem gives

\[
 \kappa r^{-\sigma}\int_A Z\,dt\,dx
 \le-\int_{\partial A}Z(n_t+b n_x)\,dS.
 \tag{CEF2.3}
\]

The right side is incoming advective core-mass flux minus outgoing flux.
Thus positive duration is paid by initial mass and core-entry flux. Entry
through the boundary of the high-core region remains a genuine term.

## CEF3 — Exact localization by the core fraction

For a finite-moment law with bounded killing, retain the notation

\[
 \partial_t m+\partial_xj=-a_0,
 \quad 0\le a_0\le Qm,
 \qquad J=j-bm.
\]

Then `partial_t m+partial_x(bm)=-partial_xJ-a_0`. For every twice
differentiable scalar eta, define

\[
 A(q)=q\eta'(q)-\eta(q).
\]

Direct chain rules, with no inequality, give

\[
 \boxed{\quad
 \partial_t\{m\eta(q)\}
 +\partial_x\{bm\eta(q)-A(q)J\}
 =\eta'(q)S_Z-q\eta''(q)Jq_x+A(q)a_0.
 \quad}
 \tag{CEF3.1}
\]

The mean compression cancels exactly. The remaining mixed term is the
relative core-entry flux. For the formal threshold choice
`eta(q)=(q-a)_+`, or via smooth approximations at a regular threshold,

\[
 \partial_t(Z-am)_+
 +\partial_x\{b(Z-am)_+-a\mathbf1_{\{q>a\}}J\}
 =\mathbf1_{\{q>a\}}S_Z
   -a\delta(q-a)Jq_x
   +a\mathbf1_{\{q>a\}}a_0.
 \tag{CEF3.2}
\]

The distributional boundary notation is only a shorthand for the smooth
identity CEF3.1 and its justified threshold limit; no general trace theorem
for arbitrary Borel centers is claimed. The sign of `J q_x` is not supplied
by core dominance. Bounded killing contributes at most `Qm` and can be
absorbed in the negative `r^(-sigma)Z` term on a fixed high-core threshold
when r is small. This does not absorb the boundary flux.

One can choose eta and its first derivatives to vanish below a threshold
where the branch is already unique. The identities then only require that
branch on the open support of the cutoff. They do not require silently
continuing a chosen root through a multimodal posterior.

## CEF4 — The relative flux is carried by tails

For the compatible score `chi_r(y)=r chi(y/r)`, score stationarity gives
`E_delta chi_r(V-b)=0`. Since `chi_r(y)=y` near zero and is compactly
supported,

\[
 {J\over m}=E_\delta[(V-b)-\chi_r(V-b)].
 \tag{CEF4.1}
\]

The integrand vanishes on a fixed inner core and has magnitude at most
`C|V-b|` elsewhere. The outside mass is at most `C(1-q)` because psi is
bounded away from one there. Cauchy--Schwarz gives

\[
 |J/m|^2\le C(1-q)E_\delta|V-b|^2.
\]

Write `u=E_delta V`, `S=E_delta(V-u)^2`. Since
`E_delta|V-b|^2=S+|J/m|^2`, taking `1-q` small enough and absorbing yields

\[
 |J|\le C m\sqrt{(1-q)S}.
 \tag{CEF4.2}
\]

Also score stationarity removes b_x from the derivative of q. With
`a(y)=phi_delta'(x-y)/phi_delta(x-y)`,

\[
 q_x=E_\delta[(\psi_r(V-b)-q)a(Y)],
 \quad
 |q_x|\le {2C_\phi\over\delta}q(1-q)
          \le {2C_\phi\over\delta}(1-q).
 \tag{CEF4.3}
\]

The bound `E|W-EW|<=2(EW)(1-EW)` for `0<=W<=1` used here follows by
bounding the positive deviation by `(1-EW)W` and the negative deviation by
`EW(1-W)`, then adding their expectations.

Together these give the explicit, still unsigned cost

\[
 |q\eta''(q)Jq_x|
 \le {C\over\delta}|\eta''(q)|
      m(1-q)^{3/2}\sqrt S.
 \tag{CEF4.4}
\]

This is sharper than treating the full mean flux as arbitrary. It retains
the physical inverse smoothing scale. Combining it by absolute values with
the existing interaction budget again produces a density/scale cost of
the type `1/(M r^2)`; no summable bound from receiving volume alone follows.

## CEF5 — Precise remaining obligation

The conservative formulation identifies a narrower missing estimate than
uncontrolled total logdensity variation: it is the signed incoming flux
`-q eta'' J q_x` through the high-core boundary, or its equivalent advective
entry measure in CEF2.3. Compression while staying inside a core has already
been absorbed by CEF2.1. A useful next result would charge that entry term
to actual collision-created tails or to a scale-summable density increment,
with the original small-kernel cutoff uniformity preserved.

Neither CEF4.4 nor the existing weighted variance bound provides that charge.
The full target remains unresolved. Independent review of this note is pending.
