# Small-clock concentration forces a large interior source for a spatial classifier

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Discovery: the author derived the Gaussian-CDF/BV source-cost mechanism; `/root/clock_hessian` supplied the sharper interior interval and bounded-velocity localization.
Status: proved scoped positive estimate. It treats one smooth spatial color, not a general time/velocity-dependent solution. All small clock intervals may be retained.

## SCC1. Setup and conclusion

Let `a=1/8`, `I=[-a,2a]`, and consider two populations with initial positions `x_0=0`, `x_1=a` and initial velocity zero. At physical age zero each receives one large frozen Gaussian mark

    G ~ N(0,2).

After it, up to physical age `1+d`, write the actual velocity and position as

    V_r=G+M_r,
    X_r=x_i-rG-integral_0^r M_u du,                 (SCC1.1)

where `M` is a centered martingale formed from all the remaining frozen odd Lipschitz Brownian marks. Their total clock length is at most `epsilon`; every map has Lipschitz constant at most `L`. There may be finitely or infinitely many such intervals, at arbitrary physical ages. The coefficient and its dependence on phase can differ between the populations, and no phase regularity is assumed. The large final observed interval may be appended at age `1+d`; it does not change position.

Conditional on the deterministic clock,

    E sup_(r<=1+d)|M_r|^2 <=4L^2 epsilon.           (SCC1.2)

Assume `0<=d<=1` and put `kappa=epsilon+d^2`. Let `g` be a smooth function on the spatial line with `0<=g<=1`, whose final classification deficits satisfy

    E_0 g(X_(1+d)) <= e,
    E_1 [1-g(X_(1+d))] <= e.                      (SCC1.3)

There are constants `e_0,kappa_0,c>0`, depending only on `L`, such that for `e<=e_0` and `0<kappa<=kappa_0`,

    Var_I(g)=integral_I |g'(x)| dx >= c kappa^(-1/3).    (SCC1.4)

Moreover the source paid during the actual physical interval `[d,d+1]`, restricted to interior positions and velocities, satisfies

    sum_(i=0,1) E_i integral_d^(d+1)
        1_(|X_r|<1, |V_r|<=1/2) |V_r g'(X_r)| dr
                    >= c Var_I(g)
                    >= c kappa^(-1/3).                (SCC1.5)

Thus a spatial classifier realizing the two conditional near-pure colors of the small-clock concentration example cannot have a uniformly bounded interior physical source. For `F(r,x,v)=g(x)`, its original jump energy is identically zero, while its transport source has magnitude `|v g'(x)|`. The distinction between zero jump energy and bounded physical source is essential here.

## SCC2. Gaussian approximation in CDF distance

Oddness and the centered Gaussian mark give zero conditional mean for every increment. Also `|T(b)|<=L|b|`, so its conditional second moment is at most `L^2 q`. Orthogonality and Doob prove (SCC1.2), first for finite truncations and then by L2 convergence for summable clock lengths. No independence between `G` and `M` is asserted or needed.

Let `Y_i=x_i-G`. From (SCC1.1),

    E|X_(1+d)-Y_i|^2
      <=2d^2 E G^2 +2(1+d)^2 E sup|M|^2
      <= C_L kappa.                               (SCC2.1)

The two Gaussian variables `Y_i` have uniformly bounded density. For every `r>0`, sandwiching the event `X<=z` between `Y<=z-r` and `Y<=z+r` gives

    sup_z |P(X_(1+d)<=z)-P(Y_i<=z)|
                       <= C r+C_L kappa/r^2.

Taking `r=kappa^(1/3)` yields a uniform CDF bound

    ||F_(mu_i)-F_(gamma_i)||_infinity <= eta,
    eta=C_L kappa^(1/3),                           (SCC2.2)

where `mu_i` is the actual endpoint spatial law and `gamma_i=N(x_i,2)`. The bound is uniform in the number, placement, and state dependence of the small marks.

For the continuous functions used below, integration by parts against a signed probability measure with CDF bounded by `eta` gives

    |integral_I g d(mu_i-gamma_i)|
                         <= eta [Var_I(g)+2],       (SCC2.3)

and the same estimate for `1-g`. The two boundary jumps of `1_I g` account for the additional two. Endpoint atom conventions can equivalently be handled by one-sided limits or smooth interval cutoffs, with the same limiting bound.

