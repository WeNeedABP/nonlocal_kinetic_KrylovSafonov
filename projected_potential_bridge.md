# Projected occupation through a fixed velocity potential

**Status: new self-checked reductions, 2026-10-24; no absorption theorem.** These statements retain arbitrary radial dependence. They explain precisely why the positive compact potential in NP3 could control the target's projected occupation without contradicting the known failure of full joint forward integrability. The scope is d=1 and `1<sigma<2`; `beta=2-sigma` and the probability kernel `j_beta` are those of the independently checked NP2.

## PP1 — Absolute continuity after fixed velocity smoothing is exactly projected absolute continuity

Let mu be any finite nonnegative measure on a base space Y times real velocity, and let m be its projection to Y. Disintegrate

\[
 \mu(dy,du)=m(dy)\pi_y(du),
 \qquad g=J\mu=m(dy)q_y(v)dv,
 \qquad q_y=j_\beta*\pi_y.
\]

Each q_y is a probability density. Therefore g is absolutely continuous with respect to product Lebesgue measure if and only if m is absolutely continuous on Y. In the forward kinetic application Y=(t,x). This says nothing about absolute continuity of mu in velocity.

For any measurable velocity set U and projected base set B, compact support and unit mass of j_beta give

\[
 \mu(B\times U)
 \leq g\bigl(B\times(U+[-1,1])\bigr).
 \tag{PP1.1}
\]

Indeed a velocity u in U sends its entire independent convolution increment into `U+[-1,1]`; contributions from other u are nonnegative. Thus uniform joint integrability of g on fixed enlarged velocity strips is sufficient for the original stopped projected occupation modulus.

## PP2 — A quantitative entropy comparison

Put `Psi(r)=(1+r)log(1+r)`. The constant

\[
 C_\beta=\int j_\beta(v)\log(1+j_\beta(v))\,dv
\]

is finite for every beta>0: near zero `j_beta(v)<=C_beta' |v|^(beta-1)`, whose logarithm-weighted integral is finite, and the kernel is compactly supported. Jensen for the convex function `r log(1+r)` gives, uniformly over every conditional prior pi_y,

\[
 \int q_y\log(1+q_y)\leq C_\beta.
 \tag{PP2.1}
\]

Suppose m has density m(y). Since

\[
 \Psi(mq)\leq mq[1+\log(1+mq)]
 \leq mq[1+\log(1+m)+\log(1+q)],
\]

integration in v gives

\[
 \int\Psi(g(y,v))dv
 \leq\Psi(m(y))+(1+C_\beta)m(y).
 \tag{PP2.2}
\]

If mu is supported in a bounded velocity interval U, let `V=|U+[-1,1]|`. Jensen on that interval gives

\[
 \int\Psi(g(y,v))dv\geq V\Psi(m(y)/V).
\]

Using `Psi(m)<=m+m log(1+m)` and
`1+m<=max(1,V)(1+m/V)` yields the reverse estimate

\[
 \Psi(m(y))\leq\int\Psi(g(y,v))dv
       +[1+\log\max(1,V)]m(y).
 \tag{PP2.3}
\]

Thus, for a velocity-supported stopped law, the full joint entropy of g and the projected entropy of m differ by controlled mass errors. Uniform entropy of g is not a disguised assertion of the false full joint entropy estimate for mu. An x-independent law with highly concentrated velocity density may still have completely controlled g entropy.

## PP3 — Exact scalar stable equation for the stopped potential, with bounded measure source

Use any of the explicit finite-cutoff processes from CB7a, with arbitrary even radial coefficient in the target ellipticity class, started at a deterministic point strictly inside the comparison box. Stop at tau equal to its first exit from the fixed bounded kinetic box or the fixed horizon T, whichever comes first. Right continuity of velocity and continuity of position give tau>0 almost surely. Let mu_t be its killed law `E[1_(t<tau) delta_(X_t,V_t)]`, extended by zero outside the box and for t>=T. Its total mass is at most one, its pre-exit velocities lie in a fixed interval U, and the stopped jump formula gives on full phase space

