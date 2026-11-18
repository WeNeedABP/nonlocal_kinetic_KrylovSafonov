# Order-statistic stopping and exponentially small true receiving traces

18 November 2026. OTR29 v2. This estimate uses the original common bit, the original marked phase law and its actual terminal receipts. It uses the stable observation of NST29 and the conditional-copy affinity argument of CPH28 with a different stop and unchanged priors. The result controls the fine-scale source in the entropy rectangle. Its coarse comparison remains open.

## 1. Statuses of the independent original paths

Use NST29 v2's single SBR28 law and stopped normalized smooth feature `U_(i,r)` on every declared cap. Fix `0<eta<1/4`. In copy b draw a threshold independently and uniformly in `[eta,2eta]`, independently of all paths and the original bit. Declare its individual failure at the first time the true deficit `1-U_(i,r)` reaches or exceeds that threshold, with an initial failure if the deficit already exceeds it. Record the actual terminal phase at this time and then continue that block's original phase and all its marks. Failure is permanent in the status label only. All copies and auxiliary thresholds are independent conditional only on the single original bit I. Enlarging the filtration with these independent thresholds leaves every row and its compensation unchanged.

The one-block maximal inequality and (1) of NST29 give, conditional on I=i, an individual failure mass at most `a_r=(C_H alpha+o_j(1)+alpha^2)/(eta r)`. Fix k and an integer `floor(k/2)+1<=t_*<=k`. Stop the whole tuple at the `q=k-t_*+1`-th individual failure. Therefore a surviving tuple has at least t_* good (individually unfailed) coordinates. Conditional independence gives

    P_i(tuple removal by H) <= binom(k,q) a_r^q.                  (1)

The time-zero removal is included in (1). In the forward equation below the initial subprobability already incorporates that removal, so its mass is not charged again as a positive-time debit. The whole-tuple stop is nested in r because the same individual thresholds are used at all caps and U is nondecreasing in r. No majority-polynomial receiver is identified with an individual threshold receiver.

For each deterministic physical time `s>0`, a path has probability zero of a nonzero velocity jump there, by its dt jump compensator and a countable exterior-annulus union. The stopped smooth deficit also has no deterministic-time jump there (its continuous evolution, including its zero feature on a continuous box exit, has no jump). Conditional on its entire path, the threshold values whose first crossing occurs at s lie between its two running-supremum limits there, which differ only if its deficit jumps. Thus the marginal individual failure law has no positive-time atom. This conclusion permits singular-continuous failure times. Conditional independence implies that two individual failures almost surely do not occur simultaneously at a positive time. The actual first receipt at the q-th failure therefore has a unique receiving block b; neither continuous hits nor overshoots have been omitted. An outcome starting exactly at its independently chosen threshold has probability zero.

At a fixed time s and scale `h=exp(-sigma z)`, let `g_i(y)` and `b_i(y)` be the **subdensities** of one original conditional phase with status respectively good and already failed, convolved with the same positive one-block SKR/FRA kernel K_h. Write

    w_(i,S,j)=b_i if j belongs to S and g_i otherwise.

The actual surviving densities under original priors pi_i are exactly

    P_i(y_1,...,y_k)=pi_i sum_(S: |S|<q) product_j w_(i,S,j)(y_j).  (2)

Product form is used conditional on the original bit, before discarding entire tuples. Neither g_i nor b_i is renormalized. The other k-1 blocks in a positive-time receipt (b,S), with b not in S and |S|=q-1, have precisely the product of true status laws `w_(i,S,j)`, j different from b. The b marginal is the true one-block failure measure convolved with K_h, denoted `xi_i(ds,dy_b)`. This follows by conditioning on that block's original failure time and terminal phase, then testing the other independent paths' statuses at that time. There is no equality in law between xi_i and an ordinary one-block measure.

## 2. Two separated ordinary-good populations

