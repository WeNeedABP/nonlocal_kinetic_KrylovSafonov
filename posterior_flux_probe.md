# Positive Stein potential and a bounded posterior-variance functional

**Status: new auxiliary identities, self-checked; no entropy absorption or Holder theorem.** Written during the 2026-10-24 continuation in response to NP3. The notation and compact probability kernel `j_beta` are those of `near_local_potential.md`, with `1<sigma<2` and `beta=2-sigma`. This note retains the specific hidden independent noise; it does not replace the flux by an arbitrary small vector field.

## PF1 — The flux is a mixed derivative of a positive potential

For `|y|<1` define

\[
 M_\beta(y)=\int_{|y|}^1zj_\beta(z)\,dz,
\]

and set it to zero outside [-1,1]. This is nonnegative, even and continuous, and

\[
 M_\beta'(y)=-y j_\beta(y)
 \quad\hbox{in distributions}.
 \tag{PF1.1}
\]

Indeed the derivative formula holds on both half intervals. There is no atom at zero because M is continuous there, nor at the endpoints because it vanishes there. The integrability at zero follows from `y j_beta(y)=O(|y|^beta)`. The compact triangular kernel is decreasing on (0,1), since

\[
 j_\beta'(y)=-\beta\int_y^1r^{-1-\sigma}dr\leq0.
\]

Consequently its Stein coefficient

\[
 \tau_\beta(y)=M_\beta(y)/j_\beta(y)
\]

satisfies, wherever the denominator is finite and positive,

\[
 0\leq\tau_\beta(y)
 \leq\int_{|y|}^1z\,dz
 =\frac{1-y^2}{2}\leq\frac12.
 \tag{PF1.2}
\]

Assign zero at the endpoints and at zero; those choices are immaterial for the probability measure j_beta(y)dy. Fubini gives

\[
 \int_{\mathbb R}M_\beta(y)dy
 =2\int_0^1\int_y^1zj_\beta(z)dz\,dy
 =\int y^2j_\beta(y)dy
 =:\,m_{2,\beta}=\frac{\beta}{6(2+\beta)}.
 \tag{PF1.3}
\]

For a probability prior mu on phase space put

\[
 g=j_\beta*_v\mu,\qquad H=M_\beta*_v\mu,
 \qquad F=(y j_\beta)*_v\mu.
\]

Then

\[
 F=-\partial_vH,
 \qquad H\geq0,
 \qquad H=b g,\quad 0\leq b\leq\frac12,
 \qquad \int H=m_{2,\beta}.
 \tag{PF1.4}
\]

All are measure statements when the spatial marginal is singular. The coefficient b is the conditional expectation of tau_beta(Y) given the observation `(X,U+Y)`, where `(X,U)` has law mu and Y is independent with density j_beta. In particular

\[
 \int b^2\,dg\leq\frac12\int b\,dg
 =\frac12m_{2,\beta}=\frac{\beta}{12(2+\beta)}.
 \tag{PF1.5}
\]

Applying PF1.4 to the exact equation NP3.3 rewrites its special commutator as

\[
 Tg=A_<(a g)-\partial_x\partial_vH+JG,
 \qquad H=b g\geq0.
 \tag{PF1.6}
\]

This is a positive mixed potential with small mass and bounded posterior coefficient. Its coefficient is not uniformly of order beta pointwise: at a fixed nonzero noise value y, tau_beta(y) approaches a positive number as beta tends to zero. For example direct evaluation of NP2.1 gives the limit `tau_beta(y)->|y|(1-|y|)/3` for `0<|y|<1`.

## PF2 — A shared auxiliary flow pays for variation of the Stein posterior

Use the positive triangular smoothing semigroup family S_h and its symmetric generator B_h from SE4–SE6 in `scalar_entropy.md`. For each fixed physical time define

\[
 p_h=S_hg,\qquad Q_h=S_hH,\qquad b_h=Q_h/p_h,
 \qquad R_h=\int p_hb_h^2.
\]

Since convolution preserves the measure inequalities in PF1.4,

\[
 0\leq b_h\leq\tfrac12,
 \qquad \int Q_h=m_{2,\beta},
 \qquad 0\leq R_h\leq\tfrac12m_{2,\beta}.
 \tag{PF2.1}
\]

