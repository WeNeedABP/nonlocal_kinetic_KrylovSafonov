# A pre-current alive cohort, its full current bridge, and a fixed birth carrier

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: two auxiliary extensions of the honest-cohort Student estimates. They distinguish an actual Palm current from a process conditioned to survive its current mark. They do not prove a nonlinear moving-forecast frame or the spatial fine-face estimate.

## A1. Exact inputs and conditioning

Use the same actual original law and honest cohort as `challenge_student_conditional_frostman_and_fourier_frame.md`, blob `32e1a4957bc5cf07352ae829217f1745716d6db2`. Its complete proof and inherited PTC/SM inputs were read. Independent audits are `15bcaefe565703392e73d9e4cb75c4901d199e64` and `9429942b2bf5dd53e868ba84b4f08348cba476b6`.

At birth time s the cohort has mass M and `|V_s-v_*|<=epsilon`. Put

    h=epsilon^sigma,  delta=L h epsilon,
    tau=first ORIGINAL mark after s with |w|>R epsilon,
    Xi_t=X_t-(t-s)v_*.

At a deterministic physical time t with `eta_0 h<=t-s<=h`, retain the pre-current ALIVE measure `1_(t-<tau)`. Insert one common-clock mark q under the original Palm construction. The inserted current does not reweight the pre-mark histories. This is the deterministic clock-compensator property used and audited in `challenge_actual_clock_band_fisher_under_segregation.md`, blob `1b70c4423dee1a631c938fa7a1dbc771107a183f`, and its audit `77cefe69e02156466cbfdac962ab709772996706`.

The assertions below average over the original past clock and its actual histories. They are NOT uniform statements conditional on a complete realized past clock. One may condition on future-clock data independent of those histories; an additional nonnegative observation variance selected from that data is permitted because the prior estimates are uniform in that variance. No original compensator is asserted after arbitrary future or past conditioning.

Observe the ORIGINAL position Xi_(t-) by

    Y=Xi_(t-)+N_(Q_(delta,a)),
    Q_(delta,a)=P_delta*G_(2aI), a>=0,
    P_delta(x)=c delta^(-d)(1+|x|^2/delta^2)^(-N/2), N>d.

This observation is independent of the current velocity innovation. Its conditional incoming velocity law nu_y satisfies, for every unit eta and center b,

    nu_y{|eta.V_pre-b|<=r}
       <=C_gamma min(1,(r/epsilon)^gamma),             (A1)

for any fixed `0<gamma<min(theta_PTC,1)`. This is precisely F5 of the input note, before revealing the inserted mark. Arbitrary Borel eta(y),b(y) are allowed.

## A2. The entire current bridge improves, rather than destroys, this bound

At current fraction u in (0,1], let W_u be its actual centered Stein increment. Conditional on the complete incoming history j and q, its density is a bounded even Gaussian tilt at variance Q_j u, with `c q<=Q_j<=C q`. Thus there is one common centered Gaussian density g_(C_1 q u), independent of j, such that

    p_(j,u)(w)<=C_2 g_(C_1 q u)(w).                    (A2)

The constants are structural. They follow by choosing the Gaussian variance C_1 q u above every Q_j u; the ratios of Gaussian normalizing constants are then uniformly bounded. The lower tilt bound is not needed for A2.

Let V_cur=V_pre+W_u, retaining the WHOLE current mark, even when its physical endpoint would be killed by the original cohort rule. For every observed y,

    P(|eta(y).V_cur-b(y)|<=r | Y=y, alive before current)
       <=C_gamma min(1,(r/max(epsilon,sqrt(q u)))^gamma). (A3)

Indeed A2 bounds the left side by a structural multiple of the convolution of nu_y with that common Gaussian. Conditioning on its Gaussian shift and using A1 gives the bound C(r/epsilon)^gamma. The scalar Gaussian marginal itself gives C min(1,r/sqrt(q u)), independently of nu_y. If sqrt(q u)>=epsilon, the latter is at most C min(1,(r/sqrt(q u))^gamma), since gamma<1. If sqrt(q u)<epsilon, use the former. The zero-fraction limit is A1.

No independence between the actual Gaussian tilt and V_pre was used; only its common upper comparison A2 was used. Likewise the actual current coefficient matrix may depend arbitrarily on the current innovation and hidden history.

The exact Fourier consequence is therefore

    int_R exp(-xi^2/K^2)
      |E[B exp(-i xi eta.V_cur)|Y=y,alive before current]|^2 dxi
       <=C K min(1,[K max(epsilon,sqrt(q u))]^(-gamma))
                                  E[|B|^2|Y=y,alive before current], (A4)