Use `r=b_* alpha floor(z)` with the constants and the finite strips of NST29, then take the fixed-alpha classical approximation in its stated order. Choose a structural `z_0` large enough that `a_r<=1/4` for z>=z_0. The one-block good statuses imply a strictly positive correct feature at time s, and hence true unexited raw values on opposite sides of the same sharp modulus gap. The one-block sets of good physical sources for opposite colors are separated by more than twice a physical kinetic noise radius `exp(-gamma z)` with a fixed `0<gamma<1`, decreasing this radius by a structural factor if needed. The deterministic decoder assigning each output in those two disjoint neighborhoods its corresponding color has one-block conditional mistake mass at most

    p(z)=C exp(-c z)                                                   (3)

on each good subpopulation. This is an upper bound on the true stable observation noise tail; it is uniform in s, k and the fixed cap band. The decoder may assign outputs outside the two neighborhoods arbitrarily. In particular, for `0<theta<=1/2` and either orientation,

    int g_i^(1-theta) g_(1-i)^theta <= p(z)^theta+p(z)^(1-theta)
                                     <= C_theta exp(-c theta z).        (4)

To check (4), integrate on the decoder's i and 1-i sets separately and use Hölder with the total good masses at most one. This estimate concerns the actual unnormalized good measures.

Choose any t_* of the good coordinates in a surviving source, with the choice measurable from its statuses. With fewer than `l=t_*-floor(k/2)` bad noises among these, a strict majority of the k decoder labels is correct. Conditional on this source its genuine observations are independent across coordinates. Thus the surviving conditional mistake mass for the common bit is at most `binom(t_*,l) p(z)^l`. The integrated Brier and Shannon fine faces obey

    B^a <= e(z),          S^a <= e(z)[1+log(1/e(z))]                 (5)

when `e(z)=min(1/2,binom(t_*,l)p(z)^l)` is an upper bound for the Bayes error. The minimum is permissible since total colored mass is at most one and a constant optimal bit has error <=1/2. Indeed binary conditional entropy is at most the total mass times the binary entropy of its conditional error rate; `-(1-u)log(1-u)<=u` proves the displayed formula. In particular the exponent of the real stable noise can be amplified proportionally to k with `t_*=ceil(3k/4)`.

## 3. The actual moving Shannon gradient at a receipt