Both p_h and Q_h evolve by B_h. The same exact two-solution variance identity as SE12 therefore yields

\[
 -\partial_hR_h
 =\iint p_h(z)|b_h(z+\ell)-b_h(z)|^2\,\nu_{B_h}(d\ell)dz
 =F_{B_h}(p_h,b_h)
\]

at smooth positive levels, and its integrated inequality in general. Explicitly, replace the denominator in R by `p_h+delta`, differentiate, and use symmetry; the right side becomes the corresponding nonnegative difference integral with weight `p_h+delta`. Integrate in h and then let delta decrease to zero, using endpoint dominated convergence and Fatou. This gives

\[
 \boxed{\quad
 \int_\varepsilon^1F_{B_h}(p_h,b_h)dh
 \leq R_\varepsilon-R_1
 \leq\frac{\beta}{12(2+\beta)}.
 \quad}
 \tag{PF2.2}
\]

There is no dependence on radial complexity, the prior's entropy, or any spatial density of the prior. The initial measures g and H have finite mass, and H<=g/2, so the regularization proof in SE12 applies directly. Thus a bounded auxiliary functional does pay for the variation of this particular posterior coefficient, with an O(beta) budget. It is not yet a payment for the entire physical mixed flux.

## PF3 — Exact shear derivative of the physical flux entropy term

For a real parameter r, let

\[
 g_r=\operatorname{Law}(X+rY,U+Y),
 \qquad
 F_r=\mathbb E[Y\,\delta_{(X+rY,U+Y)}],
\]

under the same independent-noise experiment. Testing against smooth compact functions gives

\[
 \partial_rg_r=-\partial_xF_r.
 \tag{PF3.1}
\]

Indeed differentiation of a test evaluated at `(X+rY,U+Y)` gives `Y partial_x phi`; that is exactly the distributional right side. At r=0, these are the measures g and F of NP3. Any fixed probability convolution S commutes with this identity. If it provides enough smoothness for the following chain rule, with `p_r=Sg_r` and `f_r=SF_r`, then

\[
 \partial_r\int(1+p_r)\log(1+p_r)
 =\int f_r\,\partial_x\log(1+p_r).
 \tag{PF3.2}
\]

One can first take compact smooth priors and a strictly positive smoothing density and use cutoffs, so every displayed integration is justified. Thus the troublesome physical entropy flux in NP4 is precisely the **negative shear derivative** of this entropy at r=0. This is an exact identity, not a statement that the entropy is bounded at that trace or monotone in r.

The derivative is also sensitive to the original hidden-noise geometry: g_r is not the family obtained by applying a deterministic spatial shear to g_0, because the shift uses Y rather than the observed total velocity U+Y. Replacing it by that simpler family would remove precisely the correlation of interest.

## PF4 — The exact remaining mixed-term obligation

For smooth p and Q=b p, the contribution of `-partial_x partial_v Q` to the entropy derivative can be written in either of two equal ways:

\[
 -\int F\,\partial_x\log(1+p)
 =\int\frac{p_x}{1+p}\,\partial_v(bp),
 \qquad F=-\partial_v(bp).
 \tag{PF4.1}
\]

PF2 controls auxiliary increments of b, but PF4.1 also contains the coupled variation of p. Splitting `partial_v(bp)=b p_v+p b_v` is not automatically a useful estimate: it can destroy a cancellation present in the full potential. For a prior concentrated at one velocity, the unsmoothed expressions are `p=j_beta`, `bp=M_beta`, and `partial_v(bp)=-v j_beta(v)`, which is mild at zero. Separately, near zero `j_beta(v)~C_beta |v|^(beta-1)` and `M_beta(v)->M_beta(0)>0`, so `b p_v` and `p b_v` each have a leading term of order `1/v` with opposite signs. Their sum retains the exact mild expression.

Therefore neither an estimate of just one split term nor an ordinary x-Fisher-information bound has been supplied here. A successful closure must use PF1–PF3 together with the scalar collision equation, preserving this posterior cancellation, and prove an integrable-in-h control of PF4.1 or a controlled shear trace. The O(beta) budget in PF2 is concrete positive information, but it does not by itself establish projected occupation or a near-local theorem.
