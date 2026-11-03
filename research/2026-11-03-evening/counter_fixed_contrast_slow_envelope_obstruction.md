# Fixed contrast prevents a slowly varying amplitude in the kinetic-radius counterfamily

Date: 3 November 2026. Author: `/root/counterexample`.
Status: written proof; independent audit requested. Abbreviation: FSO.

This note tests the specific possible extension of KRL in which its amplitude
`rho^sigma A(log(e/rho))` is replaced by an amplitude that decays slower than
every positive power. At a radial peak, the full elliptic row has a negative
sign that cannot be repaired at fixed contrast. The obstruction applies to
**every admissible row for these profiles**, not just KRL's selected sign
annulus. It does not prove regularity for arbitrary kinetic solutions.

The authoritative target is `../../launch_message.txt`. We retain
`0<sigma=2s<2`, `q=1+sigma`, and `0<lambda<=Lambda` throughout.

## FSO1. Exact profile and quantitative hypothesis

Write
\[
 \rho_r(x,v)=\bigl(|x|^2+(|v|^2+r^2)^q\bigr)^{1/(2q)}.
\]
Let `chi_x,chi_v` be fixed smooth cutoffs, with values in `[0,1]`, identically
one on a fixed neighborhood of zero. Assume `chi_v=1` on `B_R` for some
fixed `R>0`. Let `phi` be a fixed smooth bump, supported in `B_1`, with
\[
                   0\le\phi\le1,\qquad \phi(0)=1.
\]
No radial assumption on `phi` is needed. Let `psi` be smooth and compactly
supported, with `psi(0)=1`, and let `C_b>=0` be fixed. For a positive smooth
amplitude `b`, define the stationary smooth profile
\[
 f_r(x,v)=b(\rho_r(x,v))\sin\log(1/\rho_r(x,v))
              \chi_x(x)\chi_v(v)
      +C_b b(r)\phi(v/r)\psi(x/r^q).
 \tag{FSO1}
\]
Only the values on the fixed supports matter; `b` may be extended positively
and smoothly elsewhere. Every `r>0` gives a bounded classical profile and
complete exterior velocity values.

For the quantitative statement, suppose for some fixed `0<p<sigma` that
\[
       1\le\frac{b(r\sqrt{1+|y|^2})}{b(r)}
                 \le(1+|y|^2)^{p/2}
 \tag{FSO2}
\]
whenever `chi_v(ry)` is nonzero, and `r` is sufficiently small. For example,
it suffices that
\[
                0\le u b'(u)/b(u)\le p
 \tag{FSO3}
\]
on every radius between `r` and the largest receiving radius on that support.
The same `p` is used for all `r` in the family. This condition is a hypothesis
on the attempted profile, not an extra premise in the original target.

Take the sequence
\[
                 r_n=\exp(-\pi/2-2\pi n).
 \tag{FSO4}
\]
For large `n` all the chosen points are interior and all cutoffs at the
origin equal one. Set
\[
 R_y=\sqrt{1+|y|^2},\qquad \tau_y=\log R_y,
\]
\[
 D_{d,\sigma,\phi,C_b}
  =\int_{\mathbb R^d}
   \{1-\cos\tau_y+C_b[1-\phi(y)]\}|y|^{-d-\sigma}\,dy,
 \tag{FSO5}
\]
and
\[
 I_{d,\sigma}(p)
  =\int_{\mathbb R^d}(R_y^p-1)|y|^{-d-\sigma}\,dy.
 \tag{FSO6}
\]
Both integrals are finite, `D>0`, and `I(p)->0` as `p` decreases to zero.

