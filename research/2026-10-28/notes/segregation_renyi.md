# Reweighting the binary label: Rényi affinities and an entropy-curvature obstruction

Date: 27 October 2026.

## Scope

This is a further probe of the exact binary covariance inequality in `work/segregation_analytic.md`. It proves a family of smoothed Rényi-affinity inequalities, with the nonnegative dissipation retained. It also proves a calculus obstruction to making the displayed curvature charge arbitrarily small while using an entropy controlled by the established linear posterior-variance budget.

These are auxiliary results. They do not prove spatial mixing, rule out every entropy method, or establish the unrestricted kinetic Hölder theorem. The dynamical formulas below are in the conservative weak-forward scope in which RV7's smoothed chain rule is justified. The source and boundary terms of the stopped pair must be added before applying those formulas to that pair.

We use standard forward transport after the harmless reflection that changes the reconstructed convention $dX=-Vdt$ to $dX=Vdt$. The triangular smoother then has jump directions $(-rw,w)$, as in RV7. This reflection does not change spatial distances, posterior uncertainties, or any logarithmic budget.

## 1. Retain the dissipation before reweighting

Let $\mu_t^0,\mu_t^1$ be the two conservative positive laws, each of mass at most one, using the same even kernel between $\lambda_0$ and $\Lambda$. Write

$$

 u_h=S_h\mu_t^0,\qquad v_h=S_h\mu_t^1.

$$

For every prior weight $\varepsilon>0$, set

$$

 p_{\varepsilon,h}=u_h+\varepsilon v_h,
 \quad b_{\varepsilon,h}=\frac{\varepsilon v_h}{u_h+\varepsilon v_h},
 \quad V_{\varepsilon,h}=b_{\varepsilon,h}(1-b_{\varepsilon,h}).

$$

The underlying color is still binary. No spatial purity is needed for the following posterior algebra; purity is relevant only when identifying the zero-smoothing limit of the uncertainty. The reference smoother has intensity $c_*=\lambda_0/2$, and its nonnegative generators are $M_h,B_h$, with $\nu_{B_h}\le\nu_{M_h}$.

Define the total Bayes squared-error quantity

$$

 j_\varepsilon(t,h)=\int p_{\varepsilon,h}V_{\varepsilon,h}
       =\int\frac{u_h\varepsilon v_h}{u_h+\varepsilon v_h}.

$$

The unsmoothed binary mass $\varepsilon\mu_t^1(1)$ is constant in the conservative setting. The small/large jump split proving the binary covariance inequality leaves at least $\lambda_0/4$ of the ordinary velocity Dirichlet form. Consequently

$$

 (\partial_t-\partial_h)j_\varepsilon
 \ge \mathcal D_{\varepsilon,h}
       -\frac Ch Q_{\varepsilon,h},
 \tag{1.1}

$$

where

$$

 Q_{\varepsilon,h}=\int p_{\varepsilon,h}V_{\varepsilon,h}^2,

$$

$$

 \mathcal D_{\varepsilon,h}
 =\frac{\lambda_0}{4}\mathcal F_{A_0}
            (p_{\varepsilon,h},b_{\varepsilon,h})
  +\mathcal F_{M_h-B_h}
            (p_{\varepsilon,h},b_{\varepsilon,h})\ge0.
 \tag{1.2}

$$

Here $A_0$ has the reference velocity jump measure $|w|^{-d-\sigma}dw$, and

$$

 \mathcal F_J(p,b)=\int p(z)\int|b(z+\ell)-b(z)|^2\nu_J(d\ell)\,dz.

$$

The constant $C$ is independent of $\varepsilon$. The total mass of $p_{\varepsilon,h}$ is allowed to change with $\varepsilon$; all terms scale linearly with that mass. The estimate follows from the exact binary covariance identity, rather than from treating $b_{\varepsilon,h}$ as a generic bounded label.

## 2. Exact prior integration

Fix $0<q<1$, and put

$$

 C_q=\Gamma(q)\Gamma(1-q)=\frac\pi{\sin(\pi q)},
 \qquad
 A_q(t,h)=\int u_h^{1-q}v_h^q.
 \tag{2.1}

$$

At positive numbers $u,v$, substitute $s=\varepsilon v/u$. The beta integral gives

