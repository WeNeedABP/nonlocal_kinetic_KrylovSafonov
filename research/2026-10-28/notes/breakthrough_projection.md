# Full-class projected occupation: attempted mechanisms and the remaining defect

Date: 27 October 2026.

## Status

This investigation did **not** prove the unrestricted projected occupation estimate, or the original all-order Hölder theorem. It found no admissible counterexample either. The positive calculation below is a mass-coordinate version of a conditional coherence estimate, in an explicitly smooth one-dimensional domain. Its rank-smoothing cost remains divergent, so it is not a claimed solution of the missing step.

The target is uniform absolute continuity of the actual projected occupation measures

$$

 \nu_\epsilon(E)=\mathbb E\int_0^{T\wedge\tau}
             \mathbf1_E(t,X_t)\,dt,
 \qquad \nu_\epsilon(E)\le\Omega(|E|),\quad\Omega(q)\to0,

$$

for arbitrary Borel projected sets, arbitrary even coefficients between the fixed stable bounds, and arbitrarily small microscopic cutoff. No restriction on radial complexity is allowed. A terminal spatial estimate is a different assertion.

## 1. What the existing exact calculations actually control

The following sources were read at repository commit `055480d0f65a62d408e1dc4648bffb9277e7092a`, or at its immediately preceding inspected commit `7cd74da36fe321e7f4a7e74a38eaea4fa5c7f8a5` where indicated. Exact blob identifiers, rather than mutable branch names, identify the mathematical versions.

| Source | Blob | Consequence and limitation |
|---|---|---|
| `moment_interaction.md` | `eac872ed9584705971170a3f79db6be08550a871` | Bounds the moment determinant; the singular projected component is monokinetic. It does not control the mass of low conditional variance. |
| `moment_bridge.md` | `964c1de981eb600c2f4a7460fc57f02555db60d5` | Gives a two-copy projected correlation estimate, but also constructs positive monokinetic spatial atoms satisfying any fixed finite polynomial moment hierarchy. |
| `convex_tomography_potential.md` | `d1133b95a39f3f5671b69f4883e905dd08d1b34f` | Gives exact convex potentials and positive full-generator source formulas. The resulting Riesz-energy bounds do not imply absolute continuity. |
| `completed_current_rigidity_interface_20261025.md` | `4dbd7e759845b0249ad6e667d6fd61aacbfc5373` | Completes killed laws by free flight and isolates the precise current product rule that would eliminate an entirely singular live component. That rule is unproved. |
| `logarithmic_conditional_coherence_20261025.md` | `4bb8be519bf349527f982b24207e02688b833159` | Sums the exact collision contributions into a favorable logarithm; physical spatial smoothing still costs an inverse smoothing radius. |
| `convex_current_quantile_probe_20261026.md` | `84d05917f9fd33b807a277b78f29c194f964b7b2` | Shows why a quantile change of variables does not automatically erase the current interaction defect. |
| `quantile_log_phase_flux_20261025c.md` | `8e81a849ebfce4a6b5c1e96053e36b955b1e452c` | Identifies the nonzero posterior-score flux through moving quantile boundaries. |
| `quantile_regularization_budget_20261025c.md` | `1dbfe0c690c0d0c986fb46baa12fb41514dadc51` | Bounds the signed quantile flux independently of cell count at a fixed regularization; the regularization cost remains. |

Two particularly important safeguards follow from these calculations.

First, the finite-moment counterexamples are not admissible kinetic process laws. They establish a logical limitation of an argument that retains only finitely many moments. They are not counterexamples to the target.

Second, an actual velocity jump emits a new velocity distribution, but the divergence of the emitted absolutely continuous current can have a singular trace on its source. Consequently it is invalid to restrict the forward equation to its singular projected component and silently discard the transported absolutely continuous component.

## 2. The low-variance reduction and its exact unpaid term

In one dimension, write the conditional velocity law as $\pi_{t,x}$, its mean as $u$, its variance as $\mathcal V$, and its spatial marginal as $m$. The interaction estimate gives an $L^2$ density for $\sqrt{\mathcal V}\,m$. In particular,

$$

 m(E)\le C|E|^{1/2}\delta^{-1/2}
              +m(E\cap\{\mathcal V<\delta\}).
 \tag{2.1}

$$

