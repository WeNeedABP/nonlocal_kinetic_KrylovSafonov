# Back-smoothed spatial posteriors also have a paid logarithmic terminal error

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary Bayes identity and original-law entropy bridge;
independent audit requested. Abbreviation: PLT. No signed-defect upper bound
or unrestricted Holder conclusion is claimed.

This is a posterior-specific addition to CPT. It uses the SAME weighted
alive population and the true copy posterior. A generic bounded predictor
with a small absolute error does not satisfy the logarithmic estimate below.

## PLT1. One actual weighted population and one genuine noisy experiment

Fix a deterministic physical time t. Let mu be the positive raw population

    dmu(I,X,V)=H_t w(V_t)W_eta(t)dP,
    w(v)=(1+|v|^2)^(-1),

used in EBC/CPT, or any finite positive measure of the same hidden variables.
Write `M=mu(all)`. No normalization is needed. If M=0 every assertion about
mu is empty. The copy is a probability density g_ell, independent of the
hidden variables. Put

\[
 p_i(y)=\int 1_{\{I=i\}}g_\ell(y-X)d\mu,
 \quad p=p_0+p_1,\quad b=p_1/p,
 \quad R=\int p\,b(1-b)dy.
                                                               \tag{PLT1}
\]

At zero density put b=0. Use precisely the back-smoothed predictor

\[
                   F(x)=\int g_\ell(y-x)b(y)dy.       \tag{PLT2}
\]

For `i in {0,1}` let

\[
       \operatorname{CE}(i,z)=-i\log z-(1-i)\log(1-z),
                                                               \tag{PLT3}
\]

with the usual nonnegative extended-value convention at endpoints.

## PLT2. Exact Bayes log loss and the back-smoothing inequality

For each fixed hidden `(I,X,V)`, convexity of `CE(I,.)` and Jensen in the
independent copy give

\[
 \operatorname{CE}(I,F(X))
       \le\int g_\ell(y-X)\operatorname{CE}(I,b(y))dy.
                                                               \tag{PLT4}
\]

Tonelli and the ACTUAL Bayes identity in PLT1 now yield

\[
\begin{split}
 \int\operatorname{CE}(I,F(X))d\mu
 &\le\int[p_1(y)(-\log b(y))+p_0(y)(-\log(1-b(y)))]dy\\
 &=\int p(y)H(b(y))dy,
 \quad H(z)=-z\log z-(1-z)\log(1-z).                 \tag{PLT5}
\end{split}
\]

The final equality includes the zero-density convention; it is not an
unconditional assertion that I is a function of X. The posterior is
computed from this same mu, including its stop, mixture weight, and original
hidden futures.

For `q=z(1-z)`, symmetry permits `z<=1/2`, where `z<=2q` and
`H(z)<=z log(e/z)<=2q log(e/q)`. Concavity of `q log(e/q)` gives

\[
 \boxed{\quad
 \int\operatorname{CE}(I,F(X))d\mu
                   \le 2R\log(eM/R).
 \quad}                                                        \tag{PLT6}
\]

The right side is interpreted as zero at R=0. In addition to CPT's exact
absolute error `2R`, this is a genuine entropy calibration of its particular
back-smoothed readout. No lower density bound or inverse posterior is used.

## PLT3. Conservative-law conversion retains true deaths

In the original alive population, velocity is bounded by a fixed `R_*` and
the positive mixture satisfies `W_eta>=1-eta`, `eta<=1/2`. Thus the alive
weight is at least `b_*=(1-eta)/(1+R_*^2)>0`.

For `delta in (0,1/4)`, use the regularized cross entropy from CEP,

\[
 \Phi_\delta(i,z)
 =-i\log{z+\delta\over1+2\delta}
     -(1-i)\log{1-z+\delta\over1+2\delta}.
\]

Pointwise, `Phi_delta(i,z)<=CE(i,z)+2delta`, and its maximum on
`{0,1}x[0,1]` is at most `C log(e/delta)`. Convert only the first term on
the ALIVE set using the weight lower bound, then add the uniform `2delta`
error under the ordinary law. The result is

\[
 \boxed{\quad
 E\Phi_\delta(I,F(X_t))
  \le {2\over b_*}R(t,\ell)\log(eM(t)/R(t,\ell))
         +2\delta+C p_d(t)\log(e/\delta),
 \quad}                                                        \tag{PLT7}
\]

where `p_d(t)=P(tau_stop<=t)` is the genuine conservative dead probability.
The last term is logarithmic, not `p_d/delta`. No dead path is resurrected
or assigned a favorable endpoint. The uniform `2delta` term also incurs
NO factor `b_*^{-1}`.

Because CEP's potential is affine in its first variable and
`|Phi_c|<=C log(e/delta)`, MRP's original fidelity gives