The SKR28 profile and the unchanged original phase moment give constants `M=2(d+sigma)` and `C,D` independent of k such that the ratio of either opposite one-block status subdensity to the correct good density satisfies

    w_(1-i,S',b)(y)/g_i(y) <= C exp(D z)(1+|y|)^M .                  (6)

Indeed the correct conditional good measure has mass at least 3/4 and its original one-block physical phase has a uniform positive moment at each time. It has mass at least 1/2 on one fixed compact. Convolving just that compact mass gives `g_i >= c h^(-Q_d) h^(M(1+1/sigma))(1+|y|)^(-M)`; the numerator is at most `C h^(-Q_d)`. This is exactly NST29 §3 for one block. It applies to all actual receivers as possible observation values.

Fix `0<theta<=1/2` so small that `M theta<min(1,sigma)`. For the true receiving coordinate, uniformly in the cap, good interval, positive floor, and both i,

    int_[0,H] int (1+|y_b|)^(M theta) xi_i(ds,dy_b) <= C.             (7)

A finite positive moment of the original path supremum and the uniform positive moment of the independently sampled observation noise prove (7), including actual overshoots. The bound also applies to each selected submeasure of the true receipt. The physical path is not sampled again after the selection.

At a positive-time (b,S) receipt, the term of (2) with the same previously failed S yields the pointwise lower denominator

    P_i >= pi_i g_i(y_b) product_(j!=b) w_(i,S,j)(y_j).              (8)

If an earlier failed status has zero mass, the corresponding receipt has zero mass and can be omitted. For every opposite pattern `|S'|<q` at least `n=max(0,2t_*-k-1)` indices j distinct from b are good in both statuses. Indeed the receiver's k-1 other indices include exactly t_*-1 good, while the opposite pattern has at least t_* good in the k indices. Their intersection has size at least 2t_*-k-1 even if b is good for the opposite pattern.

The actual Shannon gradient is `beta_i=log(1+P_(1-i)/P_i)`. Use `log(1+x)<=C_theta x^theta`, subadditivity of the theta-power over the opposite patterns, and (8). Integration over the true product in the other k-1 coordinates leaves, in each j distinct from b,

    int w_(i,S,j)^(1-theta) w_(1-i,S',j)^theta .                     (9)

The n jointly good factors are bounded by (4), and every other factor is at most one by Hölder. The b factor is integrated against the **actual** xi_i, with (6) raised to theta; (7) pays the moment. Summing the k receiving block choices, the possible subsets S and S', and the original fixed priors gives

    D^h((0,H]) <= k C_theta^k exp[-theta(c n-D) z].                   (10)

Here `D^h` is the full moving Shannon debit of the q-th failure at this h. Constants depend on the fixed structural tuple, strip, fixed priors and theta, but not on k, z, cap index or the approximation j after its indicated fixed-parameter limit. This argument uses Tonelli on the atom-free positive-time receiver measures. An absolutely continuous density in physical time is unnecessary. It bounds jumps and continuous exits with the actual same-time posterior of all surviving original colors. Multiplying the receiver by a selector between zero and one preserves the bound.

For `t_*=ceil(3k/4)` there are positive structural `c_*,z_*` and finite `k_*` such that (10) is at most `exp(-c_* k z)` for `k>=k_*`, `z>=z_*`. This exponential improvement uses independent statuses; applying the same proof to the moving multiaffine-majority first exit without its status factorization is unjustified. Taking `q=1` and `t_*=k` also works, even when the total mass of jointly surviving paths is small. Only a one-block compact mass is needed in (6).

The same (10) applies to the Brier debit, since `(x/(1+x))^2<=min(1,x)<=x^theta`. It also applies to the full Euler gradient of `R_p=(P_0+P_1)(u_0u_1)^p`, `u_i=P_i/(P_0+P_1)`, whenever `1-theta<=p<=1`. Indeed its coordinate derivative at odds `x=P_(1-i)/P_i` is `(x/(1+x)^2)^p(1-p+px)`, bounded by `2x^theta` both above and below x=1. There is no replacement by a gradient evaluated under the receipt law. No power-gradient assertion for `1-p>theta` follows from (6)--(7) here.

## 4. Effect on the rectangle

At each fixed positive h this stopped tuple has the usual full pre-exit marked forward equation minus its true terminal receiving measure. Formula (2) does not alter that equation. The same thresholds at every cap give a nonpositive selection jump in h for the Shannon and Brier functionals, exactly as in NST29 §4. Consequently BRC's full stable Shannon rectangle, including both signed physical-time faces and its `C k B^a/h` covariance term, applies with the exponentially small debit (10) instead of NST29's polynomial estimate for its different stopping rule. For instance integration of (10) over ordinary `dh` on the fine strip costs at most `C exp[-(sigma+c_*k)z_0]`. Multiplication by an inverse-horizon weight and evaluation at `h=T-s` require the corresponding Lebesgue horizon integral or an explicit uniform kernel bound; (10) is a fixed-h total-debit statement.

The exponential fine faces, actual receiving losses and widened constants are now explicit. A signed positive lower comparison at the coarse and intermediate ages, with the existing covariance current and its original time faces, remains necessary for the unrestricted Hölder target.

Sources used here are NST29 v2 `a0fbac212c45452d907074e56c23cd70ff49eb03`, matching addendum `9b06d00837ef97e6fb7a3ce71d47c8c7761e4c5c`; BRC28 v1 `ea7e5c9007b96aa5216c747a94e20e286222abe1`, audit `91800df81c7a70cc0e01a22c98bc671728cacfcf`; CPH28 v1 `203550292c339b52f4060eec2822bbe13cd2c620`, audit `8b697f4a5c9392162acdbe430aafc23d4da3ca7b`. CPH28 treats a fixed augmented prior and a first individual removal. Here the prior is the original unchanged bit and the independent true status laws determine the order-statistic receipt.