$$

 \int_0^\infty\frac{u\varepsilon v}{u+\varepsilon v}
                   \varepsilon^{-q-1}\,d\varepsilon
       =C_q u^{1-q}v^q,
 \tag{2.2}

$$

whereas

$$

 \begin{aligned}
 &\int_0^\infty
   \frac{u^2\varepsilon^2v^2}{(u+\varepsilon v)^3}
                    \varepsilon^{-q-1}\,d\varepsilon\\
 &\qquad=u^{1-q}v^q
       \frac{\Gamma(2-q)\Gamma(1+q)}2
       =\frac{q(1-q)}2 C_q u^{1-q}v^q.
 \end{aligned}
 \tag{2.3}

$$

The formulas extend to zero densities by continuity. Tonelli therefore gives

$$

 \int_0^\infty j_\varepsilon\varepsilon^{-q-1}d\varepsilon=C_q A_q,

$$

$$

 \int_0^\infty Q_{\varepsilon,h}\varepsilon^{-q-1}d\varepsilon
           =\frac{q(1-q)}2 C_q A_q.
 \tag{2.4}

$$

Integrating (1.1) first over a finite prior interval, then passing to $(0,\infty)$, yields

$$

 \boxed{
 (\partial_t-\partial_h)A_q
     \ge \mathcal D_q
          -\frac{Cq(1-q)}{2h}A_q,}
 \tag{2.5}

$$

with

$$

 \mathcal D_q(t,h)=C_q^{-1}
      \int_0^\infty\mathcal D_{\varepsilon,h}
                         \varepsilon^{-q-1}d\varepsilon\ge0.
 \tag{2.6}

$$

These statements may be read in distributions on compact physical-time and positive-auxiliary-scale rectangles. Hölder's inequality gives $A_q\le1$, the error term is locally integrable away from $h=0$, and the nonnegative production passes by Tonelli. The smoothed fixed-prior identities provide the corresponding justification for the distributional passage.

At fixed physical time, the exact auxiliary derivative is also retained:

$$

 \partial_h A_q=C_q^{-1}\int_0^\infty
       \mathcal F_{B_h}(p_{\varepsilon,h},b_{\varepsilon,h})
                           \varepsilon^{-q-1}d\varepsilon\ge0.
 \tag{2.7}

$$

Thus (2.5) is not merely a scalar differential ansatz. It retains the actual stable Dirichlet production and the auxiliary production. What is missing is a lower bound on those productions, valid for the spatially segregated kinetic laws, that dominates the remaining charge or supplies an endpoint rate.

## 3. The small coefficient is lost when converting to Bayes overlap

Let

$$

 J=\int\frac{uv}{u+v},\qquad O=\int\min(u,v),

$$

for two densities of masses at most one. Then $O/2\le J\le O$. Split the affinity over $\{u\le v\}$ and its complement and apply Hölder separately:

$$

 A_q\le O^{1-q}+O^q
        \le (2J)^{1-q}+(2J)^q.
 \tag{3.1}

$$

Writing $m_q=\min(q,1-q)$, this gives an upper bound by a constant times $J^{m_q}$ for $J\le1$.

For example, discarding only the nonnegative production in (2.5) gives a characteristic lower estimate with exponent

$$

 \kappa_q=\frac C2q(1-q).

$$

Converting that bound back through (3.1) produces the exponent

$$

 \frac{\kappa_q}{m_q}
       =\frac C2\max(q,1-q).
 \tag{3.2}

$$

It does not tend to zero as $q\downarrow0$ or $q\uparrow1$. Therefore taking an extreme Rényi exponent does not by itself improve the terminal power mechanism to a contradiction with the established Dini bound.

## 4. The universal logarithmic budget need not control a Rényi Dini integral

The following static diagnostic keeps genuine spatial observation noise; it is not just a numerical sequence.

Fix $0<q<1$, choose $1<p\le1/q$, and define probability measures on the line by

$$

 \nu^0=\delta_0,
 \qquad
 \nu^1=\sum_{n\ge1}w_n\delta_{2^{-n}},
 \qquad w_n=c_p n^{-p-1},\quad \sum_nw_n=1.
 \tag{4.1}

$$

They are mutually singular. Every subcoupling has logarithmic cost at most

$$

 \sum_{n\ge1}w_n n\log2<\infty,
 \tag{4.2}

$$

