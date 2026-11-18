# One-sided conservative background and the exact signed Rényi clock

18 November 2026. OSR29 v1. This is a signed physical comparison for the original unfiltered dominant color and an original, genuinely stopped rare color. It includes the whole rare receiving coordinate. The frozen-current clock and the moving cutoff can be charged to the same signed contrast.

## Physical inputs

Fix a positive observation floor on the compatible TKH29 time-to-go observer. Work on a characteristic h=T-s. Let x be the entire conservative dominant conditional law. Let y be the original rare conditional law stopped at the OTR29 qth failure, including all prior losses in its starting subprobability. All its positive-time removals have their actual original terminal phases and their true, full-mark smoothed measure xi. For independent replicas both conditional laws use one common original bit, with probability normalized to one within each conditional. The comparison scalar does not change that bit. The comparison admits any bounded common normalization.

Write the actual posterior velocity-mark coefficients of x and y at a given observed point as A_x^w and A_y^w. Each has the same structural lower row after the common TKH subtraction, and their pre-observation coefficient contrast is bounded by R. At a frozen scalar epsilon>0 put Y=y+epsilon x, using an independent genuine dominant-color trajectory tuple for the extra term. The row of Y is the conditional mixture
~~~text
 A_Y^w=t A_y^w+(1-t)A_x^w,     t=y/Y.
~~~
This uses the complete same-time law. In particular the actual contrast is t(A_y^w-A_x^w).

Let 0<theta<1, and use the PBS29 untruncated positive Mellin current. For its tilted Brier variables P,u,U=u(1-u), the cross term W is now P U t(A_y^w-A_x^w). At an inner shift of standardized size eta<=1, both x and y, and hence Y, obey the TKH relative log bound. Thus |Delta log t|<=2L eta and t at adjacent points is comparable. Also |Delta(A_y^w-A_x^w)|<=C_L R eta, by centering the original bounded row before taking either posterior. The relative difference bounds for P,U in PBS29 give |Delta W|<=C_L R eta P U t. At an outer shift use |W|^2/P<=R^2 P U^2 t^2 at both true endpoints. The positive common Brier production absorbs the same square as in PBS29 on all physical mark annuli. Its residual is therefore at most C_L k R^2/(ell h) times the integral of P U^2 t^2. Since t is independent of the Mellin prior and P U^2=T_a U, the exact identity (partial_a-partial_aa)T_a=2 T_a U gives
~~~text
 d_s int x^{1-theta}Y^theta|_{frozen}
   >= -(Gamma/h) int A t^2 ds - dD,quad
 A=x(Y/x)^theta,quad Gamma=C_L k R^2 theta(1-theta)/(2 ell).
~~~
The numerical normalization may be enlarged as in PBS29. The only sink is
~~~text
 dD=theta int (x/Y)^{1-theta} dxi .
~~~
At a fixed positive floor x/Y<=1/epsilon everywhere. Annular cutoffs, full-phase localization and monotone integration in the prior can therefore retain this true sink. OTR29 gives no positive deterministic or simultaneous individual failure-time atoms and permits singular-continuous time marginals. Finite secants are needed for a separately allowed atom.

## Exact signed interpolation

Define the pointwise nonnegative signed density J=A-epsilon^theta x and
~~~text
 B=-(epsilon/theta)partial_epsilon J
   =A[(1-t)^theta-(1-t)]>=0 .
~~~
Then J+B=A t, so A t^2<=J+B with constant one. The integral of x is constant along the characteristic, and the frozen derivative of its baseline is exactly zero. Take epsilon=epsilon_0(h/h_0)^M along increasing s. Its explicit derivative contributes +M theta B/h to J at every output. For M>=Gamma/theta it follows that
~~~text
 d_s int J >= -(Gamma/h) int J ds
                  -theta int [x/(y+epsilon x)]^{1-theta} dxi.          (1)
~~~
Equivalently d_s[h^{-Gamma}int J]>=-h^{-Gamma}dD. No time derivative of an auxiliary reference affinity or additional positive baseline clock occurs. With a general absolutely continuous decreasing epsilon, the exact extra integrand in the lower bound is ((-d_s log epsilon)theta-Gamma/h)B. At a fixed epsilon, J remains a valid functional but formula (1) cannot be obtained by deleting this term.

At every fixed coarse floor, int J/theta tends as theta decreases to zero to int x log(1+y/(epsilon x)), a positive number whenever the two observation populations have overlapping positive mass. A dominating integrable bound for theta<=1/2 follows from y/x=z, (epsilon+z)^theta log(1+z/epsilon)<=C_epsilon(1+z), for instance by bounding the logarithm by a constant times 1+sqrt(z) and taking theta<=1/2. This assertion does not specify a structural lower bound for arbitrary ranges of k, epsilon and h.

## Honest terminal face and true source

Subadditivity gives int J<=int x^{1-theta}y^theta. Use the original fixed cap r=R_cap alpha and write a for the uniform one-block failure probability, e(h) for the TKH honest ordinary-good one-block decoder error. Conditional on the original bit the full dominant one-block error is <=a+e(h). On the rare side a survivor has at least k-q+1 correct good sources. If l=k-q+1-floor(k/2)>0, a strict majority classifier has dominant and rare mistake masses bounded by
~~~text
 E_0<=2^k(a+e(h))^{ceil(k/2)},     E_1<=2^k e(h)^l .
~~~
Hölder on the two decisions therefore gives int J<=E_0^{1-theta}+E_1^theta, with errors capped at one if needed. In particular the unfiltered dominant tail has the nonsingular exponent 1-theta. There is no dominant event gradient to price. On the actual rare side (1) implies dD<=theta epsilon^{-(1-theta)}d|xi|. The OTR integrated mass is at most binom(k,q)a^q. A favorable pointwise ratio or a different signed comparison would still be needed when the prescribed epsilon has decayed below that native probability over an intermediate range. No uniform comparison through that range is proved here.

There is a conditional-coordinate extension. Fix the observations, times and widths of the other groups. Suppose the extra rare density is epsilon x_b(y_b) z_{-b}(y_{-b}) in the one moving block, where z_{-b} is independent of that block and x=x_b x_{-b} is a product of genuine full dominant paths. Conditional on y_{-b} this baseline has exactly the row of x_b, so the above contrast and interpolation apply with t equal to the proportion of the true rare part. The integrated frozen baseline equals epsilon^theta int x_{-b}^{1-theta}z_{-b}^theta since int x_b=1. It too is constant in the moving time. The one-direction clock uses only the number of physical copies in that moving block. This statement requires nonnegative rare components and leaves in place the corresponding actual receipts of all moving rare coordinates.

Inputs are PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c, TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49 and OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e, with OTR matching review d5190ba9f2d942112d2587b01f9521da192aff58. SFR29 v1 89a1ee07736e984b9d80f422a64cb28bb9d42552 compares a distinct fixed reference; its matching audit is 11d8f764924d9a1c278b08d29ad0895c24bab6f6. The conservative one-sided interpolation above uses its exact common physical row as well as its mass.