\[
 T\mu=L_k^*\mu-\eta_{\rm exit}.
 \tag{PP3.1}
\]

Here eta_exit is the joint measure of the full stopping time tau and state at tau, with mass at most one. It includes velocity overshoots, continuous boundary exits, and the atom at t=T contributed by paths surviving to the deterministic horizon. Thus PP3.1 is the distributional identity on t>0 with the killed law extended by zero after T; its initial trace is the original point mass. This identity follows by subtracting the exit-state term from the usual stopped Dynkin identity; no boundary trace density is assumed.

Apply NP3 to the positive small-jump potential. With `g=J mu` and its exact posterior flux F, there is a measurable scalar `lambda<=a<=Lambda` such that

\[
 Tg=A_<(ag)+\partial_xF+JG_>-J\eta_{\rm exit},
 \qquad G_>=L_{k,>}^*\mu.
\]

Write `A_0=A_<+A_>` for the full isotropic stable generator, and move the bounded-intensity isotropic large-jump term to the source. This gives the exact full scalar-stable equation

\[
 \boxed{\quad Tg=A_0(ag)+\partial_xF+\mathcal S,\quad}
 \qquad
 \mathcal S=JG_>-A_>(ag)-J\eta_{\rm exit}.
 \tag{PP3.2}
\]

For a horizon T,

\[
 \|\mathcal S\|_{\rm TV([0,T]\times\mathbb R^2)}
 \leq 1+8\Lambda T/\sigma.
 \tag{PP3.3}
\]

Indeed the stable large-jump rate is `2/sigma`; gain and loss give total variation at most `4Lambda/sigma` per unit time for each of G_> and A_>(ag). The mass of ag is at most Lambda, J contracts total variation, and the exit measure contributes at most one. All constants are independent of the microscopic cutoff and radial complexity. The initial potential g_0 is a probability velocity convolution of the original initial point mass; its spatial marginal may be atomic, which the scalar entropy method already allows at initial time.

The exact posterior bound remains

\[
 \int\frac{|SF_t|^2}{Sg_t}\leq\frac{\beta}{6(2+\beta)}
\]

for every probability smoothing S, since the killed law has mass at most one. The compact support of J also gives `supp_v g_t subset U+[-1,1]`. Consequently PP2 applies directly to the projected killed occupation. No rough process existence is needed: all statements apply to the explicitly constructed cutoff laws required in the conditional Holder bridge.

## PP4 — What the all-convex velocity tests preserve

For every velocity test phi for which the expressions are finite, Fubini gives

\[
 \int\phi(v)g(dv)=\int(J\phi)(u)\mu(du),
\]

and, using the exact posterior flux rather than a bound on it,

\[
 \int\phi(v)[v g(dv)-F(dv)]
 =\int u(J\phi)(u)\mu(du).
 \tag{PP4.1}
\]

Convolution by J preserves convexity. Thus all convex velocity identities for g have an exactly identified transport flux and can be read as the original identities tested against J phi. In particular, with `m_2=int y^2 j_beta(y)dy`,

\[
 \int v^2g=\int u^2\mu+m_2\int\mu,
 \qquad \int F=0,
 \qquad \int vF=m_2\int\mu.
 \tag{PP4.2}
\]

The extra velocity variance introduced by smoothing is canceled exactly in the momentum transport flux. It cannot be counted as a new positive pressure without F. These identities retain, rather than discard, the specific structure needed by the proposed route.

## PP5 — Exact conditional entropy rectangle with a signed flux integral

Use the full scalar equation (PP3.2), and let S_h be the triangular probability smoothing from the scalar entropy proof, with its fixed coefficient c=lambda/2. Write

\[
 p_h=S_hg,\qquad F_h=S_hF,\qquad
 q_h=\frac{S_h[(a-c)g]}{p_h}.
\]

