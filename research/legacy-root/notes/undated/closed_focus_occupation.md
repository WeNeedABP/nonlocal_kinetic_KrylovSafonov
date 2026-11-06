# Weighted Fourier cancellation and occupation across one prescribed focus

**Status: COMPLETE AUXILIARY CANDIDATE, author checked; independent audit requested.** This note extends the checked position-independent Fourier theorem to a deterministic positive time weight and then proves projected spacetime occupation for every deterministic start in the closed-focus family. The focus parameter is arbitrary and every constant below is uniform in it. This is a proper subclass of the target kernels; no unrestricted position-dependent conclusion is asserted.

The frozen dependencies are `spatially_homogeneous_fourier.md`, `e9de79a9fab9997e16dfa03e76c0e0ac93eed51e` (SHF1–SHF6), `scalar_coupling_probe.md`, `45292c4a2feb92d0188446803beb88193493c48b` (SCP1–SCP6), and its all-dimensional extension FC5 in `focusing_coupling_probe.md`, `d23a8fa861a6001693c303b3f300c2a46d23c454`. Their complete scoped audits found NO_GAP_FOUND. The new weighted steering, transformed cutoff, conditional density, and focus-layer estimate are proved here. The child worker independently checked their algebra before this candidate was written; that preliminary check is not a review of the final file.

## CFO1 — Weighted Fourier theorem with a common additive baseline

Fix `d>=1`, `0<sigma<2`, `0<lambda<=Lambda`, and `0<g_min<=g_max`. Write `nu(dw)=|w|^{-d-sigma}dw`. Consider a Borel velocity coefficient

\[
 k(t,v,w)=b_0(t,w)+r(t,v,w),\qquad
 \lambda\le b_0\le k\le\Lambda,
 \tag{CFO1.1}
\]

where both terms are even in w, b_0 is independent of v, r is nonnegative, and for some `delta>0`,

\[
 r(t,v,w)=0\quad\hbox{if }|w|<\delta.
 \tag{CFO1.2}
\]

All bounds are pointwise. In particular the residual proposal rate is bounded uniformly in time and state by `C_d,sigma Lambda delta^{-sigma}`; pointwise finiteness alone is not the assumption. The process is the additive independent-increment process with deterministic coefficient b_0, interlaced with accepted finite residual proposals. Evenness fixes the zero-drift convention on every symmetric annulus. Its path laws are Borel in starting time and state, by this explicit recursion.

Let g be any deterministic Borel function with `g_min<=g(t)<=g_max`. Define on bounded Borel complex terminal functions

\[
 P_{s,t}^{\xi,g}F(v)
 =\mathbb E_{s,v}\left[
   \exp\left(i\xi\cdot\int_s^t g(r)V_r\,dr\right)F(V_t)\right].
 \tag{CFO1.3}
\]

There are constants C,c>0 depending only on
`d,sigma,lambda,Lambda,g_min,g_max` such that

\[
 \boxed{\quad
 \|P_{s,t}^{\xi,g}\|_{\infty\to\infty}
 \le C\exp[-c(t-s)|\xi|^{\sigma/(1+\sigma)}].
 \quad}
 \tag{CFO1.4}
\]

The constants are independent of delta, b_0, all measurable coefficient variation, and the starting velocity. Consequently, for every deterministic start, the law of `integral_s^t g(r)V_r dr` has a bounded continuous density with norm at most

\[
 C(t-s)^{-D},\qquad D=\frac{d(1+\sigma)}\sigma.
 \tag{CFO1.5}
\]

The same statements hold if the phase has a common minus sign.

## CFO2 — Proof of the weighted theorem

The common additive baseline extension is already explicit in SCP1. Its part `b_0-lambda` is coupled synchronously; the shifted-minimum lambda-stable channels and unmatched residual are precisely those of SCP2 and FC5. Thus there are structural `0<gamma<min(1,sigma)` and C_0 such that two copies of the same velocity evolution, from u,u', can be coupled measurably, synchronously after their meeting time tau, with

