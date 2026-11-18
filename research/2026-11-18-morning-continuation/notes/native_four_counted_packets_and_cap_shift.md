# Four counted packets compare shifted observations at neighboring caps

**CCP29 v1.** 18 November 2026. A horizon observer can have a count on its entire physical outer auxiliary channel. Its count-zero core need not have a bounded logarithmic derivative. It still has a uniform local-average bound, and four inserted outer packets convert that bound into a shift comparison at four additional failure levels. This pays logarithms by a discrete cap difference. The full terminal inequality is open.

## Horizon, counted channel, and scales

Fix a positive remaining age $h=T-s$. In its kinetic units write $u=(T-t)/h$ and $v=w/h^{1/\sigma}$ for a future mark, and reflect the first phase component if necessary. The normalized phase mark is $L_u v=(u v,v)$, $0<u<1$. The auxiliary uncounted plus counted even row is bounded by a structural fraction of the physical lower stable multiplier as in TKH/CFR. All auxiliary noises are independent of the target paths. Count the marks of a declared outer channel when $|w|>L(t)(T-t)^{1/\sigma}$, where $L(t)\ge1$ is deterministic and the expected future counted intensity is finite. Use on this set the positive time/mark multiplier
$$
 c_0\exp[-B\log^2(2+|w|/(T-t)^{1/\sigma})]
$$
of $\nu(dw)dt$. The constants are fixed and $c_0>0$ is sufficiently small for the residual physical floor. Only a lower bound by this multiplier on the indicated outer channel is needed for the insertion below. For example a threshold growing polynomially in the logarithmic remaining age has finite future count. A finite positive floor can also be used.

In four fixed disjoint future $u$-intervals at positive distance from zero, let $L_*$ be an upper bound on their thresholds $L(T-hu)u^{1/\sigma}$. All constants below are uniform in $h$ after normalization. The uncounted channel contains the compact small-jump packets in the next paragraph; it can be supported in $|w|\le L(t)(T-t)^{1/\sigma}$ so no outer uncounted auxiliary rate is required.

Let $K_n$ denote the unnormalized full-phase kernel for exactly $n$ future counted marks, including all uncounted contributions. If $y_l$ is any nonnegative measure for the original population with fewer than $l$ failures, set $y_l=0$ for $l\le0$ and use the true full group for levels exceeding its number of original slots. Put
$$
                   Y_q=\sum_{n=0}^{q-1} K_n*y_{q-n}.                 \tag{1}
$$
Only positivity of $y_l$ is needed for the estimates. Other recorded block axes can be left fixed below, even if the auxiliary count in (1) is shared over all those axes.

## A compact-jump local smoothing estimate

In two disjoint normalized $u$-intervals $I_1,I_2$ away from zero, with slopes uniformly separated, split off independent Poisson packets at levels $j\ge0$. The packet marks in each bin have normalized density $\rho_j(v)=2^{jd}\rho(2^j v)$ for a fixed nonnegative smooth probability supported in a sufficiently small ball of radius $\delta$ at zero. Take their rates $c\,2^{j\sigma}$ per unit normalized $u$. The sum of the two bins' row densities is bounded by the available stable density: for nonzero $v$ only levels $2^j|v|\le\delta$ contribute and their total is at most $C c |v|^{-d-\sigma}$. Since $u$ is in fixed interior intervals, all these packets are uncounted. They can be split from any auxiliary row uniformly positive in this small normalized range, independently of the counted marks.

Call level $j$ good if both bins have a packet. Almost surely a first good level exists since the deficits of the individual bins have probabilities $\exp(-c_a 2^{j\sigma})$. Write $f_j$ for the unnormalized phase sublaw on the event that $j$ is first. The following argument is uniform if any independent contribution is also convolved; it may be used for every $K_n$. Conditional on counts and positions in time, retain one chosen packet in each of the two good bins. Their two mark vectors have independent density $\rho_j$; positions in time or independent ordering may select the packets without revealing their amplitudes. The map to normalized phase $(u_1v_1+u_2v_2,v_1+v_2)$ has determinant bounded away from zero and bounded inverse. The resulting smooth density is supported in a ball of radius $C\delta 2^{-j}$ and has fixed derivative bound $C_\beta 2^{j(2d+|\beta|)}$ for every multi-index $\beta$. Thus, with $M_j(y,R)=\int_{B_R(y)} f_j$, for one fixed small $R$ containing twice the full packet supports,
$$
             |D^\beta f_j(y)|\le C_\beta 2^{j(2d+|\beta|)}M_j(y,R).
                                                                         \tag{2}
$$
Indeed the density at $y$ only uses remaining centers within $C\delta2^{-j}$ of $y$, and all outputs from each such center lie in $B_R(y)$. The same reasoning applies after any positive convolution.

For $j\ge1$, promote each missing bin at level $j-1$ from zero packets to exactly one. At least one is missing; its Poisson mass increases by its rate parameter $c_a2^{(j-1)\sigma}$. If two bins are missing both are promoted. Adjusting a structural constant also covers finitely many small $j$ with rates below one. Other counts and levels stay as they were. The new event has first good level $j-1$ and receives at most a fixed multiplicity (the three original possibilities for the missing set). An added packet displaces the normalized phase by at most $C\delta 2^{-(j-1)}$. Independent uniform packet times and amplitudes supply the correct law under each promoted count. Therefore
$$
 M_j(y,r)\le C\,2^{-j\sigma}
       M_{j-1}(y,r+C\delta 2^{-(j-1)}).                              \tag{3}
