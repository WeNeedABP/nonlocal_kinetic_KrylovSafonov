# A high-contrast stable-to-Brownian limit excludes compact cost families

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: the author proposed the positive-cost generator limit after BCP/NBC; `/root/clock_hessian` independently checked the diagonal-variance loss from cross-scale pairings and requested this explicit compactness diagnostic.
Inputs read fully: BCP `brownian_high_contrast_cost_polarity_20261026b.md`, `c84aa4689a90b9a46fbc0cd85a5e345d3dc3c80d`; NBC `brownian_nonstrict_coercive_cost_obstruction_20261026b.md`, `4e1936078de8914c01d767953258bc588e52492d`; LPE `ee9ca7e54ea8f694def8322f65bc3a2c68b5f50d`.
Status: proved conditional compactness obstruction as sigma tends to two. It gives NO no-go theorem at any fixed sigma<2 and does not transfer the singular Brownian potential to a jump generator.

## SBC1. Precise family assumptions

Fix constants 0<a<=A with sufficiently large ratio A/a that

    2sqrt(a/A)+a/A<=eps_*,                       (SBC1)

where eps_* is BCP's positive near-unit variance radius. Let sigma_n increase to two and consider scalar even constant marginal Levy densities

    K_(0,n)(w)=(2-sigma_n)a |w|^(-1-sigma_n),
    K_(1,n)(w)=(2-sigma_n)A |w|^(-1-sigma_n).      (SBC2)

The normalization is deliberate: their local generator limits are a partial_vv and A partial_vv. The absolute ellipticity constants vary with n; this is a parameter-limit diagnostic, not a fixed-parameter target counterexample.

Suppose G_n are nonnegative continuous costs, C1 in Y and C2 in W off the joint origin, and for fixed constants 0<c<=C and exponents

    0<beta_-<=beta_n<=beta_+<2,

satisfy the UNIFORM comparisons

    c rho_n^(beta_n)<=G_n<=C rho_n^(beta_n),
    rho_n(Y,W)=|W|+|Y|^(1/(1+sigma_n)).           (SBC3)

Assume along a subsequence beta_n tends to beta>0 and G_n, their Y derivatives, and their W derivatives through order two converge locally uniformly off zero to G and its corresponding continuous derivatives. Thus the costs are compact in this particular C1_Y/C2_W sense; no such compactness is inferred from ellipticity.

At every fixed off-origin source z, suppose there is SOME joint Levy measure Pi_(n,z), with the exact two marginals (SBC2), allowing null coordinates and arbitrary signed pairing, such that

    W (G_n)_Y(z)+J_(Pi_(n,z))G_n(z)<=e_n(z),
                                  e_n(z)->0.    (SBC4)

J uses the original coordinate compensation. No measurability of these choices is required for the present necessity argument, since it is pointwise and uniform over all joint measures. A global nonpositive or strictly negative cost policy would in particular satisfy (SBC4) with e_n=0.

**Conclusion:** this collection of assumptions is impossible. In particular uniformly coercive, positive-exponent, locally C1_Y/C2_W-compact global nonpositive cost families cannot persist to the Brownian limit at the chosen high contrast.

## SBC2. Uniform generator reduction for arbitrary joint pairings

Fix an off-origin compact source set and a small number 0<d<1 such that velocity shifts of size at most 2d remain in a slightly larger off-origin compact. For a given n and source, put

    B_d={max(|w_0|,|w_1|)<=d},  h=w_0-w_1,
    v_i=(1/2) integral_(B_d) w_i^2 dPi,
    c_01=(1/2) integral_(B_d) w_0 w_1 dPi,
    q_n=v_0+v_1-2c_01.                          (SBC5)

The full coordinate small variances are

    (1/2) integral_(|w|<=d) w^2 K_(i,n)(w)dw
                              =a_i d^(2-sigma_n),                (SBC6)

with a_0=a,a_1=A. Restricting to B_d can lose variance when a small mark is paired with an outside mark in the other coordinate. This loss is bounded by

    0<=a_i d^(2-sigma_n)-v_i
       <=(d^2/2) Pi(|w_j|>d)
       =[(2-sigma_n)a_j/sigma_n]d^(2-sigma_n),  j not=i.           (SBC7)

Thus for every fixed d, v_0->a and v_1->A uniformly over all joint pairings. Cauchy--Schwarz gives `|c_01|<=sqrt(v_0 v_1)`, and therefore

    q_n in [(sqrt(v_1)-sqrt(v_0))^2,
            (sqrt(v_1)+sqrt(v_0))^2].            (SBC8)

