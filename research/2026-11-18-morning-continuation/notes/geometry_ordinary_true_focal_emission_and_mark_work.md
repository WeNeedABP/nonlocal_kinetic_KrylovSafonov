# Divergent exact focal emission on the original ordinary-time populations

18 November 2026. FEF29 v1. Auxiliary theorem. Its scope is a true
ordinary-time jump compensator and exact postjump ballistic forecast,
with the complete original mark-work bound. A fresh audit is requested.

## Statement and units

Use SFB29 v1 (f59f3ef98ad76cebb2c74072f73eb5d89923dd6e) and its
structural \(\gamma=\sigma-\varepsilon\in(0,\sigma)\). Take two existing
kinetic laws as there, with their given bounded initial phase supports,
and a common ordinary-time strip \(0<a<b\).
Write \(F_{t,u}=X_t+uV_t\), for a deterministic observation lag
\(0<u\le u_0<\infty\), or a deterministic measurable choice \(u=u(t)\)
in this range. A fixed horizon uses \(u(t)=T-t\). Fix a compact output
cube \(K\) with nonempty interior.

For each small \(r>0\), the two true marked compensator measures possess
submeasures which have precisely the **same** pushforward under
\[
          (t,x,v,w)\longmapsto (t,x+u(t)(v+w)).
\]
This common submeasure has a Lebesgue density bounded below by
\(c\,u(t)^\sigma r^{-\varepsilon}\) on \([a,b]\times K\). We may take
exactly that density there and zero outside. Every sender prehistory is
in a fixed compact, independent of \(r,u\), and every selected mark obeys
\(|w|<r/u(t)\). When \(r\le u(t)\) the actual receiving velocities are
also in a fixed compact. Without this requirement all selected marks stay
true, but their full receiving values must be used. No common
ordinary spatial or phase density is assumed.

## 1. Uniform focal-cell supply, including \(u\downarrow0\)

For \(t\in[a,b],0\le u\le u_0\) fix the scalar function
\(k(l)=t+u-l\) on \(0\le l\le t\). The process
\(Y_l=X_l+k(l)V_l-y\) satisfies \(dY_l=k(l)dV_l\), ending at
\(Y_t=F_{t,u}-y\). Write
\[
 R(l)^\sigma=A\int_l^t k(q)^\sigma dq
   =A\{(u+t-l)^{1+\sigma}-u^{1+\sigma}\}/(1+\sigma)
\]
where \(A\) is SFB's structural test constant. Exactly its test (2)
gives \(R^{-\beta_0}\phi(Y/R)\) a nonnegative drift
\(k(l)^\sigma R^{-\beta_0-\sigma}[L_{\tilde q}\phi+
(A/\sigma)(\beta_0\phi+z\cdot\nabla\phi)]\) on \(l<t\).

The compact-path argument remains uniform. For \(h=t-l\),
\[
 c(u+h)h^{1/\sigma}\le R(l)\le C(u+h)h^{1/\sigma}.
\]
This follows by restricting the integral to its first half for the
lower bound. Halving the physical remaining age gives a radius ratio
\[
       2^{-(1+1/\sigma)}\le \rho_h=R(t-h/2)/R(t-h)
                                      \le 2^{-1/\sigma}.
\]
The upper bound follows by monotonicity of \((u+q)^\sigma\) for
\(0\le q\le h\). For the lower one, change variables \(q=z/2\) in
the first half integral and use \((u+z/2)^\sigma\ge
2^{-\sigma}(u+z)^\sigma\). Thus the operational length
\((1-\rho_h^\sigma)/A\) stays in a compact positive interval.
The one-mark unit-core entrance in SFB §3 applies uniformly, and so
does its positive floor \(m\) on \(\operatorname{supp}\phi\). The
differences \(\rho_h^{\beta_0}-\rho_h^{d+\gamma}\) have a uniform
positive lower bound on this compact ratio range. Subtract the same
\(CL^{-\sigma}\) per-step velocity failure as in SFB (7). The
resulting product telescopes to \((R_N/R_0)^{d+\gamma}\) even though
the individual \(\rho_h\) may vary. The preparatory half interval has
bounded initial normalized forecast (since \(t\ge a\) and \(u\le u_0\))
and its operational times have a positive compact range by the same
integral comparison.

On the final physical interval of length \(h\), writing \(M_l\) for
the velocity increment since its start gives
\(Y_t-Y_{t-h}=uM_t+\int_{t-h}^t M_l\,dl\). Its norm is at most
\((u+h)\sup|M_l|\), and therefore at most \(C R(t-h)\) on the
structural final maximal event. The physical compact follows from
the same summable dyadic \(Lh^{1/\sigma}\) velocity excursions.
Choosing the final radius comparable from above and below to \(r\)
proves, for both laws and all \(y\in K\),
\[
 {\mathbb P}(|F_{t,u}-y|<r,\ \text{whole prehistory in }K_*)
                   \ge c r^{d+\gamma}.                              \tag{1}
\]
The constants in (1) are independent of \(u\) through zero. As in SFB,
the supplied global laws may only be used for a stopped native PDE when
\(K_*\) is inside its valid box. At deterministic \(t\) there is no
jump almost surely, so an enlarged, predictable prehistory compact
gate \(G_{t-}\) contains the events in (1).