because its first marginal is supported at zero and its second marginal is dominated by $\nu^1$. Thus the universal logarithmic hypothesis holds. Tensoring with Lebesgue time on a fixed interval gives the identical same-clock example.

Observe with the common uniform noise density on $[-r,r]$. If $r=2^{-k}$, the color-zero density is $(2r)^{-1}$ on $[-r,r]$. Every source $2^{-n}\le r/2$ contributes its full constant noise density throughout $[-r/2,r/2]$. Hence, writing $\epsilon_k=\sum_{n\ge k+1}w_n\asymp k^{-p}$,

$$

 A_q(r)\ge\frac12\epsilon_k^q\ge c k^{-pq}.
 \tag{4.3}

$$

The same bound, with a shifted index and a fixed constant, holds throughout each dyadic radius interval. Consequently

$$

 \int_0^{1/2}A_q(r)\,\frac{dr}{r}=\infty
                 \quad\text{when }pq\le1.
 \tag{4.4}

$$

By contrast, the Bayes uncertainty has a finite Dini integral by the short-displacement coupling theorem, applied to this compact observation noise and (4.2).

This example uses atoms and is not an admissible kinetic occupation counterexample. Its exact role is to rule out deducing Rényi Dini control from the universal log budget and the auxiliary spatial-noise properties alone. Additional kinetic dynamics would have to enter that deduction.

## 5. A calculus obstruction for entropies controlled by the linear uncertainty

### Lemma 5.1. A nonzero curvature-charge threshold

Let $F\in C^2((0,1))$ be positive. Write $V(b)=b(1-b)$. Assume

$$

 \frac{F(b)}{\sqrt{V(b)}}\longrightarrow0
       \quad\text{as }b\downarrow0\text{ and as }b\uparrow1.
 \tag{5.1}

$$

Then

$$

 \boxed{
 \sup_{0<b<1}\frac{-V(b)^2F''(b)}{F(b)}\ge\frac14.}
 \tag{5.2}

$$

In particular the hypothesis holds when $F(b)=O(V(b))$ at both endpoints, as for an entropy comparable to the established linear uncertainty. Concavity is not needed for the calculus lemma; for a concave entropy the numerator is the nonnegative curvature charge relevant to the proposed estimate.

**Proof.** Put

$$

 x=\log\frac b{1-b},\qquad
 G(x)=\frac{F(b(x))}{\sqrt{V(b(x))}}.

$$

Then $db/dx=V$. Direct differentiation, using
$(1-2b)^2+4V=1$, gives

$$

 V(b)^2F''(b)=\sqrt{V(b)}\left[G''(x)-\frac14G(x)\right].
 \tag{5.3}

$$

The positive continuous function $G$ tends to zero at both infinities by (5.1). It therefore attains a positive global maximum at some finite $x_*$: choose a point where it is positive, exclude sufficiently distant tails where it is less than half that value, and maximize on the remaining compact interval. At this interior maximum $G''(x_*)\le0$. Dividing (5.3) by $F=\sqrt V G$ proves (5.2). $\square$

The lemma says specifically that a proposed pointwise bound

$$

 -F''(b)V(b)^2\le\delta F(b)

$$

cannot hold with $\delta<1/4$ throughout $(0,1)$ for that endpoint class. It does not prohibit a signed cancellation, a time-integrated estimate, another functional, or a different way to pay the coefficient error.

For comparison, $F=\sqrt V$ has the displayed curvature ratio exactly $1/4$, but does not satisfy the vanishing condition (5.1). Powers $V^a$ with $a<1/2$ can have a smaller ratio, precisely by leaving the endpoint class controlled by the linear Dini budget. This is consistent with the prior-reweighting calculation, rather than a contradiction to it.

## 6. Remaining analytic issue

The retained production $\mathcal D_q$ in (2.5) is real and nonnegative. No proved lower estimate relates it to enough spatial-color uncertainty to overcome the charge for arbitrary contrast and arbitrary radial dependence. The universal logarithmic budget pays the linear binary Dini quantity, but Section 4 shows why it cannot simply be transferred to a more singular entropy.

The new affinity identities and the curvature lemma therefore narrow a precise class of attempted absorptions. They do not close the original theorem. A successful continuation must use additional signed dynamics, a new coercivity relation, or another mechanism beyond the pointwise entropy estimates analyzed here.
