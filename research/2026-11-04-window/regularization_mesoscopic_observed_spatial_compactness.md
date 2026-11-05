# Mesoscopic Gaussian spatial compactness for arbitrary bounded-jump controls

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Status: complete auxiliary theorem; independent audit requested.
Abbreviation: MOC. The exact target remains unresolved.

The actual bounded-jump law need not have a density and need not belong to a finite-clock class. Its spatial occupation, after an independent Gaussian observation of width comparable to the CUBE of the largest jump, is uniformly compact in total variation as that jump tends to zero. The limiting spatial occupations are those of actual uniformly elliptic local kinetic diffusions. This gives a universal observed decoder-risk floor without any inner-cutoff-dependent onset. A separate one-sided envelope lemma pays this observation on OEG's new laws, but the large-tail suppression price remains.

## MOC1. Actual-law hypotheses and source-time observation

Let `epsilon -> 0`. Suppose `V^epsilon` is a pure-jump square-integrable martingale with even predictable compensator `n_t^epsilon(dw)dt`, exact transport `X_t=X_0+integral_0^t V_s ds`, and

\[
 \operatorname{supp}n_t^\varepsilon\subset B_\varepsilon,
 \quad A_t^\varepsilon={1\over2}\int ww^Tn_t^\varepsilon(dw),
 \quad \lambda_0 I\le A_t^\varepsilon\le\Lambda_0 I,
 \quad \int|w|^4n_t^\varepsilon(dw)\le C_4\varepsilon^2.
                                                               \tag{MOC1}
\]

The initial phase lies in a fixed compact `K`. Controls may retain the entire original past. There is no finite-activity, annular lower ratio, mark-density, Markov, or additive-core hypothesis.

Set `h=c_* epsilon^2`, with `c_*` at least the structural threshold in BMK3, and put `a_*=lambda_0/2`. Define the physical-source covariance

\[
 Q_h=2a_*\int_0^h
        \begin{pmatrix}-rI\\I\end{pmatrix}
        \begin{pmatrix}-rI&I\end{pmatrix}dr
     =2a_*\begin{pmatrix}h^3I/3&-h^2I/2\\-h^2I/2&hI\end{pmatrix}.
                                                               \tag{MOC2}
\]

Here `p_Q` denotes the centered Gaussian with covariance `Q`. Let

\[
 \rho_\varepsilon(t,z)=E p_{Q_h}(z-Z_t^\varepsilon),
 \qquad Z_t^\varepsilon=(X_t^\varepsilon,V_t^\varepsilon).
                                                               \tag{MOC3}
\]

This observation is at the SAME physical source time `t`. Its spatial marginal is the law of

\[
 X_t^\varepsilon+\eta_h,\qquad
 \eta_h\sim N(0,2a_*h^3I/3)
\]

with independent noise. There is no outgoing `h V_t` shear in this marginal. BMK's characteristic covariance `Sigma_(t,t+h)` becomes precisely MOC2 after the determinant-one map `(Y,V) -> (Y+tV,V)`. The alternative output frame at time `t+h` used in BMK5 has a different shear; it is not used here.

BMK3, applied on horizon `1+h`, gives a structural exponent `p>1` such that

\[
 \int_0^1\|\rho_\varepsilon(t)\|_p^pdt\le C.              \tag{MOC4}
\]

If the supplied process ends at time one, extend it after that time by any independent symmetric bounded-jump martingale satisfying MOC1; the estimate for the original interval is unchanged. Every broader Gaussian convolution `mu_t*p_(c Q_h)`, `c>=1`, has no larger `L^p` norm and obeys the same bound.

## MOC2. Exact observed forward equation with a small horizontal flux

Taylor's exact segment identity gives

\[
 T\rho_\varepsilon=\sum_{i,j}\partial_{v_iv_j}G_\varepsilon^{ij}
                       +\nabla_x\cdot B_\varepsilon,       \tag{MOC5}
\]

where

\[
 G_\varepsilon(t,z)=E\int ww^T\int_0^1(1-\theta)
 p_{Q_h}(z-Z_t^\varepsilon-(0,\theta w))d\theta\,
                                          n_t^\varepsilon(dw),
                                                               \tag{MOC6}
\]

