# Separate exact-anchor barriers for asynchronous path proximity

**MAP29 v1, 18 November 2026.** From the two *exact* same-time sharp anchors, each original marginal admits a nonnegative submartingale with initial value zero and mean at most \(C\alpha H\) through horizon \(H\le1\). This bounds the probability that two whole paths come close in the kinetic spacetime metric, including different, future-selected times and arbitrary couplings of the two full original path laws. In particular no joined-filtration martingale assumption or first-crossing compensator is needed for the upper estimate. A lower communication estimate beating it for a general unit contact is open.

## The exact profiles and smooth cost

Use \(\sigma=2s,\ p=1+\sigma\), STF's eighth-power gauge
\[
 d_0((x,v),(y,w))=(|v-w|^8+|x-y|^{8/p})^{1/8},
\]
and STE's spacetime gauge
\[
 d((t,x,v),(s,y,w))=
       (|t-s|^{8/\sigma}+|v-w|^8+
           |x-y-(t-s)(v+w)/2|^{8/p})^{1/8}.
\]
Reflect physical time and space together to use transport \(X'=V\). Let \(U\) be the resulting sharp ancient profile, with \(U(0,z_i)=i\) and \(d_0(z_1,z_0)=1\). Its exact same-time modulus is \(d_0^\alpha\); its spacetime modulus is \((1+C_s\alpha)d^\alpha\) by STE1. Apply MRP1 starting from each exact anchor (or condition its common two-point initial bit). The two original admissible kinetic semimartingales have increment-even predictable stable-comparable rows, zero continuous velocity martingale characteristic, symmetric zero drift and a genuine uniformly integrable \(U(t,Z^i_t)\) martingale. Their evolution laws can differ. No common Markov family is required. Write \(\bar z_i(t)=(x_i+t v_i,v_i)\).

Fix \(q\) and a small exponent ceiling \(0<\alpha_0<q<\min(1,\sigma)\), with the ceiling also within MRP's range. Choose a smooth function \(\ell\) on nonnegative radii that is zero on \([0,1/4]\), equals \(\log r\) on \([1/2,\infty)\), and is at least \(\log r\) where \(r>0\). A smooth cutoff times \(\log r\) on the transition interval suffices. Put \(B_\alpha(z)=\exp(\alpha\ell(d_0(z,0)))\). Then
\[
 B_\alpha(z)\ge d_0(z,0)^\alpha,\qquad
 B_\alpha(z)\ge e^{-c_0\alpha},\qquad B_\alpha(z_1-z_0)=1.           \tag{1}
\]
Reflection of the argument does not change \(B_\alpha\). On \(d_0\ge1\) anisotropic scaling gives \(|D_v B_\alpha|\le C\alpha d_0^{\alpha-1}\),
\(|D_x B_\alpha|\le C\alpha d_0^{\alpha-p}\), and the second-order analogues. Indeed \(8/p>2\) suffices for a uniform second derivative on the fixed unit annulus, and differentiation of the power contributes the factor \(\alpha\). The derivatives up to order two are \(O(\alpha)\) on compact sets, including the transition to the constant core. In particular
\[
 \sup_z\bigl(|D^2 B_\alpha(z)|+|v\cdot D_x B_\alpha(z)|\bigr)\le C\alpha .
                                                                        \tag{2}
\]
For the transport term at large \(d_0\), use \(|v|\le d_0\) and \(\alpha<\sigma\).

For any linear mark map \(w\mapsto(cw,w)\) with \(|c|\le1\), the symmetric stable generator of \(B_\alpha\) after translation has absolute value at most \(C\alpha\), uniformly at every center and under every original row. On \(|w|\le1\), use (2) and symmetric pairing. In the outer region
\[
 \sup_z|B_\alpha(z+h)-B_\alpha(z)|\le C\alpha(1+|h|)^q,\quad |h|\ge1.
\]
If \(d_0(z,0)\le C_1(1+|h|)\), both radii are at most \(C_2(1+|h|)\) and \(|B_\alpha-1|\le C\alpha[1+\log(2+d_0)](1+d_0)^\alpha\). Absorb the log with \(q-\alpha_0>0\). Otherwise along the segment the radius is comparable to \(d_0(z,0)\) (by the explicit gauge or its norm triangle inequality componentwise). The gradient bound gives \(C\alpha |h|d_0(z,0)^{\alpha-1}\le C\alpha |h|^q\). The outer integral converges since \(q<\sigma\). Bounded \(h\) along a mark \(1\le|w|\le C\) also fits a uniform bound. These estimates justify the local Itô formulas and optional comparison by truncation: the stable upper bound controls every moment of the path supremum of sufficiently small positive order below \(\min(1,\sigma)\), chosen strictly above \(\alpha_0\). Uniform integrability follows on the fixed horizon. The same proof works for a path starting from a deterministic phase even if it is not one of the two anchor laws.

## Deterministic barriers from the opposite true martingale

Fix a terminal time \(t\le1\) and any phase \(z\). On an opposite path at intermediate time \(s\le t\), use the future-predicted phase \((X_s+(t-s)V_s,V_s)\). Its transport cancels in this free chart, and the physical mark jump is \(((t-s)w,w)\). The preceding generator bound and the initial free flight imply
\[
 \left|{\mathbb E}_i B_\alpha(z-Z^i_t)
                   -B_\alpha(z-\bar z_i(t))\right|\le C\alpha t.       \tag{3}
\]
This comparison is uniform in the phase \(z\), in particular for unbounded receiving velocities. At the common deterministic time the sharp same-time estimates can be integrated against the opposite *original* law. Its martingale has expectation exactly its starting bit, hence
\[
 U(t,z)\le B_\alpha(z-\bar z_0(t))+C\alpha t,\qquad
 1-U(t,z)\le B_\alpha(z-\bar z_1(t))+C\alpha t .                     \tag{4}
\]

Define the two separate slacks
\[
 R_1(t,z)=B_\alpha(z-\bar z_0(t))-U(t,z)+C_*\alpha t,\qquad
 R_0(t,z)=B_\alpha(z-\bar z_1(t))-1+U(t,z)+C_*\alpha t .             \tag{5}
\]
For a structural \(C_*\) both are globally nonnegative by (4) and satisfy \(R_i(0,z_i)=0\). When evaluated on their own original paths they are true submartingales with
\[
                         {\mathbb E}_iR_i(H,Z^i_H)\le C\alpha H.      \tag{6}
\]
In fact the physical transport of \(B_\alpha(z-\bar z_{1-i}(t))\) is exactly \((v-v_{1-i})\cdot D_x B_\alpha(z-\bar z_{1-i}(t))\), bounded by (2). Its true even-mark generator has absolute value \(C\alpha\) by the same test with \(c=0\). Choosing \(C_*\) above the structural lower drift bound gives the submartingale; the upper drift bound and the initial value give (6). The sign-chosen remainder involving \(U\) is a true martingale, so no calling-time cost associated with predicting a different path enters here.

## Arbitrary separate stops, and arbitrary times for the probability bound

Write, for \(a\ge0\),
\[
 k_\alpha(a)=\big[2e^{-c_0\alpha}-1-(1+C_s\alpha)a^\alpha\big]_+ . \tag{7}
\]
At any two spacetime points, even of different times, the sum \(R_0(t_0,z^0)+R_1(t_1,z^1)\) dominates \(k_\alpha(d((t_0,z^0),(t_1,z^1)))\). Use (1), nonnegativity from (4), and STE's actual spacetime comparison for \(U(t_1,z^1)-U(t_0,z^0)\).

Let each \(\tau_i\le H\) be a stopping time for its *own* law, allowing independent initial randomization preserving its original martingale properties. For every coupling of the resulting marked time/phase marginals one has
\[
                    \int k_\alpha(d)\,d\pi\le C\alpha H .             \tag{8}
\]
Optional sampling and (6) give the bound separately on each \(R_i\); dependency under the output coupling is arbitrary. In particular (8) pays a truncated logarithm beyond a fixed coarse threshold. More explicitly, for sufficiently small structural \(\alpha_0\), constants \(C_2,c>0\) give
\[
 k_\alpha(a)\ \ge\ c\alpha\,[\min(\log_+(1/a),1/\alpha)-C_2]_+.
\]
To see this, use \(1-e^{-s}\ge(1-e^{-1})\min(s,1)\) and absorb the \(O(\alpha)\) terms in (7). Thus the integral of this truncated logarithm is \(O(H)\) even for asynchronously selected honest endpoints. The lower threshold inside the integrand must be kept when \(H\) is small.

There is also an estimate for the two *entire path ranges*. Let \(\Pi\) be any joining with the two original full path marginals. There is no adaptedness condition on the joining. If \(t_0,t_1\in[0,H]\) are selected with knowledge of both entire paths, then for every \(\delta>0\) with \(k_\alpha(\delta)>0\),
\[
 \Pi\big\{\exists\,t_0,t_1\le H:\,
       d((t_0,Z^0_{t_0}),(t_1,Z^1_{t_1}))\le\delta\big\}
              \le {C\alpha H\over k_\alpha(\delta)} .                 \tag{9}
\]
Indeed, on this event at least one *marginal* path supremum of \(R_i\) is at least \(k_\alpha(\delta)/2\). The two individual Doob maximal inequalities and (6) prove (9). The existence event can equivalently be bounded in outer probability, or first use strict neighborhoods and cadlag paths and then decrease the radius to \(\delta\). In particular for \(\log(1/\delta)\) above a structural constant, and bounded away from its threshold by a structural factor, the right side is at most \(C H/\min(\log(1/\delta),1/\alpha)\). The integrated bound (8) was proved for own-law stopping times; selecting the largest future slack does not give its \(L^1\) counterpart for arbitrary times.

The exact target-failure application uses STF, STE and MRP's genuine individually correct laws, in the same forward time convention after the common reflection; no limiting stopping rule or external code reweights those laws. At a pure spatial unit contact a short interval \(H\) may demand a rare velocity flight of size \(H^{-1}\) to cover the initial position gap. The stated upper bounds need a native lower estimate at the same scales. Position crossing by itself can occur with macroscopically different velocities, and an arbitrary coupling cannot manufacture a missing true receipt in either marginal. Those obligations remain open for mixed and spatial contacts.

Inputs: STF substantive source 13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43, STE a1de247bcedcfc1a67087f94cacc7252ab3a76b2, MRP `research/legacy-root/notes/2026-10-27a/sharp_profile_relaxed_martingale_realization_20261027a.md`. LNM 984b9a4fe173fcb33546a62e9c9fc709963c1ac1 already proves the algebraic integrated log consequence for a common-clock receiving measure with given \(O(\alpha)\) deficit. The exact same-time pair cutoff \(B_\alpha\) and \(O(\alpha H)\) clock were communicated in this run by `/root/receivers`. Here opposite-anchor smoothing produces the two nonnegative marginal slacks, the shorter-horizon budget on asynchronous own stops, and the full-range arbitrary-joining result.