# Full phase-time entropy after a genuine finite-information path selection

**CHW29 v1, 18 November 2026.** The HWD29 full phase-spacetime occupation entropy bound persists after an arbitrary actual finite-relative-entropy change of trajectory law, at a linear information price. The selected physical mark law may be non-even and have an unbounded likelihood tilt. Integrating its true *first* test difference over the independent oblique smoothing width before taking the entropy dual is what makes the price finite. The conclusion concerns occupation over physical time, not the raw law at an individually selected time.

## Setting and claim

Normalize one physical interval to \([0,1]\). Let \(P\) be an actual conservative kinetic law with zero continuous velocity martingale characteristic, zero symmetric drift and predictable increment-even mark row \(q_t(w)\in[\lambda,\Lambda]\) in the original filtration. Assume its initial phase has a bounded positive moment of some order \(0<\beta<\min(1,\sigma)\). Let \(Q\ll P\) on the entire history with \(I=D(Q\Vert P)<\infty\), and use the exact original phase under this change of probability. A finite initial or future tag is permitted on the original augmented filtration, with its actual entropy. Write \(\Phi(a)=a\log a-a+1\), allowing \(a=0\).

At actual \(dt\,dQ\,d\nu\) senders suppose an admissible \([\lambda,\Lambda]\) even Hilbert reference of norm product \(R\) and the signed annular discrepancies of HWD29 v2 are defined, with
\[
 B_Q=\int_0^1{\mathbb E}_Q\sum_{r_j\le1}\omega(e_j(t,Z_{t-}))\,dt
                                                               <\infty .
\]
The \(e_j\) here are the discrepancies of the **original** \(q_t\) against that same reference, before the path likelihood tilt. For predictable history-dependent labels use their genuine marked sender laws. An ambient-a.e. condition is sufficient when \(P\)'s physical time occupation avoids its exceptional set, as for HWD's original classical cutoffs. Then the raw physical occupation \(dt\,Q(Z_t\in dz)\) has a density \(\rho_Q\) with
\[
 \int_0^1\!\int\rho_Q(t,z)\log_+\rho_Q(t,z)\,dz\,dt
                                      \le C_R[1+B_Q+I].                \tag{1}
\]
The positive initial moment bound and structural parameters enter the constant. For HWD's deterministic time-integrated sender supremum one has \(B_Q\le B\) for every such selection, regardless of its future dependence. If only a \(P\)-expectation budget is known, its value is not silently reused after selecting \(Q\).

## The real changed mark and its signed first difference

The usual density-martingale jump identity, as reconstructed in FRC29/CHB29 for terminal selections, gives the \(Q\)-compensator \(\xi_t(w)q_t(w)\nu(dw)\,dt\), with
\[
 {\mathbb E}_Q\int q_t(w)\Phi(\xi_t(w))\,\nu(dw)\,dt
                                                     \le D(Q\Vert P).
                                                                         \tag{2}
\]
One proof applies the convex jump remainder of \(x\log x\) to the density martingale \(L_t=E_P[dQ/dP\mid\mathcal F_t]\). Its conditional postmark mean divided by the predictable premark density gives \(\xi\); the conditional Jensen inequality and the actual compensator yield (2). The initial and other nonnegative entropy contributions are retained in the upper total. Localization at zero pre-density is harmless on the \(Q\) histories. For a bounded smooth physical test the generator decomposes into the original paired generator plus
\[
       \int q_t(w)(\xi_t(w)-1)\,[f(Z_{t-}+(0,w))-f(Z_{t-})]
                                                  \,\nu(dw).           \tag{3}
\]
In symmetric small-mark notation the induced compensating drift is included in this true first difference. There is no replacement of the marked conditional row by an even one. There is no continuous physical covariance to produce another drift. Equations (2) and (3) can first be read on finite annuli with the indicated small-mark characteristic carried to the limit.

Let \(p_h^Q=K_h*Q(Z_t\in dz)\) for the two-oblique kernel of FRA/HWD with fixed first slope selected for \(R\). Use the independent smoothing width \(0<h\le1\), not the time to a selected endpoint. A possible low-density entropy regulator is the same positive Student \(\delta g\) as in HWD. Set \(\Psi_h=K_h^**\log(p_h^Q+\delta g)\). Its first difference satisfies, for \(u=|w|h^{-1/\sigma}\),
\[
 |\Psi_h(z+(0,w))-\Psi_h(z)|
       \le C\min\{u,1+\log_+u\}                                     \tag{4}
\]
at every sender. This is the SKR28 normalized log-Lipschitz estimate and its global polynomial translation ratio, also valid for the Student sum and preserved by the positive adjoint average.

Define \(J(r)=C\int_0^1\min\{r h^{-1/\sigma},1+\log_+(r h^{-1/\sigma})\}\,dh\), with the constant of (4). Splitting at \(h=r^\sigma\) for \(r\le1\), direct integration gives
\[
 J(r)\le C\begin{cases}
 r^\sigma,&r\le1,\ 0<\sigma<1,\\
 r(1+\log(1/r)),&r\le1,\ \sigma=1,\\
 r,&r\le1,\ 1<\sigma<2,\\
 1+\log r,&r>1 .
 \end{cases}                                                         \tag{5}
\]
In particular \(J^2\) is \(\nu\)-integrable on the unit ball for every stable order. On its exterior, the logarithmic growth makes \(e^{\theta J}-1-\theta J\) integrable for some sufficiently small fixed \(\theta>0\). It is also integrable on the unit ball by (5). The entropy Legendre inequality with either sign yields
\[
 \theta|a-1|J\le\Phi(a)+e^{\theta J}-1-\theta J,\qquad a\ge0.
\]
For the negative sign its exponential remainder is smaller. Consequently the entire extra marked entropy current, integrated in width and physical time, costs at most
\[
 \begin{split}
 \int dt\int_0^1dh\left|{\mathbb E}_Q\int
 q_t(\xi_t-1)[\Psi_h(Z_{t-}+(0,w))-\Psi_h(Z_{t-})]\,d\nu\right|
             &\le {\mathbb E}_Q\int q_t|\xi_t-1|J(|w|)\,d\nu\,dt\\
             &\le C(1+I).                                            \tag{6}
 \end{split}
\]
The width integration in (5) precedes the entropy dual. Treating (4) separately at each individual width would generally introduce an unnecessary divergent logarithmic-width clock.