\[
 E\Phi_\delta(c_t,F(X_t))
  \le {2\over b_*}R\log(eM/R)+2\delta
       +C(p_d+\alpha)\log(e/\delta).                \tag{PLT8}
\]

This is the terminal boundary needed by the nonlinear pair potential.
It is stronger than deriving log loss solely from CPT's absolute error,
which would insert the much larger reciprocal-regularization cost.

## PLT4. A legal spatial terminal test in the cross-entropy ledger

Choose a deterministic terminal `tau in J=[t_*,T]` by CPT's common risk
selection, also requiring a bounded total mass at that time. This is legal
without presuming a pointwise mass bound for an age-weighted population:
EBC gives `integral_J M(t)dt<=T`, and its risk bound is
`integral_J R(t,ell)dt<=r_alpha`. The two conditions

    R(tau,ell)<=4 r_alpha/|J|,    M(tau)<=4T/|J|

hold simultaneously on a set of times of measure at least `|J|/2`, by
Markov's inequality. Select one such deterministic tau and put
`F=F_(tau,ell)`. Its global kinetic alpha modulus is
structural whenever `alpha log(1/ell)<=c_*`; this is CPT3, independent
of the fine structure of the posterior or of the original law. Let
`u=P^a_(.,tau)F` under the fixed isotropic additive reference and
`G=(L_k-L_a)u` along the ORIGINAL law. The actual terminal value of u is
now `F(X_tau)`, rather than c_tau.

The exact chain rule CEP10 still holds, with terminal term
`E Phi_delta(c_tau,F(X_tau))`. CPT1 extends ERC's mixed receiving
estimate to this terminal test. Consequently

\[
\begin{split}
 &\left|-E\int_0^\tau\Phi_u(c,u)G_tdt
          -E\Phi_\delta(I,u_0)-\mathcal H_\delta^u\right|\\
 &\qquad\le C\left\{
       b_*^{-1}R(\tau,\ell)\log(eM(\tau)/R(\tau,\ell))
       +\delta+(p_d+\alpha)\log(e/\delta)
       +{\kappa_\alpha\over\delta}\right\},
 \quad\kappa_\alpha=(\alpha\log(e/\alpha))^{(2-\sigma)/4}.
\end{split}                                                    \tag{PLT9}
\]

The nonnegative heat is the same actual receiving Bregman integral as in
CEP8, now for this spatial terminal continuation. It remains present with
the positive sign on the right of the exact identity.

The spatial additive endpoint laws have a common component of structural
mass `m_*>0`, uniformly for tau in the fixed buffered interval. Therefore
the initial term obeys the SAME lower bound

\[
              E\Phi_\delta(I,u_0)\ge {m_*\over2(1+2\delta)}.
                                                               \tag{PLT10}
\]

For a quantitative fixed-stop use, choose delta as a sufficiently small
fixed number, then choose the genuine stop so `p_d log(e/delta)` is small,
and finally decrease alpha. The posterior risk term tends to zero for
that fixed stop, as do the original source and mixed terms. This retains
a strict positive initial overlap gap in PLT9. It does not assert an
alpha-uniform estimate while the stop radius is being changed.

A qualitative zero-error diagonal is also legal: choose fixed stops
with `p_d,n ->0`, choose `delta_n ->0` so
`p_d,n log(e/delta_n)->0`, and only then choose alpha_n small enough
to pay the fixed-stop trace constant, `alpha_n log(e/delta_n)`, and
`kappa_(alpha_n)/delta_n`. For example one can require separately that
each is below `1/n`. The copy floor can retain a uniform modulus constant
by imposing the same bounded value of `alpha_n log(1/ell_n)`.
This is an iterated selection of one admissible family, not a claim of
an explicit growing-radius rate supplied by BAT.

## PLT5. Remaining obligation

PLT replaces a generic terminal calibration by the exact Bayes log-loss
budget and thereby permits a spatial-only terminal test in CEP without
paying inverse posterior probabilities or a reciprocal death penalty.
The resulting signed entropy-weighted coefficient correlation is still
uncontrolled from above. The initial additive overlap and the nonnegative
receiving heat have not disappeared. Neither the hidden-phase projected
row nor the changing-shear amplitude debit is made common by this argument.

Sources: CPT `defect_copy_posterior_terminal_test_bridge.md`, frozen
`88679e363b14bef4727aff52625aac92f1186ae0`; CEP
`defect_cross_entropy_pair_potential_ledger.md`, frozen
`6cdc1da696c7e1255299dbc16a53c3d732803227`; ERC, EBC, BAT, and MRP as
identified there. The Bayes/Jensen logarithmic bridge PLT4--10 is derived
above for the same actual population.