At times when the subprobability g vanishes, set q_h to any admissible constant. The same commutator as SE9 gives

\[
 Tp_h=A_0(q_hp_h)+M_hp_h+\partial_xF_h+S_h\mathcal S.
\]

The coefficient energy is the scalar one, so its auxiliary-time integral is bounded by the range of one posterior variance. Probability mass one is not needed: mass at most one gives the same upper bound, with lower variance bound zero. Thus that part contributes a structural constant times T.

The finite signed measure source is also controlled. For every h>0,

\[
 \|p_h(t)\|_\infty\leq C h^{-N},\qquad
 \sup_{0\leq r\leq C h^{-N}}|\Psi'(r)|
 \leq C(1+|\log h|),
 \qquad N=1+2/\sigma.
\]

Convolution contracts total variation, so the absolute source cost integrated in h is at most

\[
 C\int_0^1(1+|\log h|)dh\,\|\mathcal S\|_{\rm TV}
 \leq C\|\mathcal S\|_{\rm TV}.
 \tag{PP5.1}
\]

If the source has atoms in physical time, this argument uses the L1 bounded-variation chain rule along kinetic characteristics: on the displayed bounded density range the entropy functional has the stated Lipschitz constant, so each source jump is bounded by that constant times its L1 jump mass. No unjustified evaluation of a representative of p_h at a source atom is needed. The absolutely continuous diffusion and smoothed flux terms have the same characteristic chain rule as in SE1. The spatial flux is smooth and L1 for fixed h, since F has finite total variation and S_h has integrable derivatives.

The only term not paid by the scalar proof and PP5.1 is the **signed** physical-time/auxiliary-time integral

\[
 \mathcal I_\varepsilon
 :=-\int_0^T\int_\varepsilon^1\int
       F_h\,\partial_x\log(1+p_h)\,dx\,dv\,dh\,dt.
 \tag{PP5.2}
\]

The exact scalar entropy rectangle, dropping its nonnegative terminal entropy, yields

\[
 \int_0^T\mathscr H(p_\varepsilon(t))dt
 \leq C(1+T+\|\mathcal S\|_{\rm TV})
       +\mathcal I_\varepsilon.
 \tag{PP5.3}
\]

Here `H(p)=int Psi(p)`; the initial smoothing entropy has the integrable logarithmic bound even for a point-mass spatial start. Constants depend only on the stated parameters. Every fixed epsilon>0 makes the displayed flux integral finite by the kernel derivative bounds and bounded total mass of F.

Consequently it would be sufficient to prove, uniformly over the actual killed cutoff laws and every epsilon in (0,1), either a structural upper bound on I_epsilon or the more flexible absorption

\[
 \mathcal I_\varepsilon
 \leq\vartheta\int_0^T\mathscr H(p_\varepsilon(t))dt+C,
 \qquad 0\leq\vartheta<1.
 \tag{PP5.4}
\]

This is a conditional criterion, not a bound proved here. It allows cancellations in physical time, auxiliary time and phase space; an absolute pointwise-prior bound is not required. If it holds, PP5.3 and lower semicontinuity give uniform joint entropy for g. PP1–PP3 then give cutoff-uniform projected occupation for the original law and the existing conditional Holder conclusion in d=1 and this sigma range. The microscopic cutoff and the initial point must not enter the constants.

## Remaining analytic step

PP3 reduces the full radial problem in this one-dimensional range to a scalar stable adjoint equation with uniformly bounded finite-measure source and the specific posterior flux F. PP1–PP2 show that uniform joint entropy for this g would give the required cutoff-uniform projected occupation and hence the already checked conditional Holder conclusion. PP5 isolates the exact remaining signed integrated estimate; the scalar coefficient energy and finite-measure source are already controlled. Neither fixed velocity smoothing nor this conditional criterion asserts the false full-joint entropy estimate for mu. No bound of the form PP5.4 is proved here.