## Occupation and finite-entropy limiting details

The rest of the flowed physical equation uses the bounded **original** \(q_t\) under the actual \(Q\) sender records. Its Hilbert reference term and signed annular residual are exactly HWD: the reference is positive and its fixed-time posterior auxiliary perspective has the same two-solution width identity. The physical perturbative terms in the entropy calculation now cost \(C_R(1+B_Q)+C(1+I)\) by HWD (5) and (6). Original \(P\) has the structural positive moment of its maximum by the stable characteristic maximal estimate. Thus, by the path entropy variational inequality,
\[
 {\mathbb E}_Q\log(2+\sup_{t\le1}|Z_t|)\le C(1+I).
\]
The endpoint noise has a bounded positive moment, and its convolution therefore has the same uniform-in-width log moment. The Student reference entropy controls both the negative physical entropy edges and the integrated negative part by that log moment; the initial fixed-width global density ceiling is independent of the starting measure. These leave the stated linear right side for the positive entropy.

For more detail on localization, first take a bounded path likelihood. All positive moments below the original available order are then finite under that change, without asserting a uniform positive-moment bound in its likelihood ceiling. On a positive width floor (3) has a legitimate first-difference action on the flowed density. For small marks use \(|\xi-1|\le|\sqrt\xi-1|(1+\sqrt\xi)\), \((\sqrt\xi-1)^2\le\Phi(\xi)\), and Cauchy against the predictably weighted \(r^2q(1+\xi)\) integral. With bounded path likelihood the latter has the required finite squared log-weighted expectation: the term with \(q\xi\) is the actual expected marked sum and is bounded by the likelihood ceiling times its original \(P\) sum. The term with \(q\) uses the same ceiling and original bounded row. Large marks have finite count and the requisite logarithmic mark moments by the same marked-sum comparison. HWD's Student floor and the available kernel derivative/weighted norms now give the local entropy chain rule and passage of annular cutoffs. Send the density regulator to zero at fixed width floor and then that floor to zero, as in HWD. Constants in the final upper estimate use only the logarithmic moment just proved and (6).

For a general finite entropy density \(L=dQ/dP\), apply this to \(Q_N\) with likelihood \((L\wedge N)/E_P(L\wedge N)\). Its path entropy tends to \(I\), by integrability of \(L\log_+L\); the negative part is bounded. The nonnegative \(B_{Q_N}\) tends to \(B_Q\) by monotone truncation followed by normalization. The trajectory laws tend in total variation to \(Q\) and so do their time occupations. Use relative entropy lower semicontinuity against \(dt\,g(z)dz\) and the uniform log moment to conclude (1) (equivalently use the uniformly bounded nonnegative convex integral \(\rho\log_+\rho\)). This passage requires no positive moment of the general selected path beyond its finite information and the original positive moment.

## A consequence for a whole trajectory

In the pathwise-uniform HWD budget case, let \(g\) be the normalized Student reference and \(f(t,z)\) a nonnegative measurable function with \(\int_0^1\log\int g(z)e^{f(t,z)}dz\,dt\le1\). Entropic duality for each physical phase marginal and (1) plus the log moment imply
\[
 {\mathbb E}_Q\int_0^1 f(t,Z_t)dt \le C_R(1+B+I)
\]
for every finite-entropy \(Q\ll P\). Applying the path variational formula, initially with bounded \(f\), proves for a structural \(c_R>0\)
\[
    {\mathbb E}_P\exp\left\{c_R\int_0^1 f(t,Z_t)dt\right\}
                                             \le \exp[C_R(1+B)].      \tag{7}
\]
Monotone truncation handles general \(f\). Constant changes allow \(\int g e^f\le2\), so (7) applies to \(f=\log_+(\rho_P/g)\), where \(\rho_P\) is the actual raw time-occupation density. The controlled exponent is the time integral of the log density along the one actual trajectory. The result does not claim a moment of the density at a single terminal time or a density bound for a trajectory observed only at a future-selected clock.

For persistent perturbations of PWH29, the same proof at a fixed width floor adds the transparent \(C_R\eta\log(1/h_0)\) to (1)'s finite-width right side, provided the comparison budget holds on the selected senders too. Hence limiting phase-time occupations of arbitrary bounded-information true path selections also have the sequential full entropy bound when the slopes tend to zero. This is an analytic extension of the conditioning mechanism, not a new unrestricted classical conclusion.

Inputs: HWD29 v2 dea89b908328874afdbbdaf29aa401d78995357f (review 6b2e715df48159792809457c19031c39abb1ace9), FRC29 v2 bc9de4563d35e255080482b5c23ba28c23ce79e1 (review 7d7aa21c04d5e19db5c81632b2f9780376b16570), CHB29 at notes/root_conditioning_entropy_and_prior_heat.md, SKR28 v2 and FRA/HFA as in HWD. Equations (4)–(7) specifically integrate the true non-even conditional physical first difference over the independent oblique width.
