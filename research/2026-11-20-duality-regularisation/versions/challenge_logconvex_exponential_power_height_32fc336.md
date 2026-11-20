# Exponentially damped power heights and a logarithmic Fisher comparison

Date: 20 November 2026. Author: `/root/native_challenge`.
Status: exact auxiliary variable-curvature completion and conditional
native history/fine-face application. Independent review requested.
No strict coarse communication inequality is claimed.

## 1. Prior work checked and exact new question

Targeted repository searches for exponential/power features, logconvex
features and exponentially damped features did not locate this exact
formula. That is not an exhaustive claim about all repository text.
The following related COMPLETE sources were read:

- IPC29, `research/2026-11-18-morning-continuation/notes/receiver_inverse_power_small_drop_absorption.md`,
  blob `db8c9203f44687ac3ae0aa43d25e0c468d6f030d`: strict logarithmic
  curvature of an inverse power pays a matched small-drop channel.
- NFC31, `research/2026-11-18-late-continuation/notes/native_common_fold_strict_curvature_near_cap.md`,
  blob `56d129073524b79e267918b34ce2af341689fe97`: a strict common-fold
  source and a near-cap exponential current, with true cap receipts.
- NLG31, `research/2026-11-18-late-continuation/notes/native_logarithmic_receiver_full_source_score.md`,
  blob `081592e541b4c937c4023bae92010bd1c17f4404`: a full-source
  exponential score with explicit height weights; its logarithmic
  covariance absorption condition is retained, not assumed away.

The present question is different: can the actual arithmetic-height
Gaussian matrix/source completion retain its STRICT logarithmic
curvature when the native feature decays exponentially? The answer
below is yes with a height-weighted conditional matrix. The resulting
history price has three logarithms.

Use the exact actual KW/germ source
`duality_actual_semimartingale_height_bridge.md`, blob
`9bfb5918afe47d56e99dd4c26581d91708f5ecf4`, and the complete Hellinger
source `challenge_hellinger_power_height_source_action.md`, frozen at
`e4c6b27eb6437c15eac3222a37ea1e15f36af68d`. All calculations first use
bounded heights, positive Gaussian populations and finite source
localization. The extensions below keep their stated integrability.

## 2. The hybrid feature and its exact curvature

For p>0, tau>0 and h>=0 choose the convenient scaled version

    F(h)=exp(-tau h)(1+tau h)^(-p),
    q(h)=-F'(h)/F(h)=tau[1+p/(1+tau h)].              (LX1)

The unscaled variant `exp(-tau h)(1+h)^(-p)` has the same proof;
scaling both factors makes the constants in the inverse-margin bound
depend only on p. Direct differentiation gives

    F''/F=q^2+p tau^2/(1+tau h)^2,
    delta(h)=1-F'^2/(F F'')
             =p/[(1+tau h+p)^2+p],
    chi(h)=delta(h)/(2-delta(h)),
    chi(h)^(-1)=1+2(1+tau h+p)^2/p
                      <=C_p(1+tau h)^2.              (LX2)

The logarithm of F is strictly convex. Both delta and chi are positive
and decrease with h, but their infimum on the half-line is zero.

For any fixed common observation K and finite latent priors, let
`a_i=K[F(h_i)mu_i]`, `E=int sqrt(a0 a1)`, and T_i be the complete
Hellinger first variations. Along a linear height variation h_i+t v_i,
conditional Cauchy--Schwarz gives

    (a_i')^2/a_i <=K[(F'^2/F)v_i^2 mu_i].