\[
 \mathbb P(\tau>H)
 \le C_0\min(1,|u-u'|^\gamma H^{-\gamma/\sigma}),
 \qquad
 \mathbb E\sup_{r\le\tau}|V_r-V'_r|^\beta
 \le C_0|u-u'|^\beta,
 \quad \beta=\gamma/2.
 \tag{CFO2.1}
\]

The deterministic baseline need not be homogeneous in w or continuous in time. Its additional synchronous noise does not change the velocity difference or the nonexplosion argument. The common positive lower bound and upper bound are the only constants used.

We spell out the only new part of SHF3–SHF5. On a unit steering interval, translate the initial velocity to zero and put

\[
 I=\int_{1/4}^{3/4}g(r)\,dr,
 \qquad w_* =\frac{\pi}{2I}e,
 \quad |e|=1.
\]

Then `g_min/2<=I<=g_max/2` and
`pi/g_max<=|w_*|<=pi/g_min`. The skeleton with jumps w_* at time 1/4 and -w_* at time 3/4 has terminal velocity zero and weighted integral `pi e/2`; reversing both marks gives the negative skeleton. Moving either jump time by h changes the relevant integrated weight by at most `g_max |h|`, without requiring any continuity of g. Moving the jump marks changes the weighted integral by at most g_max times their total displacement. Hence time windows and mark balls of radius `c eta`, for a sufficiently small structural c, give both endpoint and weighted-integral errors below eta/4.

The large-proposal conditioning in SHF3 applies unchanged. Choose a split radius r_0 smaller than the fixed lower bound for the mark magnitudes. Require exactly the two selected proposals, both with acceptance marks below lambda/2, and no other proposal larger than r_0. This event has probability bounded below structurally in terms of eta: the centers stay in a fixed compact annulus. Conditional on the entire large-proposal configuration, the remaining accepted small-jump sum M is a martingale and

\[
 \mathbb E[\sup_{r\le1}|M_r|^2
       \mid\hbox{large proposal configuration}]
 \le C\Lambda r_0^{2-\sigma}.
\]

This uses independent small drivers and the predictable even acceptance, and includes the independent-increment baseline. Its contribution to the weighted integral has norm at most `g_max sup|M|`. Decrease r_0 so that both errors are below eta/2 with conditional probability at least one half. Therefore, from any initial velocity v_0, the two disjoint Borel path events

\[
 E_\pm=\left\{
 |V_1-v_0|<\eta,\quad
 \left|\int_0^1g(r)(V_r-v_0)dr
                 \mp\tfrac\pi2 e\right|<\eta
 \right\}
 \tag{CFO2.2}
\]

have probabilities at least p_eta>0 uniformly in all the coefficients and g in its stated bounds.

Choose A so large that the meeting failure in CFO2.1, from two endpoints in `B_eta(v_0)` over duration `H=A eta^sigma`, is at most 1/16. Then choose eta sufficiently small that `eta<1/16`, `H<=1`, and

\[
 (8g_{\max}H)^\beta C_0(2\eta)^\beta\le1/16.
 \tag{CFO2.3}
\]

The weighted future phase difference has norm at most `g_max H sup|V-V'|`; CFO2.3 makes its chance to exceed 1/8 at most 1/16. As in SHF4, restrict the original steering path law to E_+ and E_- and rescale these disjoint restrictions to the same mass `0<p<=min(p_eta/2,1/4)`. Couple their normalized past laws, then use CFO2.1 for their future paths. Each conditional future marginal is exactly the original velocity evolution. With probability at least 7/8 the terminal velocities agree and the total scalar phase difference is within `2eta+1/8<=1/4` of pi. For any complex F with `|F|<=1`, the paired terminal contributions then have modulus at most 1/4, and at most two on the bad event. Their averaged modulus is at most 1/2. The remaining path sublaw has mass 1-2p. This gives

\[
 \|P_{s,s+L_0}^{e,g}\|_{\infty\to\infty}\le1-p,
 \qquad L_0=1+H.
 \tag{CFO2.4}
\]

All restrictions have strictly positive Borel probabilities. Their normalized path kernels and the explicit future coupling are Borel, just as in SHF4. The proof uses no conditioning on a null event or nonmeasurable choice.

For `xi!=0`, rescale with `r=|xi|^{-1/(1+sigma)}`. The new coefficient is `k(s+r^sigma u,v_0+rz,rw)`, the new baseline is `b_0(s+r^sigma u,rw)`, the residual cutoff is delta/r, and the new weight is `g(s+r^sigma u)`. All bounds are unchanged. The initial-velocity phase is deterministic and has modulus one. Thus each interval of length `L_0|xi|^{-sigma/(1+sigma)}` has norm at most 1-p. The exact weighted composition rule

\[
 P_{s,t}^{\xi,g}=P_{s,u}^{\xi,g}P_{u,t}^{\xi,g}
\]

follows from the closed velocity Markov evolution and additivity of the weighted phase. Iteration gives CFO1.4. Fourier inversion, or first convolving the spatial law with a Gaussian approximate identity, gives CFO1.5 exactly as in SHF6. A common minus sign replaces xi by -xi.

## CFO3 — Exact closed-focus cutoff family

Fix any real number T_* and put `a(t)=T_*-t`. Let

\[
 b(t,y,z)=b(t,y,-z),\qquad
 \lambda\le b(t,y,z)\le\Lambda
 \quad(z\ne0)
 \tag{CFO3.1}
\]

be Borel, defined globally in y. For a(t) nonzero define the original coefficient

\[
 k(t,x,v,w)=b(t,x+a(t)v,a(t)w).
 \tag{CFO3.2}
\]

At the one time t=T_*, assign any admissible Borel even coefficient, for example lambda; no value of b(t,y,0) is required. This single-time assignment has no effect on the jump process or spacetime occupation. For each delta>0 use the **velocity-increment cutoff**

\[
 k_\delta(t,x,v,w)=
 \begin{cases}
 \lambda,&|w|<\delta,\\
 k(t,x,v,w),&|w|\ge\delta.
 \end{cases}
 \tag{CFO3.3}
\]

This is a global actual kinetic process: velocity is full additive lambda-stable noise plus the bounded-rate accepted residual proposals, and `dX_t=V_tdt`. No rough limiting process is assumed. Its path laws are Borel in the deterministic starting time and phase point. All following estimates are uniform in delta.

For t away from the focus, set

\[
 b_\delta(t,y,z)=
 \begin{cases}
 \lambda,&|z|<\delta|a(t)|,\\
 b(t,y,z),&|z|\ge\delta|a(t)|.
 \end{cases}
\]

Then `k_delta(t,x,v,w)=b_delta(t,x+a(t)v,a(t)w)`. The phase

\[
 Y_t=X_t+a(t)V_t
 \tag{CFO3.4}
\]

has no deterministic transport term: `dY_t=a(t)dV_t`. This identity holds for the full semimartingale with its symmetric compensation convention. On any interval not meeting T_*, its jump law depends only on time and its current Y value. In particular this is a genuinely closed phase, rather than a claim that conditioning on Y closes a general kinetic kernel.

## CFO4 — Uniform spatial density away from the initial time and focus

Start the actual process at an arbitrary deterministic `(s,x,v)`. Fix an endpoint time t>s with `a_t:=T_*-t!=0`, and put

\[
 h=\min\{(t-s)/2,\ |a_t|/2\},\qquad u=t-h.
 \tag{CFO4.1}
\]

For every r in [u,t], the ratio

\[
 q(r)=\frac{a(r)}{a_t}
\]

is positive and lies in [1/2,3/2]. This is true on either side of the focus, since `a(r)=a_t+(t-r)` and `0<=t-r<=|a_t|/2`. Normalize the closed phase using the fixed endpoint denominator:

\[
 U_r=Y_r/a_t.
\]

Its jump z corresponds to the original velocity jump `w=z/q(r)`. The transformed coefficient relative to `|z|^{-d-sigma}dz` is exactly

\[
 \widetilde k(r,U,z)
 =|q(r)|^\sigma b_\delta(r,a_tU,a_tz).
 \tag{CFO4.2}
\]

It is even and satisfies

\[
 \lambda2^{-\sigma}\le\widetilde k
 \le\Lambda(3/2)^\sigma.
\]

It has the deterministic common baseline `lambda |q(r)|^sigma`. The remaining nonnegative coefficient vanishes when `|z|<delta|q(r)|`, hence in particular when `|z|<delta/2`. Thus CFO1 applies, with structural bounds independent of a_t, T_*, the starting state, and delta. The rate of its residual proposals is uniformly finite on this interval. Its future law, conditional on the full state at time u, depends only on U_u, by the same explicit independent-driver construction; no unproved uniqueness for an infinite-rate rough equation is needed.

The physical position is a weighted integral of U. Since `a'(r)=-1`,

\[
 \frac d{dr}\left(\frac{X_r}{a(r)}\right)
 =\frac{a(r)V_r+X_r}{a(r)^2}
 =\frac{Y_r}{a(r)^2}
\]

at Lebesgue-almost every r. Therefore

\[
 \boxed{\quad
 X_t=\frac{a_t}{a(u)}X_u
       +\int_u^t\left(\frac{a_t}{a(r)}\right)^2U_r\,dr.
 \quad}
 \tag{CFO4.3}
\]

The weight in this integral lies in [4/9,4]. Conditional on the full state at time u, the first term is a deterministic shift, while the integral is exactly the weighted phase governed by CFO1. Consequently its conditional spatial law has density at most `C h^{-D}`. Averaging the conditional laws proves

\[
 \boxed{\quad
 \left\|\frac{d\mathcal L_{s,x,v}(X_t)}{dx}\right\|_\infty
 \le C\min\{t-s,|T_*-t|\}^{-D},
 \quad t>s,\ t\ne T_*.
 \quad}
 \tag{CFO4.4}
\]

Here D is as in CFO1.5. The estimate is uniform over all deterministic starts, all real T_*, all cutoff scales, and the whole coefficient family CFO3.1. No independence of the random variables X_u and U_u is assumed: conditioning on the entire state freezes both, and the uniform conditional bound can then be averaged. The process before u may already have crossed the focus. That earlier history is immaterial to this argument because [u,t] avoids it.

## CFO5 — Projected spacetime occupation, uniformly across the focus

Let `0<T<=1` and let E be a Lebesgue measurable subset of `[s,s+T] x R^d`. For every deterministic starting phase point and every `0<epsilon<=1`, split off the times with `t-s<epsilon` or `|T_*-t|<epsilon`. Their total length is at most 3epsilon. At all remaining times CFO4.4 gives a spatial density bounded by `C epsilon^{-D}`. Tonelli's theorem therefore yields

\[
 \mathbb E_{s,x,v}\int_s^{s+T}\mathbf1_E(t,X_t)\,dt
 \le 3\varepsilon+C\varepsilon^{-D}|E|.
 \tag{CFO5.1}
\]

For Borel E this follows directly from the measurable transition law. For completed Lebesgue sets, first note that CFO4.4 makes every spacetime Lebesgue-null set have zero occupation except possibly at the two individual exceptional times, which themselves have zero dt measure; one may then use any Borel representative. In particular the occupation measure is absolutely continuous, with a quantitative modulus. Optimizing epsilon, and using the trivial bound T for large sets, gives

\[
 \boxed{\quad
 \mathbb E_{s,x,v}\int_s^{s+T}\mathbf1_E(t,X_t)\,dt
 \le C\min\{1,|E|^{\,1/(D+1)}\}.
 \quad}
 \tag{CFO5.2}
\]

The right side is interpreted as zero when |E|=0. Killing at any exit time only decreases the integrand, so the same inequality holds for the stopped occupation required by the conditional Holder bridge. This is occupation from **every deterministic phase point**, not merely from an initially spread distribution. Neither a bounded terminal density at the focus nor uniform integrability of the full joint (x,v) law is asserted.

## CFO6 — Time reversal, kinetic scaling, and exact limitation

The backward comparison process has decreasing physical time `t=t_0-theta` and `dX_theta=-V_theta dtheta`. Its phase `Y=X+(T_*-t)V` still has zero deterministic drift, because the coefficient of V has derivative +1 in theta. On a last subinterval avoiding the focus, the same endpoint normalization gives q in [1/2,3/2] and

\[
 X_{\theta_1}
 =\frac{a_{\theta_1}}{a_{\theta_0}}X_{\theta_0}
   -\int_{\theta_0}^{\theta_1}
       \left(\frac{a_{\theta_1}}{a_r}\right)^2U_r\,dr.
\]

The minus sign is allowed in CFO1. Thus CFO5 applies to backward comparison paths as well, with the initial-time and focus layers measured in the elapsed comparison clock.

The family is closed under Galilean kinetic scaling. Under

\[
 t=t_0+r^\sigma\bar t,\quad
 x=x_0+r^{1+\sigma}\bar x+r^\sigma\bar t\,v_0,\quad
 v=v_0+r\bar v,
\]

one has

\[
 x+(T_*-t)v
 =x_0+(T_*-t_0)v_0
    +r^{1+\sigma}
       \left[\bar x+
           \left(\frac{T_*-t_0}{r^\sigma}-\bar t\right)\bar v\right].
\]

The increment argument scales by the same factor `r^{1+sigma}`. Hence the new focus is `(T_*-t_0)/r^sigma`, and the rescaled coefficient remains in the same class, with the same lambda,Lambda. Uniformity in every real focus parameter is essential here and was proved above. A global extension needed for local comparison must extend b in its phase variable y and retain CFO3.2; setting the coefficient to lambda outside a base-velocity region would generally break closure and is not used.

This note supplies the cutoff-uniform PO hypothesis for this entire closed-focus class, including intervals that cross the focus and arbitrary measurable radial/base-phase dependence. A separate note must check the actual-kernel source comparison and the local oscillation iteration before claiming its Holder consequence. The closure CFO3.4 fails for a general coefficient depending independently on x and v. No such generalization follows from the present theorem.