for every square-integrable hidden label B. It follows by the same Gaussian Fourier inversion and Schur argument as F7, now with A3. The label may be the bounded current coefficient or a posterior color quantity.

The conditioning in A3-A4 is important. Requiring the CURRENT endpoint to satisfy `|W_1|<=R epsilon` would create a different endpoint-weighted bridge with its actual extra WIC current. A3 does not make that replacement. Also the current innovation need not have moments O(epsilon^k): its honest scale is sqrt(q u), which remains visible in A3-A4.

## A3. A fixed birth carrier for a physical forecast band

This second statement concerns the physical ALIVE cohort, at a physical time t before its killing, and not the full untruncated current bridge of A2. It supplies a relative denominator comparison on one band.

For any `0<=r<=2h`, define the recentered forecast

    Z_(t,r)=Xi_t+r(V_t-v_*)
           =X_t+rV_t-(t-s+r)v_*.

Use the SAME fixed kernel Q_(delta,a) for every r in this band. Let

    p_(t,r,a)(y)=E[1_(t<tau)Q_(delta,a)(y-Z_(t,r))],
    H_a(y)=int Q_(delta,a)(y-X_s) dmu_birth.

Then

    c H_a(y)<=p_(t,r,a)(y)<=C H_a(y)                  (A5)

for every output y, every r in [0,2h], and every a>=0. Constants are uniform in h,y,a and the birth cohort mass. In particular, the same denominator H_a works throughout this one forecast band.

To prove A5 conditional on one birth history, use SM's actual small-mark martingale M_small. On alive paths,

    |V_t-v_*|<=epsilon+sup_(s<=v<=s+h)|M_small(v)|,
    |Xi_t-X_s|<=h[epsilon+sup|M_small|].

Thus

    |Z_(t,r)-X_s|/delta
                    <=(3/L)[1+sup|M_small|/epsilon]. (A6)

SM supplies all finite moments of the right side, uniformly over the original birth history. The polynomial translation inequalities

    C^(-1)(1+|z|/delta)^(-N)
       <=Q_(delta,a)(y-z)/Q_(delta,a)(y)
       <=C(1+|z|/delta)^N                            (A7)

hold uniformly in a, by integrating the corresponding Student inequalities against the same Gaussian. A6, the upper inequality of A7, and the SM moments prove the conditional upper bound in A5.

For the lower bound, SM's true survival and small-driver estimates give an event of conditional probability at least c_0>0 on which t<tau and `sup|M_small|<=C_0 epsilon`. These are the SAME actual histories, not a new conditioned process. On this event A6 is bounded by a structural constant, so the lower inequality of A7 gives

    E[1_(t<tau)Q_(delta,a)(y-Z_(t,r))|F_s]
                         >=c Q_(delta,a)(y-X_s).

Integrating the birth cohort proves A5.

Consequently, for any fixed actual label B and its forecast numerator n_(t,r,a),

    C^(-1)int |n_(t,r,a)|^2/H_a
       <=int |n_(t,r,a)|^2/p_(t,r,a)
       <=c^(-1)int |n_(t,r,a)|^2/H_a.                 (A8)

These are pointwise denominator comparisons before any integration in r. They preserve rare output sets, since no probability of such a set is used to normalize the constants.

The birth carrier has bounded relative spatial derivatives,

    |grad H_a|<=C delta^(-1)H_a,
    |D^2 H_a|<=C delta^(-2)H_a,                       (A9)

by the corresponding Student estimates and positive convolution. Thus a prospective conjugation by H_a^(-1/2) has explicit derivative scale delta^(-1); it is not cost free.

## A4. Limits of the combination

A3-A4 use the entire current bridge but the original-position observation, while A5-A9 use the physical alive forecast and a fixed independent observation variance. Their hypotheses should not be silently combined into one stronger assertion.

In particular, a full current increment with q u much larger than epsilon^2 can shift a forecast rW by much more than delta, and A5 need not have constants independent of q for that population. Conditioning the current to be small would add its genuine endpoint-weighted current. A future-clock Gaussian variance that changes with r also changes H_a, and A5 does not make that derivative disappear.

Even with A8, multiplication by H_a^(-1/2) is not a translation-invariant Fourier multiplier. The fixed original-position conditional frame A4 must still be transferred to the actual forecast numerator through a justified weighted frame estimate. The derivative scale in A9 is exactly the natural blur scale; simply applying an unweighted Plancherel identity would omit it.

Finally, neither statement pays changing cohorts, their true killing and birth sources, or a sum over all shrinking h. These estimates isolate two valid ingredients for one same-cohort band and preserve the remaining chronology and spatial-capacity obligations.