and

\[
 B_\varepsilon(t,x,v)
       =E[(v-V_t^\varepsilon)p_{Q_h}(x-X_t^\varepsilon,
                                              v-V_t^\varepsilon)].
                                                               \tag{MOC7}
\]

The sign of the horizontal term follows directly from
`(partial_t+v dot grad_x)p(x-X_t,v-V_t)` having transport part
`(v-V_t) dot grad_x p`. Formula MOC6 includes the integral `1-theta`, so its total matrix mass is exactly `E A_t`.

In particular `G` is positive semidefinite and its spacetime trace mass is uniformly bounded. A stronger density estimate is available here. The exact leverage identity for MOC2 is

\[
 (0,w)^TQ_h^{-1}(0,w)=\frac{2|w|^2}{a_*h}.
\]

Since `|w|<=epsilon` and `h>=c_*epsilon^2`, completing the Gaussian square yields

\[
 p_{Q_h}(z-(0,\theta w))\le C p_{2Q_h}(z),\qquad0\le\theta\le1.
\]

Consequently

\[
 0\le G_\varepsilon(t,z)\le C\bar\rho_\varepsilon(t,z) I,
 \quad \bar\rho_\varepsilon=\mu_t*p_{2Q_h},
 \quad \|G_\varepsilon\|_{L^p((0,1)\times\mathbb R^{2d})}\le C.
                                                               \tag{MOC8}
\]

The matrix bound uses the conditional second-moment upper bound before taking the expectation. It does not condition the source law on an external trajectory.

For the horizontal current, a Gaussian coordinate is bounded by its standard deviation times a broader Gaussian. Since the velocity covariance block of `Q_h` is `2a_*h I`,

\[
 |q_v|p_{Q_h}(q)\le C\sqrt h\,p_{2Q_h}(q).
\]

Thus

\[
 |B_\varepsilon|\le C\sqrt h\,\bar\rho_\varepsilon,
 \qquad \|B_\varepsilon\|_{L^p}\le C\sqrt h\longrightarrow0.
                                                               \tag{MOC9}
\]

This is an actual `L^p` smallness statement. A small weighted quadratic action alone would not give the next conclusion, as HQC shows. The Gaussian relation and the BMK density estimate are both used.

## MOC3. Strong compactness of the observed spatial occupations

Let `chi(t,x,v)` be a smooth compact cutoff with time support inside `(0,1)`. Multiplying MOC5 by `chi` expresses `T(chi rho_epsilon)` as:

- finitely many velocity derivatives of compactly supported signed measures with uniformly bounded total variation; these arise from `G`, the transport cutoff, and the ordinary product rule;
- the full spatial derivative `div_x(chi B_epsilon)`, whose data converge strongly to zero in `L^p`;
- a cutoff-current term with `L^1` norm tending to zero.

The first family is handled by the TSCM1 inverse-divergence/Bessel-kernel reduction. In `y=(t,x)` dimension `d+1`, its data become strongly compact in `L^r` for every

\[
 1<r<\min(p,1+1/d).
\]

The second family is already strongly compact in that space on the fixed support. Perthame--Souganidis (1998), Theorem 2 and its time-derivative remark, therefore apply to the finite combined list of full `y` derivatives and velocity derivatives. For every compactly supported smooth velocity test `phi`,

\[
 \int\rho_\varepsilon(t,x,v)\phi(v)dv
\]

is relatively compact in local `L^r(t,x)`.

Uniform covariance and compact initial data give uniform second moments of the actual velocity and position on `[0,1]`. Adding the Gaussian in MOC2 preserves these bounds. Removing a velocity cutoff costs at most `C/R^2`, removing a spatial cutoff has the same bound, and the two terminal time strips cost at most their lengths. It follows that, along every sequence `epsilon_n -> 0`, the spatial measures

\[
 \widetilde\mu_\varepsilon(dt,dx)
   =dt\,\Law(X_t^\varepsilon+\eta_h)(dx)
\]