Its distance to the fixed Brownian interval

    I_(a,A)=[(sqrt(A)-sqrt(a))^2,
             (sqrt(A)+sqrt(a))^2]

tends uniformly to zero for fixed d. This calculation includes arbitrary cross-scale and noncentrally symmetric pairings; it does not assume that every small coordinate mark is paired with another small mark.

On B_d the coordinate compensation equals h. Taylor expansion at the PRESTATE gives

    integral_(B_d)[G_n(Y,W+h)-G_n(Y,W)-(G_n)_W h]dPi
           =q_n (G_n)_WW(Y,W)+R_(n,d),
    |R_(n,d)|<=C omega(d),                       (SBC9)

where omega(d)->0 is a common local modulus of continuity of the velocity Hessians. Such a modulus follows from their locally uniform convergence to the continuous limit. The constant is uniform because
`integral_(B_d)h^2dPi<=2 integral(w_0^2+w_1^2)1_(B_d)dPi`
is bounded by `4(a+A)d^(2-sigma_n)<=4(a+A)`.

## SBC3. The whole outside action vanishes at fixed d

For n sufficiently large, sigma_n exceeds beta_+ by a fixed positive amount. On the fixed compact source set the growth comparison (SBC3) gives

    G_n(Y,W+h)<=C_K(1+|w_0|^(beta_+)+|w_1|^(beta_+)),

uniformly in n. The prestate values and first derivatives are uniformly bounded. On B_d^c the original coordinate compensation has magnitude at most two, even if the other coordinate is arbitrarily small. Its integral is therefore bounded by twice the finite outside joint mass; no small-mark first moment is assumed separately.

The joint outside mass is at most the sum of the marginal tails, `C(2-sigma_n)d^(-sigma_n)`. For each i,

    integral_(B_d^c)|w_i|^(beta_+)dPi
       <=d^(beta_+)Pi(B_d^c)
          +integral_(|w|>d)|w|^(beta_+)K_(i,n)(w)dw
       <=C(2-sigma_n)d^(beta_+-sigma_n)
                                      [1+1/(sigma_n-beta_+)].    (SBC10)

Hence the absolute integral of the COMPLETE compensated test action over B_d^c is at most

    C_K(2-sigma_n)
       [d^(-sigma_n)+d^(beta_+-sigma_n)/(sigma_n-beta_+)],         (SBC11)

which tends to zero for each fixed d. Possible jumps landing at the joint origin cause no singular value here: G_n is continuous, nonnegative and vanishes there. This is why the positive-cost limit is legitimate while directly applying BCP's singular P to jump couplings was not.

## SBC4. The Brownian nonpositive inequality and contradiction

Combining (SBC9)--(SBC11), replace q_n by its nearest point in I_(a,A); the error tends to zero for fixed d because the prestate Hessians are bounded. The assumed (SBC4) then implies, after n tends to infinity,

    inf_(q in I_(a,A))[W G_Y+q G_WW]<=C omega(d).

Sending d to zero gives

    inf_(q in I_(a,A))[W G_Y+q G_WW]<=0
                                      at every off-origin point. (SBC12)

For any fixed point, rho_n tends to `rho_2=|W|+|Y|^(1/3)` and beta_n tends to beta. The uniform comparisons pass to

    c rho_2^beta<=G<=C rho_2^beta.

They also give the continuous zero extension at the origin. The assumed derivative convergence supplies precisely NBC's off-origin regularity. Neither homogeneity nor a strictly negative limiting margin is needed.

Finally scale both coordinates by sqrt(A): define `H(y,w)=G(sqrt(A)y,sqrt(A)w)`. Its coefficient interval in (SBC12) becomes `[(1-r)^2,(1+r)^2]`, r=sqrt(a/A), while its coercive comparison remains with fixed positive constants. By (SBC1) this interval lies in BCP/NBC's near-unit region. NBC rules out the resulting nonpositive coercive cost, yielding the contradiction.

## SBC5. Exact limits of the conclusion

This theorem gives no obstruction at a fixed sigma below two. It permits stable-jump costs whose exponent tends to zero, whose coercivity constants degenerate, or whose local derivative profiles fail the stated compactness as sigma increases. It also says nothing about other regularity strategies or noncoadapted endpoint couplings.

The generator limit uses the positive costs themselves, with uniform tail growth and local Hessian control, rather than the singular Brownian polarity potential. All arbitrary joint pairings and their original compensation are retained. Any claim beyond this explicit compact-family diagnostic requires additional argument; the repository's exact target remains unresolved.