**FSO theorem.** For every measurable increment-even row
`lambda<=k_r(x,v,w)<=Lambda`, the full classical generator satisfies
\[
 L_{k_r}f_r(0,0)
 \le b(r)r^{-\sigma}\left[-\lambda D+\Lambda I(p)
             +{\Lambda|S^{d-1}|\over\sigma}(r/R)^\sigma\right]
 \tag{FSO7}
\]
along (FSO4). In particular, if
\[
                         \Lambda I(p)<\lambda D,
 \tag{FSO8}
\]
then every exact stationary kinetic equation for these profiles has
\[
               \|h_r\|_{L^\infty(Q)}
                     \ge c\,b(r)r^{-\sigma}
 \tag{FSO9}
\]
for all sufficiently large `n`, where `c>0` depends only on the displayed
fixed data. This is a necessary forcing cost, irrespective of how the
coefficient row was chosen.

The `L^infty` in (FSO9) requires a small additional justification: the
pointwise extremal bound (FSO7) has a strict margin, and the extremal stable
operator of each fixed smooth bounded profile is continuous in `(x,v)`.
The transport is also continuous and vanishes at `(0,0)`. Therefore the
same lower forcing bound, with a smaller constant, holds on an open
neighborhood of `(0,0)`, for every measurable admissible row. Since the
profile is stationary this gives a positive-measure subset of `Q`.
The neighborhood need not have radius uniform in `r`.

## FSO2. Full generator proof, including all receiving and departure values

At the chosen scale, the rescaled velocity section has the exact identity
\[
 {f_r(0,ry)-f_r(0,0)\over b(r)}
 =B_r(y)\chi_v(ry)\cos\tau_y-1+C_b[\phi(y)-1],
 \qquad B_r(y)={b(rR_y)\over b(r)}.
 \tag{FSO10}
\]
Every term is an actual value of the full profile; no bump departure is
removed. The small-scale transport is exactly zero at `(x,v)=(0,0)`
because `v=0`. The time derivative is zero by stationarity.

Let
\[
                         g_0(y)=\cos\tau_y-1+C_b[\phi(y)-1].
\]
Then `g_0<=0`. If `cos(tau_y)>=0`, the difference between the right side
of (FSO10) and `g_0` is at most `B_r(y)-1<=R_y^p-1`. If the cosine is
negative and `chi_v(ry)=1`, that difference is nonpositive because
`B_r>=1`. If the cosine is negative and the cutoff is not one, the
positive error is at most `1`; this can only happen for `|y|>=R/r`.
Consequently, pointwise,
\[
 {f_r(0,ry)-f_r(0,0)\over b(r)}
       \le g_0(y)+(R_y^p-1)+1_{\{|y|\ge R/r\}}.
 \tag{FSO11}
\]
Where the cutoff vanishes, its receiving amplitude is zero, so the same
bound holds without needing the ratio hypothesis there. This is why
(FSO2) was only required on its support.

At zero velocity the gradient of the background in velocity is zero.
Also `grad phi(0)=0` because `phi` attains its maximum there. Thus all
the displayed increment integrals are absolutely convergent near zero;
the classical principal value agrees with the full integral. Multiplying
the nonpositive `g_0` by the row gives at most `lambda g_0`; multiplying
the positive error by the row gives at most `Lambda` times that error.
The substitution `w=ry` proves (FSO7), since
\[
       \int_{|y|\ge R/r}|y|^{-d-\sigma}dy
                    ={|S^{d-1}|\over\sigma}(r/R)^\sigma.
\]
This bound does not even need increment evenness at the evaluation point;
it applies in particular to every row allowed in the target.

To justify the essential forcing norm, define the extremal operator on
smooth bounded `F` by
\[
 \mathcal M^+F(x,v)=\tfrac12\int
 [\Lambda(\delta_w^2F(x,v))_+-\lambda(\delta_w^2F(x,v))_-]
                             |w|^{-d-\sigma}dw.
\]
The same proof bounds `M^+ f_r(0,0)` by the right side of (FSO7), because
it bounds every symmetric choice of the row and therefore their
pointwise supremum. For a fixed `r`, dominated convergence with the
local `C^2_v` norm and the global bound proves continuity of `M^+f_r`
in a neighborhood of the origin. At that origin the right side has a
negative margin when (FSO8) holds and `r` is small. The function
`v.grad_x f_r-M^+f_r` remains at least half this positive margin on
some neighborhood. Since `L_k f_r<=M^+f_r` at every point, the exact
forcing `h_r=v.grad_x f_r-L_k f_r` has the same lower bound throughout
that neighborhood. This proves (FSO9) in the original essential norm.