have a subsequence converging in total variation to a density `m(t,x)dt dx` of mass one:

\[
 \|\widetilde\mu_{\varepsilon_n}-m(t,x)dt dx\|_{\rm TV}
                                                     \longrightarrow0.
                                                               \tag{MOC10}
\]

This is a conclusion for the OBSERVED spatial occupation. It does not imply that the actual unobserved phase law has a density, nor that an arbitrary measurable decoder is stable under the observation.

## MOC4. Identify the limit and obtain a universal observed-risk floor

The actual pairs `(X^epsilon,V^epsilon)` and the brackets
`2 integral A_t^epsilon dt` have the joint compactness used in FDR/UDR. The jumps vanish, fourth moments are uniformly bounded, and limiting martingale identities retain a continuous velocity martingale with covariance between `2lambda_0 I` and `2Lambda_0 I`. Exact `X'=V` passes to the limit. Thus every subsequential limit is an actual local kinetic diffusion with progressively measurable uniformly elliptic velocity covariance and initial phase in `K`.

The Gaussian noise in MOC2 tends to zero in second moment, so the weak limit of the observed spatial occupation in MOC10 is the spatial occupation of that SAME local limit. UDR's local-diffusion pair class has total-variation-compact spatial occupations and positive almost-everywhere densities. Write its positive minimum overlap as

\[
 c_0=c_0(d,\lambda_0,\Lambda_0,K)>0.
\]

UDR states its local class first for deterministic initial phases. The same floor holds for arbitrary initial distributions supported in `K`: disintegrate each actual law over its time-zero phase. Almost every conditional law retains the martingale and covariance hypotheses with that deterministic start. If their spatial occupations are `mu_z,nu_w` and initial laws are `eta,zeta`, concavity of the pointwise minimum gives

\[
 \left\|\left(\int\mu_z\eta(dz)\right)
              \wedge\left(\int\nu_w\zeta(dw)\right)\right\|
 \ge\iint\|\mu_z\wedge\nu_w\|\eta(dz)\zeta(dw)\ge c_0.
\]

The density and compactness bounds also pass to these mixtures by their uniform bounds. Thus the compact-initial formulation used here does not add an unproved deterministic-start extension.

For any pair of processes satisfying MOC1 and any common Borel decoder `a_epsilon(t,x)` with values in `[0,1]`,

\[
 \boxed{\quad
 \liminf_{\varepsilon\downarrow0}\inf
 \left\{E_0\int_0^1 a_\varepsilon(t,X_t+\eta_h)dt
       +E_1\int_0^1[1-a_\varepsilon(t,X_t+\eta_h)]dt\right\}
       \ge c_0.
 \quad}                                                     \tag{MOC11}
\]

The infimum is over the entire stated actual-law class and all common decoders. Otherwise a contradicting pair sequence would have the TV limits in MOC10; the risk against those limits is at least their overlap, which is at least `c_0`.

The onset in MOC11 depends only on the displayed bounded-jump, covariance, fourth-moment and compact-initial constants. In particular it has no finite-clock density, annulus ratio, or constant-core cutoff parameter. This differs from the unobserved conclusion in UDR8.

## MOC5. OEG pays a spatial observation in the useful one-sided direction

Let `G_n,H_n` be OEG's high sup and low inf envelopes with penalty `alpha b(|a|^2+|w|^2)`. At a fixed time and velocity, `G_n` is semiconvex in position with lower curvature `-2alpha b I`, and `H_n` is semiconcave with upper curvature `2alpha b I`. For any independent centered spatial noise `eta` with finite second moment, the ORIGINAL uncut envelopes satisfy

\[
 E_\eta G_n(t,x+\eta,v)\ge G_n(t,x,v)-\alpha bE|\eta|^2,
\quad
 E_\eta H_n(t,x+\eta,v)\le H_n(t,x,v)+\alpha bE|\eta|^2.
                                                               \tag{MOC12}
\]