$$
The same constants work when conditioning any independent outer count and convolving its law. Iterate (3) down to zero. All ball enlargements sum to $C'\delta$, whereas the product $C^j2^{-\sigma j(j+1)/2}$ dominates every $2^{jp}$ at large $j$. Choosing the original packet support small enough gives $R+C'\delta<1$. Summing (2) proves the pointwise bound
$$
                 |D^\beta K_n(y)|\le C_\beta\int_{B_1(y)}K_n(z)\,dz. \tag{4}
$$
For more than one observed axis, (4) holds in the moving axis, with the others unchanged after disintegration. The derivative series is uniformly summable using the total mass in (2)--(3); this supplies ordinary smooth density versions in the moving variables. In particular $\beta=0$ is included. This argument makes no upper translation-ratio assumption on a compact-jump law.

## Four genuine counted insertions

Let $\mu_c$ be the finite normalized phase intensity measure of the counted marks on the remaining interval, and $\mu_i$ its restrictions to four fixed narrow disjoint $u$-intervals centered at distinct points of $(0,1)$. Set $P_4=\mu_1*\mu_2*\mu_3*\mu_4$. Then for every $e\in\mathbb R^{2d}$ and every $z$ with $|z-e|\le1$ its density satisfies
$$
 P_4(z)\ge c\exp[-C\log^2(2+L_*+|e|)] .                              \tag{5}
$$
For completeness, at the four central times the $2$ by $4$ scalar matrix with columns $(u_i,1)$ has a null vector with every coefficient nonzero. For instance choose two of the coordinates freely off the finitely many lines where one of the other coordinates, obtained by solving the first two columns, vanishes. Do this once. Fix the last two scalar coordinates and solve the same system as $u_i$ vary. On narrow time intervals all four coefficients stay bounded above and away from zero. Tensor this vector with the first coordinate direction of $\mathbb R^d$. Given $z$ solve for its first two mark vectors using the first two columns, initially setting the last two to zero. This solution has norm at most $C|z|$. Add a sufficiently large multiple $C'(2+L_*+|e|)$ of the four-slot null vector. Every resulting mark has magnitude bigger than $L_*+2$ and at most $C''(2+L_*+|e|)$. Vary the last two marks in fixed small balls and re-solve the first two for the exact $z$; the same bounds hold after harmless changes in constants. On these balls the counted physical density in each slot, including its stable factor, is bounded below by $\exp[-C\log^2(2+L_*+|e|)]$ in normalized units. Changing variables in the first two slots has bounded Jacobian in both directions. Integration over the two remaining fixed-volume balls and the four time bins proves (5). This is a density bound on a genuine insertion, retaining the counting threshold on all four marks, including for small requested shifts.

The Poisson count decomposition gives $K_n=e^{-|\mu_c|}K_{\rm unc}*\mu_c^{*n}/n!$ with $\mu_c^{*0}$ a unit point mass. Since $P_4\le\mu_c^{*4}$ as measures, including if the total count also records other axes,
$$
                  K_n*P_4\le{(n+4)!\over n!}K_{n+4}.                 \tag{6}
$$
Compare (4) at $y-e$ with the local part of the convolution in (6) using (5). For any fixed derivative in the moving normalized phase,
$$
 |D^\beta K_n(y-e)|
   \le C_\beta(n+4)^4
      \exp[C\log^2(2+L_*+|e|)]\, K_{n+4}(y).                        \tag{7}
$$
No upper bound on the number of actual small uncounted marks or on other original coordinates has been used. Convolving (7) with $y_{q-n}$ and summing $n<q$ proves
$$
 |D^\beta Y_q(y-e)|\le C_\beta(q+3)^4
       \exp[C\log^2(2+L_*+|e|)]\,Y_{q+4}(y).                        \tag{8}
$$
The term with $n+4$ in $Y_{q+4}$ has precisely the original level $q-n$. Moving derivatives on positive-floor density versions are justified by the local summability above. Formula (8) for $\beta=0$ gives a logarithmic shift price $\log[C(q+3)^4]+C\log^2(2+L_*+|e|)+\log(Y_{q+4}/Y_q)(y)$ wherever $Y_q(y)>0$. The last term telescopes over consecutive integer caps up to four boundary levels. A direct normalized derivative bound from (8), in contrast, contains the **ratio** $Y_{q+4}/Y_q$. A small-mark quadratic current cannot be declared paid by the logarithmic cap telescope on the strength of (8) alone. Further work must retain the exact small-mark production or establish a stronger integrated estimate.

This result uses the counted auxiliary-order idea of CFR29 (371c7be7359aa8f99ec63236c334336db43aa5de) and DMC29's directed neighboring-cap comparison; the compact-bin local estimate and exact four-count insertion are derived here. TKH29 v2 (5ed5d24c8d0f77d25510feb963c16cd8cf63296e) supplies the corresponding unrestricted small-shift comparison for its different full, uncounted exponentially tailed kernel.
