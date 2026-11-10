# The ordinary/recent mixture pays a native copied source without exponential seed loss

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **OMI**. Status: auxiliary native interface; audit requested.

The ordinary/recent mixture itself and its finite phase source are already
BCM's construction. The original version combined NLI's logarithmic trace
with count moments. This revision uses CWF's independently audited LINEAR
count-weighted fidelity, which makes the mixture's own logarithmic trace
uniform in source age. It sharpens the copied source/refit and colored-flux
bounds, and records NCJ's actual underlying-field package. The common
spatial transport current remains unestimated.

## 1. The inherited mixture, on the exact natural Doob law

Fix NLI's natural Doob law on `[0,T]`, with immutable bit, all observed
birth coordinates, fixed constant reset rate `a>0` and receiver `eta`.
Write `mu_i(t)` for its phase populations and `m_i=pi_x mu_i`. For
`0<h<=1/2`, use the actual seeded source weight and descendants

\[
 L_h(t)=e^{-t/h}+(ah)^{-1}\sum_{0<S\le t}e^{-(t-S)/h},
 \qquad \nu_{h,i}(t)=E[L_h(t)1_{\{I=i\}}\delta_{Z_t}].
 \tag{OMI1}
\]

Let `n_h=pi_x nu_h`. Introduce exactly the BCM mixture, now on this
specified natural Doob law:

\[
 \Xi_{h,i}=(1-h)\mu_i+h\nu_{h,i},\qquad
 \xi_{h,i}=(1-h)m_i+h n_{h,i},\qquad
 W_h=1-h+hL_h.
 \tag{OMI2}
\]

Thus `Xi_h>= (1-h)mu` componentwise, and

\[
 W_h(t)\le1+N_T/a,\quad E W_h=1,\quad
 E(W_h-1)^2={h\over2a}(1-e^{-2t/h}).
 \tag{OMI3}
\]

All fixed moments of `sup_(t<=T) W_h(t)` are bounded independently
of `h`, by the Poisson count moments. No independence of that count
from the state or tag is asserted. The tagged total masses and initial
phase law are unchanged. This is a weighted population on the same
paths, not a claim that `W_h` is a path martingale.

Write `A` for the full natural generator, including its genuine reset.
SRC's product-rule identity gives the exact PHASE source

\[
 (\partial_t-A^*)\Xi_h=m_t\otimes\eta-\nu_h.
 \tag{OMI4}
\]

Its two nonnegative source components each have time mass at most `T`,
independently of `h`. In particular the death component is retained;
its small cohort mass is not a reason to discard it. Position is
unchanged at a genuine reset, so spatial projection yields

\[
 \partial_t\xi_{h,i}+\operatorname{div}\mathcal G_{h,i}
       =m_i-n_{h,i}={m_i-\xi_{h,i}\over h},
 \qquad \mathcal G_{h,i}=\int v\,\Xi_{h,i}(dv).
 \tag{OMI5}
\]

These are BCM1--6's algebra. Bounded source marks and original evenness
were used by BCM for its further current-transfer estimates; they are
not required for OMI1--5's count/product rule. Here the actual natural
receiver is unbounded and the natural row is not increment-even, so
BCM's additional focal comparison is not silently imported.

## 2. A mixture posterior controls both the source loss and its old-prior refit

Use one common independent spatial-only observation `K_rho`, revealing
the original time/birth coordinates. Put

\[
 p_i=K_\rho m_i,\qquad q_i=K_\rho n_{h,i},\qquad
 P_i=(1-h)p_i+h q_i,
 \qquad u={p_1\over p},\quad b={q_1\over q},\quad U={P_1\over P}.
 \tag{OMI6}
\]

The same formulas also hold for any common observation with a specified
base comparison-estimator loss. All measures are finite; the ordinary
zero-mass convention is understood. Since each weighted descendant is
absolutely continuous with respect to the corresponding actual law,
versions of `u` chosen under `p` are valid under `q` too.

For any estimator `v`, write
`L_v(q)=sum_i integral (i-v)^2 dq_i`. Pointwise, `U` lies between
`u` and `b`, so

\[
 \mathcal L_U(q)\le\mathcal L_u(q).
 \tag{OMI7}
\]

The old-prior refit `F_h=integral p|U-u|^2` has the exact bound

\[
 \begin{split}
 F_h
 &=\int p\left({h q\over(1-h)p+h q}\right)^2|b-u|^2\\
 &\le {h\over1-h}\int q|b-u|^2
 \le {h\over1-h}\mathcal L_u(q).
 \end{split}
 \tag{OMI8}
\]

Indeed `p/P<=1/(1-h)` and `hq/P<=1`. In particular the complete
inverse-age refit is paid without `exp(T/h)`.

The copied spatial source from OMI5 is `p-q=(p-P)/h`. Its exact
Brier directional derivative at `P` is