These follow by Jensen after adding or subtracting the quadratic. The far auxiliary cutoffs used for Dynkin in OEG do not assert global semiconvexity; apply MOC12 to the uncut envelopes, and then remove their far Gaussian observation tails using the native polynomial bound and the slow expanding cutoff. For fixed parameters the error tends to zero with `n`.

First average the raw envelopes over the common velocity ball used in OEG7. Then apply MOC12 and restore clipping by the paid old and observed range overshoots. The ordered gap is unchanged at each observation location. If the own near-bit and full-curvature budgets are bounded by `alpha A+o_n(1)`, and their range bounds have been included in `A`, the OEG spatial classifier consequently obeys

\[
 \limsup_{\alpha\downarrow0}\limsup_{n\to\infty}
 \sum_iE_i\int_0^1|a_n(t,X_t+\eta)-i|dt
 \le C\left\{\frac{R^\sigma A}{D_b}
       +\operatorname{Tail}(R)
       +\frac{bE|\eta|^2}{D_b}\right\}.                    \tag{MOC13}
\]

Here `D_b` is OEG17's positive gap coefficient on the fixed normalized horizon. The velocity tail is the actual-law tail used in the common-ball step: `C R^(-sigma)` for fixed stable upper bounds, or `C R^(-2)` for the normalized bounded-jump martingales of MOC1. The receiver range overshoot after the spatial observation is controlled by the same polynomial moment argument; it is absorbed in the first term for `R>=1`.

At MOC's minimal Gaussian scale,

\[
 E|\eta_h|^2=C h^3=C\varepsilon^6,
\]

so its additional decoder debit is precisely `C b epsilon^6/D_b`. This is a one-sided envelope argument, not a pointwise `epsilon^alpha` modulus estimate and not an old-law decoder transfer. Full PHASE observation would instead incur the larger velocity component of the Galilean quadratic penalty; spatial averaging before observation is essential here.

## MOC6. Remaining tail interface and checked external scopes

MOC11 can replace the inner-ratio-dependent UDR onset for this OBSERVED route. It does not remove the observation price in MOC13. With `epsilon=N^(-1/2)` and `D_b` of order `log b`, that price is `b/(N^3 log b)`. Keeping it small restricts the useful logarithmic gap to order `log N`. The direct large-jump suppression ledger in the companion scaling note costs `exp(CN)`, which cannot be absorbed by that logarithmic gap through these estimates. This is a limitation of the present bounds, not an impossibility theorem for a sharper tail mechanism.

Inputs reconstructed:

- BMK, `../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md`, frozen `d9479933fac674a83de5cc395096947959744770`: actual bounded-jump Gaussian `L^p` estimate with the fixed physical cutoff.
- TSCM, `regularization_three_jump_spatial_compactness.md`, frozen `0d081b2bb06b2aa63c3e4bc5db7c564ac232c010`: compact-measure averaging reduction. Only that reduction is used; no finite-clock hypothesis is imported into MOC.
- UDR, `regularization_universal_diffusion_risk_floor.md`, frozen `c39de81d9b53d3a623c93ee5c31221a9ac37a8d3`: compact local-diffusion pair class and its positive minimum overlap.
- OEG, `regularization_upper_core_ordered_envelopes.md`, frozen `071c35ad2341df54ff0f8a12f5eabbf892149953`: own-law full curvature, range, and ordered envelopes.
- Perthame--Souganidis (1998), Theorem 2 and Remark 4, primary paper: <https://www.numdam.org/item/10.1016/s0012-9593(98)80108-0.pdf>.
- Hao--Zhang (2026), Section 2, primary paper: <https://arxiv.org/html/2609.15534v1>; the local actual-law hypotheses remain those checked in FDR/UDR.

A fresh source check on 2026-11-04 also inspected Auscher--Niebel, <https://arxiv.org/pdf/2610.06214>, whose condition (1.3) is SOURCE--RECEIVER symmetry `k(t,x,v,v')=k(t,x,v',v)`, and Loher--Mooney--Mouhot, <https://arxiv.org/pdf/2610.03083>, whose general Fourier contraction uses local coefficients independent of position. Neither condition follows from the exact target's arbitrary increment-even rows. These checks do not assert a global literature-status theorem.