Thus all the remaining concentration may be confined to nearly monokinetic fibers. Lower ellipticity does produce velocity variance. For smooth finite-moment diagnostic laws the exact balance is

$$

 \partial_t p+\partial_x(up+c_3)+2p\,\partial_xu=\mathcal A,
 \qquad p=m\mathcal V,
 \qquad \mathcal A\ge c\lambda a^{2-\sigma}m,
 \tag{2.2}

$$

when the displayed production is taken from jumps of size at most $a$. The derivative of the third central-moment flux and the compression term have no available uniform bound. The full original law also requires the retained tail and boundary terms.

The bounded-score calculation in the current-rigidity note is more precise. After a common positive spatial convolution, let

$$

 a=\frac{m_\phi}{m},\qquad
 K=j_\phi-\frac jm m_\phi,
 \qquad D=m_{\phi^2}-ma^2.

$$

Its exact equation contains

$$

 g_{\phi^2}-2a g_\phi-2K\partial_xa.
 \tag{2.3}

$$

The first two source terms include the positive carré du champ. The mixed current term $2K\partial_xa$ is the unresolved defect; small $D$ does not control its spatial derivative. For a nondecreasing score, $K\ge0$, but no bound on the positive spatial variation of $a$ follows.

## 3. A mass-coordinate calculation

This section records an attempted improvement, with its exact smooth scope and remaining cost. Assume a smooth conservative one-dimensional kinetic density with sufficient decay and finite second moments. Put

$$

 F(t,x)=\int_{-\infty}^x m(t,y)\,dy,
 \qquad a=F(t,x),\qquad X(t,a)=F(t,\cdot)^{-1}(a),

$$

and suppose $m>0$. Regard $m,u,\pi$ as functions of $(t,a)$. Conservation of mass gives $X_t=u$. Direct change of variables in the full weak equation gives

$$

 \partial_t\pi+\partial_a Q=\mathcal C,
 \qquad Q(t,a,dv)=m(t,a)(v-u(t,a))\pi_{t,a}(dv).
 \tag{3.1}

$$

Here $\mathcal C$ is the original collision source expressed in these coordinates. In particular,

$$

 \int Q(dv)=0,
 \qquad \left|\int\phi(v)Q(dv)\right|
       \le \operatorname{Lip}(\phi)\,m\mathcal V.
 \tag{3.2}

$$

The second assertion follows by subtracting $\phi(u)$ inside the integral. Meanwhile the physical interaction budget becomes

$$

 \int m^2\mathcal V\,dx\,dt
             =\int m\mathcal V\,da\,dt\le C_I.
 \tag{3.3}

$$

For $1\le\sigma<2$, choose an even smooth cutoff $\psi$, equal to one on $[-1,1]$ and zero outside $(-2,2)$, and set

$$

 P_N(z)=\sum_{j=0}^{N-1}r_j^\sigma\psi(z/r_j),
 \qquad r_j=r_0 4^{-j}.
 \tag{3.4}

$$

Both $\|P_N\|_\infty$ and $\operatorname{Lip}(P_N)$ are bounded independently of $N$. For the latter claim, $P_N'$ has a contribution only when $r_j\le |z|\le2r_j$; the lacunary scale intervals are disjoint, and $r_j^{\sigma-1}\le r_0^{\sigma-1}$. This uniform Lipschitz assertion fails when $\sigma<1$.

Mollify $\pi$ and $Q$ in the rank variable at a fixed radius $\epsilon$. Choose $\chi\in C_c^1((0,1))$, $\chi\ge0$, and take $\epsilon$ smaller than the distance of its support from the rank endpoints. Define

$$

 I_{N,\epsilon}(t)=\int\chi(a)
       \iint P_N(v-w)\,\pi_\epsilon(t,a,dv)
                            \pi_\epsilon(t,a,dw)\,da.

$$

Using (3.1), its transport contribution is exactly

$$

 2\int\partial_a\!\left[\chi(a)
             (P_N*\pi_\epsilon)(a,v)\right]
                    Q_\epsilon(a,dv)\,da.
 \tag{3.5}

$$

Expand the convolution defining $Q_\epsilon$. For each source rank $b$, subtract the value of the bracket at $v=u(t,b)$. The centering in (3.2) makes this subtraction exact. The uniform velocity Lipschitz bound and the rank mollifier derivative bound then give