\[
 \mathcal S_h^\rho
 =\mathcal L_U(p)-\mathcal L_U(q)
 ={r(p)-r(P)+F_h\over h}.
 \tag{OMI9}
\]

Least squares gives `L_U(p)=r(p)+F_h`. Hence OMI7--8, with
`h<=1/2`, imply

\[
 |\mathcal S_h^\rho|+{F_h\over h}
 \le C\{r(p)+\mathcal L_u(q)\}.
 \tag{OMI10}
\]

This uses the actual positive and negative source in one identity.
Neither source sign is discarded or charged a second time.

## 3. The native copied bound and a single-logarithm source age

Let `J` be a fixed observation interval. NLI/SCF supply on the SAME
natural law

\[
 \int_J r(K_\rho m(t))dt\le {C\over z},\qquad
 \rho=e^{-z},\quad z\ge z_0,\quad \alpha z\le1+\sigma.
 \tag{OMI11}
\]

Attach that independent copy to the original path, and use its own
posterior `u` as comparison estimator. The squared loss is bounded
by one. Since `E L_h^2<=C/h`, Cauchy--Schwarz on the joint
path/time/observation space gives

\[
 \int_J\mathcal L_u(q(t))dt
 \le C h^{-1/2}\left[\int_J r(p(t))dt\right]^{1/2}
 \le C h^{-1/2}z^{-1/2}.
 \tag{OMI12}
\]

OMI10 and OMI12 alone give the weaker estimate retained in v1,
`C[z^(-1)+h^(-1/2)z^(-1/2)]`. The new CWF premise is stronger:
on this SAME natural law,

\[
 E^g\int_0^T W_h(t)|\theta_\alpha(t,X_t)-I|dt\le C\alpha,
 \tag{OMI12a}
\]

uniformly in h, after the prescribed fixed-alpha classical/exit limit.
Its proof uses the sharp native overshoot-square bound and the actual
product count; it is not inferred from OMI3 alone. Together with the
normalized modulus, the same level-set classifier and uniform mixture
velocity moments give `integral_J r(P)<=C/z` uniformly in h.

Now use the COMPONENTWISE domination `P>=(1-h)p` directly:
`L_U(p)<=r(P)/(1-h)`, while `F_h<=L_U(p)`. The exact source identity
OMI9 therefore proves the sharper estimate

\[
 \boxed{\quad
 \int_J|\mathcal S_h^\rho|dt
       +{1\over h}\int_J F_hdt
 \le {C\over h z}.
 \quad}
 \tag{OMI13}
\]

The copied mixture risk itself now obeys

\[
 \int_J r(P(t))dt
 \le {C\over z},
 \tag{OMI14}
\]

For fixed `beta>0` and `0<gamma<1`, choose

\[
 \rho_\alpha=\alpha^\beta,\qquad
 z_\alpha=\beta\log(1/\alpha),\qquad
 h_\alpha=z_\alpha^{-\gamma}.
 \tag{OMI15}
\]

Then the source and complete refit in OMI13 are `O(z^(gamma-1))`,
which tends to zero. The fine mixture risk in OMI14 also vanishes.
This is faster source-age decay than SCF's exponential-seed certificate
permitted, but it concerns the BCM mixture, not an improved domination
estimate for the unmixed `nu_h`. CWF improves the rate within this
diagonal; the constant-mean mixture mechanism is inherited.

For the physical observation without noise, the mixture's ordinary
risk is `O(alpha)` by OMI12a. The identical domination argument gives
source and complete refit at most `C alpha/h`. Thus `h=alpha^gamma`,
`gamma<1`, pays this physical interface. A noisy polynomial-in-alpha
copy still requires its own logarithmic trace; this physical assertion
is not a copied estimate.

## 4. Uniform low velocity moments and the ordinary colored flux

Choose `1<p<m=d+sigma` and a fixed integer `k` with
`pk/(k-1)<=m`, as in NLI. OMI3 and the natural endpoint moments
then give, uniformly in `h<=1/2`,

\[
 \int_0^T\int |v|^p\,d\Xi_h(t)dt\le C.
 \tag{OMI16}
\]

The age factor in NLI7 is absent because the small mixture coefficient
has canceled the inverse age in the shot amplitude. Testing with the
same native spatial estimator and using CWF's OMI12a gives

\[
 \int_0^T r(\xi_h(t))dt\le C\alpha.
 \tag{OMI17}
\]

Let `B_h=d xi_(h,1)/d xi_h`, and let
`mathcal E_h=mathcal G_(h,1)-B_h mathcal G_h` be its ordinary
colored-flux defect. NLI's binary conditional identity and Holder,
with `theta=1-1/p`, now yield

\[
 \int_0^T\|\mathcal E_h(t)\|_{\rm TV}dt
 \le C\alpha^\theta.
 \tag{OMI18}
\]

For the fixed Student spatial copy, the corresponding ordinary
colored-flux part of its Brier current is therefore at most

\[
 C\rho^{-1}\alpha^\theta.
 \tag{OMI19}
\]