## 2. Actual physical emissions at a fixed strictly positive floor

Write \(F=x+uv\) at an ordinary sender. Under the change
\(y'=F+uw\), the true mark intensity per \(dy'\) is
\[
       u^\sigma q_t((y'-F)/u)|y'-F|^{-d-\sigma}.
\]
Consequently the state-dependent channel
\[
     J_{t,r}(z,dy')=\lambda u^\sigma r^{-d-\sigma}
            1_{G_{t-}}1_{\{|F-y'|<r\}}1_K(y')\,dy'                 \tag{2}
\]
is dominated by the original physical row. No poststate is changed.
It is merely a label on true events and can be realized by independent
predictable thinning. The selection need not be even; the complete row
keeps its original evenness. Its total rate never exceeds
\(C u^\sigma r^{-\sigma}\) per sender.

Let \(E_{i,r}\) be the nonnegative measure of the original sender
history, its original bit \(i\), and this actual marked receiver, using
\(dt\) over \([a,b]\). Its pushforward under \((t,y')\) has density
\[
 e_i(t,y')=\lambda u^\sigma r^{-d-\sigma}1_K(y')\,
        {\mathbb P}_i(G_{t-},\,F_{t,u}\in B_r(y')) .                \tag{3}
\]
Thus both densities are at least \(c u^\sigma r^{\gamma-\sigma}
=c u^\sigma r^{-\varepsilon}\) by (1). Multiply each emission by
\(c u^\sigma r^{-\varepsilon}/e_i(t,y')\) on the common output
region, using the lower \(c\) and the zero-mass convention. This is
a factor in \([0,1]\). Disintegrate either weighted original emission
over its now identical \((t,y')\) marginal, and couple these two
conditional measures by their product. Every paired record is a
genuine pair of postjump forecasts
\[
            x_0+u(v_0+w_0)=x_1+u(v_1+w_1)=y'.                     \tag{4}
\]
Every individual marked marginal remains dominated by its original
ordinary-time compensated physical jump measure. A common-path Markov
selection, an intervening pair dynamics, and an assumed postmark density
in position are unnecessary. Equality in (4) is a deterministic
identity at the **birth** of the chosen true receivers.

## 3. Full native work and the sender-fidelity debit

If a nonnegative cost \(L_i(t,z,w)\) is paid on the full ORIGINAL
physical mark measure, it is paid without increase on the corresponding
marginal of this paired emission. For instance BSH28's complete native
bracket on the same law gives
\[
 \int \big(|a_i(t,x_i,v_i+w_i)-a_i(t,x_i,v_i)|^2\big)
                 \,dE_{\rm pair}\le C_H\alpha\delta+o_j(1).
                                                                        \tag{5}
\]
The true stopped brackets and fixed color masses must be used as in
BSH28, with the fixed pre/post compacts inside the validity boxes when
the compact version is invoked. Equation (5) concerns actual jump
**changes**. On a strip of fixed length and constant lag \(u\), their
mean per matched receiver is bounded by \(C_H(\alpha\delta+o_j(1))
r^\varepsilon/u^\sigma\). In particular at fixed \(u\) the emission
mass is unbounded as the positive floor tends to zero, whereas its
total paid jump-change energy is bounded.

For a sender-only nonnegative defect \(D_i\), its weighted integral can
cost \(C u^\sigma r^{-\sigma}\int_a^b E_i D_i(t)\,dt\) by (2).
If \(\sup E_iD_i\le C_H\alpha+o_j(1)\), normalizing by the common mass
only gives \(C_H(\alpha+o_j(1))r^{-\gamma}\). This factor is real in
the derived estimate. One cannot replace the full costs of the true
receivers or their later continuations by (5). At fixed \(r,u\) the
usual order \(j\to\infty\) at fixed \(\alpha\), then \(\alpha\to0\),
does allow both bounded sender and postjump near-bit errors to vanish.
It does not give a uniform \(O(\alpha)\) bound as \(r\to0\).

## 4. Relation to prior exact-focal sources and remaining work

PCL (220cbeaefadbd7f3d512ba72298355b5877ae06d), read in full, already
shows that two opposite-color true receivers on (4), continued under
MCF's original row, have a positive pair cost for its complete future
fine classifier, at least \(c\min(z,M-z)\) in its stated logarithmic
window. Its Student ground, actual spatial displacement, and horizon
limits matter. PCL gives a lower bound for a given eligible source.
FEF provides a quantitative *supply* from the unchanged ordinary-time
full rows at arbitrarily small positive floors. Applying the two
together needs their original row/population and cost definitions to
coincide; the BSH and MCF constructions cannot simply be identified.

When those definitions do match and \(r/u\le1\), compact prehistories
and true postvelocities make any compact-positive ground bounded below.
PCL's lower future cost then multiplies the matched flux in (3).
The missing upper bound is for that very future cost, with sender
multiplicity and receiving weights. The pointwise row and bracket bound
(5) only controls instantaneous field increments. In particular it
does not make the actual later trajectories follow their common
ballistic forecast or give equality of their later full phases.
The exact kinetic Hölder target remains open.
