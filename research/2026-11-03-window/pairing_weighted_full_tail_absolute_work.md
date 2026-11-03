# Weighted full-tail absolute physical work at the natural copy floor

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete extension of NPA; argument proposed by /root.
Abbreviation: WNA.

The deterministic weight \(w(v)=(1+|v|^2)^{-1}\) permits removal
of the velocity killing in NPA. This concerns the weighted population's
OWN spatial posterior and physical current. Its true spatial source
\(L_Kw\) and all genuine mixture/death faces remain in the information
ledger. No phase-source total variation or favorable EWR sign is
inferred from this observation.

## WNA1. Actual populations and their own observations

Let \(\mu_{\alpha,t}\) be the original sharp MRP family on a fixed
finite physical interval \([0,T]\), with immutable binary label \(I\).
Let \(Y_{\alpha,t}\ge0\) be either:

1. \(Y_{\alpha,t}=1\), or the ordinary genuine alive indicator; or
2. the exact coherent alive BCM weight
   \(Y_{\alpha,t}=1_{\{t<\tau\}}(1-\eta+\eta Z_\eta(t))\).

The process and all its original jumps are unchanged. In both cases
\(\mathbb E Y_{\alpha,t}\le1\). For case 2, the actual constant source
compensator and the seeded exponential age give
\(\mathbb E Z_\eta(t)=1\).

Define the weighted positive population
\[
   \mu_{\alpha,t}^{\,w}(dI\,dx\,dv)
     =\mathbb E[Y_{\alpha,t}w(V_t)
                         \delta_{(I,X_t,V_t)}],\qquad
             w(v)={1\over1+|v|^2}.
 \tag{WNA1}
\]
At the SAME stable spatial copy as HMI/NPA, let \(p_w,b_w,j_w,j_{1,w}\)
be its own total density, binary posterior and physical velocity fluxes.
No old unweighted posterior is substituted.

Positive-measure deletion gives \(r_w\le r_{\rm original}\) in case 1.
In case 2, NPA7 and another deletion by \(w\le1\) give
\[
 \int_0^T r_w(t,u)\,dt
    \le C_T\{[\log(1/u)]^{-1/2}+\sqrt\alpha\}+\eta T
                 \quad(0<u\le e^{-S_0}).
 \tag{WNA2}
\]
This uses only Bayes optimality and positivity. It makes no assertion
that the law under a terminal weight has the old conditional row.

## WNA2. Truncate only the current readout

Fix \(R\ge1\) and split the ACTUAL physical velocity in the current as
\[
        V=g_R(V)+h_R(V),\qquad
        g_R(V)=V1_{\{|V|\le R\}},\quad
        h_R(V)=V1_{\{|V|>R\}}.
\]
The physical population, posterior \(b_w\), and copy heat are not
altered by this algebraic split.

The proof of HMI5--9 uses the velocity only through the covariance
bound for its readout. It therefore applies to \(g_R\), which satisfies
\(|g_R|\le R\), even though the underlying population still has its
full velocity tail. With \(z_0=A^{-1}\), NPA's exact standard-copy
rescaling and WNA2 prove
\[
 \int_{1/A}^{H_0}v(z)\int_0^T\omega(t)\int
   2|\nabla b_w\cdot
      p_w\operatorname{Cov}_w(I,g_R(V)\mid X+G_z)|\,dy\,dt\,dz
             \le C_T R\varepsilon,
 \tag{WNA3}
\]
where \(0\le\omega\le1\), \(0\le v\le1\) is decreasing, and
\[
 \varepsilon=(\log A)^{-1/4}+\alpha^{1/4}
                       \quad\hbox{in case 1},
 \qquad
 \varepsilon=(\log A)^{-1/4}+\alpha^{1/4}+\sqrt\eta
                       \quad\hbox{in case 2}.
 \tag{WNA4}
\]
Only a bounded readout was introduced, not a truncated generator or
a changed future.

For the tail, the global relative copy score gives
\(|\nabla b_w|\le C/\ell_z\). Since \(|I-b_w|\le1\),
\[
 \begin{split}
 \int|p_w\operatorname{Cov}_w(I,h_R(V)\mid X+G_z)|\,dy
 &\le\mathbb E[Y_{\alpha,t}w(V_t)|V_t|1_{\{|V_t|>R\}}]\\
 &\le {1\over R}\mathbb E Y_{\alpha,t}
 \le {1\over R}.
 \end{split}
\]
Hence its full absolute physical-current cost is at most
\[
 {C_T\over R}\int_{1/A}^{H_0}\ell_z^{-1}\,dz
 \le {C_T\over R}A^{-1/\sigma}(1/A)^{-1/\sigma}
 = {C_T\over R}.
 \tag{WNA5}
\]
This is the second exact natural-floor cancellation. No ordinary
first moment, spatial cutoff, conditional moment, or tail stopping
argument is used.

## WNA3. Full-tail conclusion