## FSO3. Explicit positive slope threshold

Let `S_d=|S^{d-1}|`. Polar coordinates and integration by parts give,
for `0<p<sigma`,
\[
\begin{aligned}
 I_{d,\sigma}(p)
  &=S_d\int_0^\infty[(1+t^2)^{p/2}-1]t^{-1-\sigma}\,dt\\
  &={S_d p\over\sigma}\int_0^\infty
               t^{1-\sigma}(1+t^2)^{p/2-1}\,dt\\
  &={S_d p\over2\sigma}
       {\Gamma(1-\sigma/2)\Gamma((\sigma-p)/2)
          \over\Gamma(1-p/2)}.
 \tag{FSO12}
\end{aligned}
\]
At zero the discarded boundary term is `O(t^(2-sigma))`; at infinity
it is `O(t^(p-sigma))+O(t^(-sigma))`, so both vanish.
The beta-integral substitution is `u=t^2`.

The integral `I(p)` is continuous and strictly increasing for
`0<=p<sigma`, with `I(0)=0` and `I(p)->infinity` as `p` tends to
`sigma`. Thus there is a unique
\[
 p_{\rm FSO}\in(0,\sigma),\qquad
     I_{d,\sigma}(p_{\rm FSO})={\lambda\over\Lambda}D.
 \tag{FSO13}
\]
Every `p<p_FSO` in this profile class forces (FSO9).
This is a **sufficient obstruction threshold**, not an assertion that
all larger exponents can be constructed or that `p_FSO/q` is the
optimal exponent for the target PDE.

Finiteness and positivity of `D` are elementary. Near zero,
`1-cos(tau_y)=O(|y|^4)` and `1-phi(y)=O(|y|^2)`. At infinity
both are bounded. The cosine term is strictly positive on some
annulus, so `D>0` even if `C_b=0`. If `C_b>0`,
\[
                           D\ge {C_b S_d\over\sigma},
\]
because `phi=0` outside `B_1`. Therefore one may use the simpler
explicit sufficient condition
\[
 {p\over2}\,
 {\Gamma(1-\sigma/2)\Gamma((\sigma-p)/2)
     \over\Gamma(1-p/2)}
                         <{\lambda\over\Lambda}C_b.
 \tag{FSO14}
\]
No theorem about variable-coefficient kinetic solutions is used here.

## FSO4. Normalization removes the apparent low-exponent oscillation