## SCC3. Local Gaussian overlap forces variation of the classifier

Write `p_i` for the Gaussian densities and set the fixed positive constant

    m_I=integral_I min(p_0(x),p_1(x)) dx >0.

For every `g` between zero and one,

    integral_I g p_0 dx+integral_I(1-g)p_1 dx >=m_I.

Use (SCC2.3) and then the actual classification deficits (SCC1.3):

    m_I <=2e+2eta[Var_I(g)+2].                     (SCC3.1)

For example, if `e<=m_I/8` and `eta<=m_I/16`, this gives `Var_I(g)>=m_I/(4eta)`. This proves (SCC1.4). This step uses local overlap of the smooth Gaussian reference measures, not an overlap assertion for the actual concentrated measures.

## SCC4. Interior physical occupation pays this variation

We now establish a lower bound for the actual path integral in (SCC1.5), without replacing the path by its Gaussian reference. The initial velocity event

    G in [27a/8,29a/8]

has a fixed positive Gaussian probability `p_*`. Its negative reflection has the same probability. By (SCC1.2), (SCC1.1) at age `d`, and Markov's inequality, the probability of either

    sup_(r<=1+d)|M_r|>a/8,
    |X_d-x_i|>a/8

tends to zero uniformly as `kappa` tends to zero. Choose `kappa_0` small enough that the sum of these two failure probabilities is at most `p_*/2` for both populations.

On the positive Gaussian event outside these failures, throughout `[d,d+1]` one has

    13a/4 <= V_r <=15a/4,
    |X_d-x_i|<=a/8.

Thus the position decreases continuously and strictly, with speed between `13a/4` and `15a/4`. Its path contains every point of `I` lying to the left of `x_i-a/2`. The whole path stays in `|X|<1` and `|V|<1/2`: the extreme possible positions are bounded by `a+a/8+15a/4<1`. The analogous negative Gaussian event gives increasing paths covering every point of `I` to the right of `x_i+a/2`, with the same bounds.

For each `y in I`, at least one of the two starting positions satisfies `|y-x_i|>=a/2`, because their separation is `a`. Hence a covering event of probability at least `p_*/2` is available for at least one population. On each such event, the one-dimensional change of variables along the monotone absolutely continuous path gives

    integral_d^(d+1) |V_r g'(X_r)| dr
          = integral_(path segment) |g'(y)| dy.

Jumps of velocity do not obstruct this identity: position is absolutely continuous, and its speed has a fixed sign and is bounded away from zero on the selected event. Tonelli now gives

    sum_i E_i integral_d^(d+1)
        1_(|X_r|<1,|V_r|<=1/2) |V_r g'(X_r)| dr
                        >=(p_*/2) integral_I |g'(y)|dy.

This proves (SCC1.5) with a structural positive constant. Every microscopic clock interval has remained in both the martingale estimate and the actual physical path.

## SCC5. Exact relation to the frozen-clock obstruction and the target

For the finite two-branch construction in
`small_clock_remainder_two_population_obstruction_20261026b.md` (frozen `3afbef2aa833cadad2df1843696c75984ec7eb17`), take its total cascade clock length as `epsilon` and its physical cluster length as `d`. Its smooth spatial classifiers can have `e->0`, but (SCC1.5) forces their interior integrated absolute transport source to diverge. A final frozen observed interval has exactly zero instantaneous-color projection error for these classifiers, as noted in `stable_clock_frozen_cascade_realization_20261026b.md`; that zero error does not remove this earlier physical cost.

The same argument allows additional microscopic intervals during the unit transport as long as their total clock length is included in `epsilon`. It is therefore stable under the retained-small-clock realization mechanism. Slight perturbations of the first large size or the physical flight length merely replace the two Gaussian references by a uniformly comparable compact family and leave the argument unchanged.

This result does not show that every general solution color has the form `g(x)`, or that its values along nearby paths can be replaced by those of a spatial classifier. For a color depending on time and velocity, transport derivatives can cancel its time derivative and the original nonlocal operator can be nonzero. Extending the positive estimate to that case requires using the actual original energy and the full physical source equation; it remains a separate obligation. No conclusion about the complete Hölder target follows from this scoped lemma alone.