$$

 |(I_{N,\epsilon}')_{\rm transport}|
 \le C\left(\|\chi'\|_\infty+
                   \epsilon^{-1}\|\chi\|_\infty\right)
                          \int m\mathcal V\,da.
 \tag{3.6}

$$

This estimate is uniform in the number of velocity scales and contains no inverse *physical spatial* smoothing radius. Its time integral is paid by (3.3).

For a smooth conservative law with jumps restricted to a fixed radius, with both stable bounds on all smaller radii, the LCC exact collision calculation applies to the positively mixed source at each rank. Taking $r_0$ small enough that its test annuli remain retained gives

$$

 \int\chi(a)\,\mathbb E_{\pi_\epsilon\otimes\pi_\epsilon}
  \min\{N,\log_4^+(r_0/|V-W|)\}\,da\,dt
 \le C(1+T)+C_\chi\epsilon^{-1}C_I.
 \tag{3.7}

$$

The endpoints are bounded by $\|P_N\|_\infty\|\chi\|_1$. Positive mixing of the original source coefficients preserves their stable bounds, so the collision estimate does not differentiate coefficients.

For the original full-tail process, one cannot simply assume finite second moments. The free-flight completion in CCR supplies those moments after a first-large-jump stop, but ellipticity then holds only on live histories. The corresponding version of (3.7) has a live-history weight in the pair production. Dropping that weight would be an error. No rough-law limiting statement for the mass-coordinate identity is claimed here.

### Why this does not prove projected occupation

The right side of (3.7) still diverges as the rank radius $\epsilon$ tends to zero. Keeping $\epsilon$ fixed mixes different spatial fibers. A highly fragmented small projected set can carry mass distributed through arbitrarily many separate rank intervals, each much smaller than $\epsilon$. Its raw low conditional variance is then not detected by the rank-smoothed posterior. Neither (3.6) nor (3.7) bounds that lost information.

This is the same substantive difficulty exposed by the saved quantile-face calculations: equal rank masses remove a normalization derivative, but they do not remove the changing posterior current. The present calculation is an auxiliary estimate, not an all-order theorem or even a completed proof for $\sigma\ge1$.

## 4. Other routes checked and rejected as closures

The small-jump diffusion note `fixed_order_small_jump_diffusion_occupation_20261027a.md`, read at commit `7cd74da36fe321e7f4a7e74a38eaea4fa5c7f8a5`, proves a bounded-Lipschitz approximation to a family of local diffusion occupations. Its transfer estimate has the form

$$

 \nu_\epsilon(B)\le C|B^\eta|^{1-1/p}
                    +(1+\eta^{-1})\kappa(\epsilon).

$$

It does not control $|B|$ for arbitrary fragmented sets. Suppressing the omitted larger jumps costs $\exp(-C\epsilon^{-2})$. Taking a diffusion limit therefore cannot be declared to give the required uniform all-set estimate.

Reserving a real finite-annulus reset creates a diffuse receiving velocity law. Its free continuation has a spatial density at positive age. The actual residual dynamics can refocus, however, and replacing that continuation by free flight changes the law. The exact original-law cone-emission construction gives one-way domination of emitted occupation by parent occupation; positive masses of two dominated measures need not overlap.

Finally, positive posterior coefficient charges cannot substitute for a signed projected entropy cancellation. `actual_law_spatial_label_charge_20261025c.md`, blob `58587d22cb9c91297c44ec3d9c8caf06df95d489`, gives actual uniformly bounded laws with bounded spatial entropy but a positive spatial-edge charge growing linearly with the number of shells. This rules out that absolute-value estimate, while leaving a genuinely signed cancellation open.

## 5. Precise unresolved theorem

A sufficient full-class result would control the contribution of concentrating low-variance fibers in (2.1), with no regularity assumption on the measurable center $u(t,x)$. Alternatively, the newer same-clock reduction asks for a positive common component of two actual projected occupation laws from fixed separated positions and one common initial velocity density. The compact-limit form investigated in `work/breakthrough_mixing.md` reduces this further to excluding exact spatial separation in an admissible limiting pair.

No calculation in this note proves either assertion. The central unpaid object is the evolution of a spatially selected conditional velocity distribution: physical transport changes its membership, while the jump generator creates variance inside it. A valid breakthrough must estimate their signed interaction without replacing the actual continuation, discarding a source trace, or imposing a uniform bound on the number of radial fields.