On OMI15 this tends to zero for every `0<beta<theta`.
Thus the source/refit, noisy fine face, and this specific flux score
are simultaneously paid on the exact natural law in every stable
order. This still leaves the copied conditional mean-velocity term
analogous to SCF16. A small ordinary colored-flux defect does not
bound that other term.

An additional abstract work observation is sometimes useful. If a
specified nonnegative original path work `A_T` satisfies
`E^g A_T^2<=C D`, then

\[
 E^g\int_0^T W_h(t)\,dA_t
 \le E^g[(1+N_T/a)A_T]\le C\sqrt D,
 \tag{OMI20}
\]

uniformly in `h`. Its second-moment premise must be supplied for the
exact work being used; this line does not infer it from a first moment
or from risk alone, and does not relabel a changed-generator term as
old native work.

## 5. The actual underlying field has a separate uniform native package

CWF additionally proves, uniformly in h,

\[
 E^g\int_0^{T\wedge\tau_j}
 W_h(t)[A_{W_j}+A_{f_j}+|T W_j|]dt
                         \le C\alpha+o_j(1),
 \tag{OMI21}
\]

and the count-weighted OLD clipped variation has the same bound.
NCJ's separate optional-jump calculation gives on the actual natural
law, for the original stopped clipped field `F_j`,

\[
 \begin{split}
 E^g\int_0^{T\wedge\tau_j}W_h\Gamma_{q^g}f_j\,dt
                             &\le C\alpha+o_j(1),\\
 E^g\int_0^T W_h(t-)\,d|B^{F_j,g}|_t
                             &\le C\sqrt\alpha+o_j(1).
 \end{split}
 \tag{OMI22}
\]

The second estimate includes the full additional drift
`Gamma_q(g,f_j)/g(V_t)`. NCJ retains the endpoint ground-state factor
and all large marks. Its actual new bracket is obtained by transferring
the SAME optional jump sum and compensating under `q^g`, rather than
renaming the old bracket. NCJ has its own frozen source and must carry
its independent audit in a closing application.

These are weighted estimates for the underlying actual stopped field.
They do not make `Xi_h` conservative or remove the full phase source
in OMI4. They do not assert small un-stopped work after the original
exit, and do not evaluate a native derivative at an independent copied
receiver. At fixed parameters the true-exit errors are removed in the
original fixed-alpha classical limit before the native diagonal.

## 6. Scope, inherited mechanism, and remaining obligation

The exact inherited source is BCM,
`../../2026-11-03-window/alternative_finite_clock_broad_cohort_mixture.md`,
Git blob `207d3b3f9874271190e66aa64703f9c5b06465f9`, read completely.
Its ordinary-dominated mixture, finite phase birth/death clock and
uniform pathweight bound already establish OMI1--5's mechanism.
BCM also contains further actual signed-current transfer on its own
even-row, bounded-mark scope; those hypotheses differ from the
natural law here, and that theorem is not claimed anew or extended.

The newly checked interface is OMI7--19 from the SAME-law logarithmic
trace, CWF's linear count-weighted fidelity, and the natural moment
strictly above one. Dependencies are:

- NLI, `natural_doob_linear_fidelity_and_low_moment_source_score.md`,
  frozen `ab373839124c55a376b0e9a88ee5009fe2c7dba8`, with matching
  independent audit `540c759102bbe703bbde7df1d229982b55d2d32c`.
- SRC, `seeded_constant_reset_physical_refit_and_source_cancellation.md`,
  frozen `0902b10295b966c4f4f785e91f00b5370c97144e`.
- SCF, `seeded_source_copied_refit_slow_age_and_remaining_transport.md`,
  frozen `f7a6b462c9564c8b0380d8ed564c6c55aae382d7`.
- CWF, `native_count_weighted_fold_and_uniform_mixture_fidelity.md`,
  frozen `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`, with matching
  audit `c069203ce56402fc11bf375d545d49fe03fa2772`.
- NCJ, `count_weighted_jumps_and_actual_natural_doob_field_drift.md`,
  frozen `224316496e8306991e45c30dd9b261adbc79bb2b`, for OMI22;
  independent audit requested at this revision.

The true phase source remains `m tensor eta-nu_h`, with both signs.
A ballistic observation involving velocity sees that source through
its own map; it cannot replace it by OMI9's spatial-only `p-q`.
No coarse-face contraction or whole-current sign follows from the
small source pairing. In particular the source's finite mass cannot
be converted into a positive normal subcurrent by deleting its death
component. The exact unrestricted target remains unresolved.

Version record: the original NLI-only proof, including its weaker
`h^(-1/2)z^(-1/2)` source bound and `alpha^(theta/2)` flux rate,
is preserved unchanged at
`../versions/ordinary_recent_mixture_native_copied_source_and_uniform_moments_v1.md`,
blob `51e269ea8fb6e6f7dfc7bf9e7a33836274985475`.