Combining the two actual current pieces gives
\[
 \begin{split}
 &\int_{1/A}^{H_0}v(z)\int_0^T\omega(t)\int_{\mathbb R^d}
            2|\nabla b_w\cdot(j_{1,w}-b_wj_w)|\,dy\,dt\,dz\\
 &\hspace{35mm}\le C_T(R\varepsilon+R^{-1}).
 \end{split}
 \tag{WNA6}
\]
When \(\varepsilon\le1\), choose \(R=\varepsilon^{-1/2}\).
Therefore the weighted full-tail absolute physical current is bounded by
\[
 \boxed{\displaystyle
 C_T\bigl\{(\log A)^{-1/8}+\alpha^{1/8}\bigr\}}
 \tag{WNA7}
\]
in case 1, and by
\[
 \boxed{\displaystyle
 C_T\bigl\{(\log A)^{-1/8}+\alpha^{1/8}+\eta^{1/4}\bigr\}}
 \tag{WNA8}
\]
in case 2. The constants are independent of \(A,\alpha,\eta\) in their
stated ranges. These estimates hold in every target dimension and
order. They concern the OWN weighted posterior at each copy.

## WNA4. The actual spatial sources are finite and retained

For ordinary \(Y=1\), the weighted SPATIAL color measures satisfy
\[
 \partial_t\rho_{i,w}+\nabla_x\cdot j_{i,w}
       =s_{i,w},\qquad
 s_{i,w}(dt\,dx)
     =dt\,\mathbb E[1_{\{I=i\}}L_{K_t}w(V_t)\delta_{X_t}(dx)] .
 \tag{WNA9}
\]
Here
\[
 L_{K_t}w(v)
   ={1\over2}\int
       [w(v+\zeta)+w(v-\zeta)-2w(v)]K_t(\zeta)\,d\zeta.
\]
The genuine total row is increment-even. Since \(w\) is bounded with
bounded second derivatives,
\[
                    |L_{K_t}w(v)|\le C_{d,\sigma,\Lambda}.
 \tag{WNA10}
\]
Thus the source in WNA9 has finite variation at most \(CT\). Also
\(w(v)|v|\le1/2\), so the spatial flux is globally integrable.

For an ordinary genuine alive restriction, add its ACTUAL death:
\[
       -\mathbb E[1_{\{I=i\}}w(V_\tau)
                               \delta_{(\tau,X_\tau)}].
\]
The phase in \(w(V_\tau)\) is the true POST-death phase, including
any overshoot. It is not replaced by the departure velocity.

For the coherent killed BCM mixture, the spatial source is the sum of:

- \(dt\,\mathbb E[1_{\{I=i\}}Y_tL_{K_t}w(V_t)\delta_{X_t}]\);
- the surviving source births
  \(\nu^{-1}\mathbb E\sum_{s<\tau}
      1_{\{I=i\}}w(V_s)\delta_{(s,X_s)}\);
- the negative deterministic age source
  \(-dt\,\mathbb E[1_{\{I=i\}}1_{\{t<\tau\}}
                                  Z_\eta(t)w(V_t)\delta_{X_t}]\);
- the true death
  \(-\mathbb E[1_{\{I=i\}}W_\eta(\tau-)
                            w(V_\tau)\delta_{(\tau,X_\tau)}]\).

These are exactly the original-path product formula. A source event
that itself causes death creates no surviving newborn: its POSTbirth
is canceled by its simultaneous newborn death, leaving the displayed
PRE mixture weight at the true POST phase. Every term has finite
variation uniformly in \(\eta\): the first costs \(CT\), the next two
at most \(T\) each, and positivity of the pathwise BCM weight bounds
the total death weight by \(1+T\) in expectation.

WNA9--10 are statements about the SPATIAL marginal. They do not assert
that \(w\mu\) solves the old full PHASE Fokker--Planck equation with
a finite total-variation commutator source: a small-jump cross term
there would require its own analysis. Nor is \(w(V)\) an adapted
finite-variation path weight to which FVP automatically applies.

## WNA5. Exact information ledger, with positive heat

At each positive copy, the weighted spatial perspective identity remains
\[
 \partial_t E_w
    =\mathcal W_{{\rm phys},w}+\Phi_{b_w}(s_w),
 \qquad
 \mathcal W_{{\rm EWR},w}
    =\mathcal W_{{\rm phys},w}+\mathcal H_{z,w},
 \quad \mathcal H_{z,w}\ge0 .
\]
The source \(s_w\) is exactly WNA4. WNA7--8 do not make it small,
delete it, or replace its POST values by a convenient trace. All
physical and copied rectangle faces are retained.

The full-tail absolute estimate is thus stronger than a signed
physical endpoint bound, but it still leaves both the positive copy
heat and the genuine weight-source ledger. It supplies no favorable
absolute sign for the total original unweighted EWR current and
does not resolve the unrestricted target.

Exact sources:
NPA `pairing_natural_copy_floor_absolute_work.md`,
`0e95e985f98ccb0a85dc43c7c7c321eccefbf545`;
HMI `pairing_heat_aware_information_multiplier.md`,
`6287d13e4f54930c171fdb519805f111a9e217bc`, with REQUIRED
`pairing_heat_multiplier_weight_scope.md`,
`96fae359c688b435f451bd8a32c64140b7a6e835`;
PST `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
`3bbea01809952f61915f6758eaa86d7ff5164f93`;
RFC `pairing_randomized_fidelity_continuous_clock_transfer.md`,
`5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d`;
BCM `alternative_finite_clock_broad_cohort_mixture.md`,
`207d3b3f9874271190e66aa64703f9c5b06465f9`;
FVP `alternative_finite_variation_population_posterior_floor.md`,
`dde604b3f6f689288620290986fb1481f161f917`.