The original lower-family test points are
\[
          z_r=(3/4,0,0),\qquad z'_r=(3/4,r^q e_1,0).
\]
Their distance is `r^q`. The two radii are `r` and
`2^(1/(2q)) r`. Under (FSO2), the absolute profile difference is
at most `C b(r)`, where the constant depends on the fixed bump,
`psi`, `p`, and the cutoffs. Let
\[
                  N_r=\|f_r\|_{L^\infty(D)}
                           +\|h_r\|_{L^\infty(Q)}.
\]
For any row that makes the exact equation hold, (FSO9) implies
\[
        {|f_r(z_r)-f_r(z'_r)|\over N_r}
                         \le C r^\sigma
                         =C|z_r-z'_r|^{\sigma/(1+\sigma)}.
 \tag{FSO15}
\]
Thus choosing a below-threshold amplitude exponent does not produce
an admissible normalized low-Hölder counterexample through these
pairs. The forcing cost restores the endpoint power on this test.
This does not assert an endpoint norm bound at every pair.

## FSO5. Smooth slowly varying amplitudes cannot evade the bound

Suppose `b` is positive and nondecreasing near zero and
\[
                       {u b'(u)\over b(u)}\longrightarrow0
                                      \quad(u\downarrow0).
 \tag{FSO16}
\]
The global profile is bounded on its fixed support. This includes
`b(u)=1/[log(e/u)]^m`, `m>0`, and
`b(u)=exp(-[log(e/u)]^gamma)`, `0<gamma<1`, after smooth fixed
extensions. For every fixed `p>0`, some `r_0>0` has the slope bound
(FSO3) on `(0,r_0]` and hence the required ratio bound for all
receivers with `rR_y<=r_0`.

Apply the proof on those marks. On the remaining marks, the normalized
absolute receiver integral is bounded by
\[
              C{r^\sigma\over b(r)}
                    \int_{|w|\ge r_0/2}|f_r(0,w)|
                                      |w|^{-d-\sigma}\,dw,
 \tag{FSO17}
\]
plus the `O(r^sigma)` scaled departure contribution. The integral
is uniformly bounded because the profile is uniformly bounded there
and the domain stays away from zero. Also (FSO16) implies
`b(r)>=c_p r^p` for small `r`: integrate the logarithmic slope
inequality from `r` to `r_0`. Thus (FSO17) tends to zero whenever
`p<sigma`.

Choose once `0<p<p_FSO`. The full rescaled generator therefore has
\[
       \limsup_{n\to\infty}
       {L_{k_{r_n}}f_{r_n}(0,0)\over b(r_n)r_n^{-\sigma}}
                              \le-\lambda D+\Lambda I(p)<0.
 \tag{FSO18}
\]
In fact one can then let `p` decrease to zero and obtain the
stronger upper limit `-lambda D`. The fixed contrast cannot change
this sign. Since `b(r)r^(-sigma)->infinity`, (FSO9) forces the
actual essential forcing norms to diverge. Bounded-data normalization
still gives (FSO15).

The hypotheses concern this attempted template. They are not claimed
for every possible counterexample, and arbitrary changing angular
profiles or oscillation phases are not excluded by this theorem.

## FSO6. Relation to the saved theta-dependent constructions

KRL/CKL/BCL use `b(u)=u^sigma A(log(e/u))`. At every fixed
`theta>0`, their envelope satisfies `A'/A->0`; therefore
\[
                  u b'(u)/b(u)=\sigma-A'/A\longrightarrow\sigma.
\]
They lie above the obstruction threshold and are fully consistent
with this result. Their proved fixed-core construction imposes
`A'/A<=sigma/2`, hence retains slope at least `sigma/2` inside
that core. A diagonal that simply extrapolates the leading
`c_theta [loglog(1/u)]^2` term beyond this uniform range is invalid.

The new conclusion is stronger than that observation: replacing
those envelopes by a genuinely slowly varying amplitude, while
keeping the fixed smooth radial/bump shape, fails for **every**
allowed coefficient row. Any attempt to obtain a fixed-contrast
counterexample by this route must change the limiting velocity
shape enough to remove its positive global peak, introduce a
nonvanishing transport contribution at that peak, or depart from
the bounded-forcing/complete-profile target hypotheses. Whether
a genuinely different kinetic shape can do so remains open.

## Sources and review scope

Direct elementary calculation is the proof; no external result is
load-bearing. The recovered input template is KRL,
`../2026-11-03-window/communication_kinetic_radius_sharp_modulus_lower.md`,
Git blob `8b43eac7a29746953277599d9d362edb363e58a1`.
Its independent saved audit is
`../2026-11-03-window/alternative_audit_kinetic_radius_sharp_lower.md`,
blob `f1e8bda3a13af120e98fe32de01c83e8b5830286`.
The author read the complete KRL proof and the audit, the complete
authoritative target, and the research procedure. The exact full
receiver, departure, cutoff, transport, essential-norm and
normalization obligations are checked above. Independent review
of this new note remains pending.