The exact Hellinger Hessian therefore yields

    E''>=sum_i int T_i K[(F''-F'^2/F)v_i^2 mu_i]
                      +int(sum_i T_i a_i')^2/sqrt(a0 a1)
       >=0.                                           (LX3)

Here the strict latent weight is
`F''-F'^2/F=p tau^2 F/(1+tau h)^2`. Thus the same complete fixed-frame
supporting inequality and finite changing-frame heat debit remain
valid. No posterior is frozen while varying the heights.

## 3. Actual local current and the variable conditional matrix

On one genuine Q mark, let h_i be the actual arithmetic-height
martingale, with KW cross bracket
`d<h_i,W>=Q A eta_i ds`, and `lambda_* I<=A<=Lambda_* I`.
The actual original current and its minimum continuous birth are

    J_i^lat=Q F'(h_i)A eta_i dmu_i,
    B_i^cur=(Q/2)F''(h_i)|eta_i|_A^2 dmu_i.            (LX4)

Orthogonal continuous variation, hidden initial information and latent
revelation jumps add nonnegative source. They do not enlarge the
displayed current. Observe with a common independent Gaussian of
actual covariance 2C, directional derivative D and score Xi. Let

    a_i=observed feature density,  e=sqrt(a0 a1),
    E_i[.] = feature-weighted conditional expectation given output,
    A_i=E_i[A],  b_i=J_i/a_i,
    s_i=E_i[Xi],  Delta=s_1-s_0,
    Abar=(A_0+A_1)/2,
    R=Cov_1(A,Xi)-Cov_0(A,Xi)+(A_1-A_0)(s_1+s_0)/2.    (LX5)

The exact original matrix action is the same one as HH11:

    dot E_matrix=(Q/8)int e[Delta^T Abar Delta+R dot Delta].

Reserve from B_i^cur the fraction delta(h_i)/2, and pay the current
with the remaining fraction. Define

    A_i^pay=E_i[(1-chi(h_i))A],
    A_i^chi=E_i[chi(h_i)A],
    Abar^chi=(A_0^chi+A_1^chi)/2,
    d_i^pay=observed[(1-delta/2)B_i^cur]/a_i.          (LX6)

Since `(1-delta)/(1-delta/2)=1-chi`, matrix Cauchy--Schwarz gives

    b_i^T (A_i^pay)^(-1)b_i<=2Q d_i^pay.              (LX7)

To check the exact weights, factor A under the conditional feature
prior with first factor `sqrt(1-chi)A^(1/2)` and second factor
`(F'/F)A^(1/2)eta_i/sqrt(1-chi)`. The remaining square equals
`(1-delta/2)(F''/F)|eta_i|_A^2`, with no ellipticity loss.

The Hellinger current is `int e Delta dot(b0-b1)/4`. Completing its
two squares with the paid birth cancels only Abar^pay from Abar.
Consequently

    dot E_matrix+current+birth
      >=(Q/8)int e Delta^T Abar^chi Delta
           +(Q/8)int e R dot Delta+S_chi,
    S_chi=(1/2)sum_i int T_i observed[delta(h_i)B_i^cur]>=0.
                                                               (LX8)

Additional nonnegative source can be retained separately in full.
For a constant delta, chi=delta/(2-delta); at the power feature this
is exactly the previously obtained factor 1/(2p+1). LX8 is its
variable-height version, on the SAME actual posterior priors.

## 4. Joint height and Gaussian tails under Hellinger

Let M_raw be the sum of the original unweighted prior masses. Each
feature is at most one, so `E<=M_raw/2`. Put

    kappa=||Ldir^T(2C)^(-1)Ldir||,
    mathcal L=log(e^4 M_raw/E).                        (LX9)

The zero-mass and zero-direction cases follow by limits. Under each
feature conditional law define

    Z_i=tau h_i/2+|Xi|^2/(8 kappa).

Independence of the Gaussian from all latent variables and
`F(h)exp(tau h/2)<=1` imply

    int F(h_i) exp(Z_i) dmu_i dGaussian<=C_d mu_i(all).

For the conditional tail P_i(y,t)=P_i(Z_i>t|y), Hellinger
Cauchy--Schwarz therefore gives

    int e P_i(y,t)dy
       <=min(E, C_d M_raw exp(-t/2)).                  (LX10)

This is a direct weighted-tail estimate; it does not bound T_i alone.
Layer cake yields, for every fixed m>=1,

    int e E_i[(1+tau h_i)^m]<=C_m E mathcal L^m,
    int e E_i[|Xi|^(2m)]<=C_m kappa^m E mathcal L^m.   (LX11)

In particular conditional Jensen and Cauchy--Schwarz under e dy give

    int e E_i[(1+tau h_i)^2] E_j[|Xi|^2]
                         <=C kappa E mathcal L^3,     (LX12)

including i different from j. The fourth height moment costs
`E mathcal L^4`, the fourth score moment costs
`kappa^2 E mathcal L^2`, and their square roots give LX12.

## 5. The complete logarithmic-cubic local lower bound

By LX2, Jensen for the inverse and ellipticity,

    ||(Abar^chi)^(-1)||
       <=C_p/lambda_* sum_i E_i[(1+tau h_i)^2].        (LX13)

Indeed Abar^chi is bounded below by lambda_* times the arithmetic
mean of E_i chi, and `1/E_i chi<=E_i(chi^(-1))`.
The conditional covariance formula in LX5 gives

    |R|^2<=C Lambda_*^2 sum_i E_i[|Xi|^2].

Thus LX12 proves

    int e R^T(Abar^chi)^(-1)R
       <=C_(d,p)(Lambda_*^2/lambda_*)
                                  kappa E mathcal L^3.          (LX14)

Define the actual HEIGHT-WEIGHTED observed Fisher

    I_chi=(1/4)int e Delta^T Abar^chi Delta.

Spending half the positive square in LX8 on R dot Delta gives

    dot E >=(Q/4)I_chi+S_chi
       -C_(d,p)(Lambda_*^2/lambda_*) Q kappa E mathcal L^3.       (LX15)

If the Gaussian heat matrix decreases at rate `-bQ Ldir Ldir^T`,
the exact extra term is `-bQ I`, where
`I=(1/4)int e|Delta|^2`. The Gaussian risk-log bound gives
`I<=C kappa E mathcal L`. Hence, without any impossible requirement
`b<=inf delta`, one valid complete estimate is

    dot E >=(Q/4)I_chi+S_chi
       -C_(d,p)(Lambda_*^2/lambda_*+b)
                                  Q kappa E mathcal L^3.       (LX16)

The covariance decrease is PAID in the history term here. It has not
been absorbed by an unweighted Fisher reserve. Singular positive
source increments retain their exact BV entropy secants, just as in
the KW/germ source; they do not worsen LX16.

## 6. Level localization compares the two observed Fishers

There is also the more precise comparison

    I<=C_p lambda_*^(-1) mathcal L^2 I_chi+C_d kappa E.           (LX17)

To prove it, fix a sufficiently large structural K and let
`p_i(y)=P_i(tau h_i>K mathcal L|y)`. On the good output set
`p_0+p_1<=1`, at least one total unit of the two conditional masses
lies below that height. Monotonicity of chi and LX2 give

    Abar^chi>=c_p lambda_* mathcal L^(-2) I_d.

On the remaining output set B, LX10 gives
`E_B=int_B e<=C M_raw exp(-cK mathcal L)`. The same Gaussian tail
argument, now restricted to B, gives

    int_B e|Delta|^2<=C kappa E_B log(eM_raw/E_B)
                                      <=C kappa E

after choosing K large. Combining the good and bad sets proves LX17.

Consequently the mirror antiheat can instead be absorbed into half
the weighted Fisher on the entropy range

    b mathcal L^2<=c_(d,p) lambda_*.                  (LX18)

Outside that range LX16 remains valid. A fixed b>0 does not satisfy
LX18 uniformly as E decreases to zero. An age-dependent amplitude or
a posterior-dependent regularizer would introduce its own changing-
frame and physical covariance terms; none is omitted by LX18.

## 7. Conditional native history and polynomial fine faces

Assume the exact original native heights, sharp modulus, full receiver
tails and finite scale window of the existing endpoint classifier
`duality_height_bridge_endpoint_classifier.md`, blob
`3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33`. The actual arithmetic
bridge still has endpoint domination by conditional Jensen, since F
is convex. On a wrong-feature set with height at least c z,

    F(h)<=exp(-c tau z)(1+c tau z)^(-p).

The declared classifier therefore gives, on its SAME original mirror
and time/source carriers,

    E(z)<=C Mbar[exp(-c tau z/2)(1+c tau z)^(-p/2)
                                            +exp(-d z/2)],      (LX19)

where d>0 is the actual soft-noise exponent from that source. Full
receiving tails are retained in its stated noise/error terms.

The choice e^4 in LX9 is useful for averaging: the function
`x log^3(e^4 M/x)` is increasing and concave for 0<x<=M, and its
perspective in (x,M) is jointly concave. Thus normalized original
carrier averaging preserves the logarithmic-cubic upper bound.
It is dominated for large z by

    C_(p,tau) Mbar (1+z)^3[exp(-c tau z/2)+exp(-d z/2)].         (LX20)

This is integrable for EVERY fixed p>0 and tau>0. The exact outside
mirror factor, in particular its b and age dependence, is unchanged.
No all-the-way-to-zero age integral at fixed alpha is asserted.

At an allowed polynomial fine age `r_alpha=alpha^(sigma K)`, one has
`z=K log(1/alpha)`. LX19 then gives a positive power of alpha, up to
the displayed logarithmic factor and the actual classical/full-tail
errors. This supplies the exponential feature's fast fine-face decay
while preserving a positive, though height-weighted, source/Fisher
reserve. It does not make the noise exponent d arbitrarily large.

The native physical source clock is also explicit:
`-F'/F<=tau(1+p)`, so `(P+L)H<=A` gives a tested lower drift
`-tau(1+p)A E` plus the nonnegative convex jump source. For a common
carrier, the feature sum is at most `1+F(S_alpha)`. Both own-birth
masses tend to one under the original native order.

## 8. Cap errors and a same-receiver coarse lower bound

The same concave height cap preserves the original source. There is
a uniform endpoint feature error

    0<=F(rho_M(H))-F(H)<=C_p/(tau M).                  (LX21)

Indeed, with epsilon=1/M and h=H/(1+epsilon H), differentiating in
epsilon gives `-F'(h)h^2`; its supremum is at most C_p/tau because
`sup_(z>=0) z^2 exp(-z)(1+z)^(-p)<infinity`. The endpoint Jensen
classifier and finite-cap Hellinger exit treatment can therefore use
the same scalar cap interface as before, retaining its actual cap
floor until M tends to infinity.

If the SAME two raw observed populations have a common measure gamma
of mass m and actual posterior height numerator
`J_gamma=sum_i int E_raw,i[H_i|y]dgamma`, conditional Jensen, AM--GM,
and Jensen under gamma give

    E>=m exp[-tau J_gamma/(2m)]
                         [1+tau J_gamma/(2m)]^(-p).    (LX22)

For the pointwise step, the product
`(1+tau h_0)(1+tau h_1)` is at most
`[1+tau(h_0+h_1)/2]^2`. This is a receiver-relative bound; no height
numerator from a different process or a rare conditioned source is
substituted. Here E_raw,i is the RAW posterior of the corresponding
unweighted population, not the feature posterior E_i in LX5--18.
Current-height independence from a separately selected
strict future clock has the same limited scope as in the existing
coarse receiver theorem.

## 9. An unavoidable curvature/decay tradeoff and the remaining task

The variable margin is not merely an inefficient choice of proof.
Let any positive decreasing C2 feature have q=-F'/F>0 and
`delta=1-F'^2/(F F'')>=delta_0>0` on the full half-line. Then

    q'<=-[delta_0/(1-delta_0)]q^2.

Integrating first 1/q and then q yields a polynomial lower bound

    F(h)>=F(0)[1+c q(0)h]^(-1/c),
    c=delta_0/(1-delta_0).

Thus an exponentially decaying feature cannot have a uniform positive
Hellinger source margin of this form. Some level dependence or another
mechanism is necessary. LX8--18 exhibit the exact level dependence
and its price on the original arithmetic-height/Gaussian experiment.

The remaining gate is still a strict comparison of the SAME total
signed history, weighted Fisher/source, and coarse component. LX16
and LX20 prove summability, not absorption of that history. The
absolute soft-noise certificate and all physical/changing-frame terms
remain relevant, especially if b is varied to exploit LX18.
