# Student observations give relative conditional moments on the honest small-mark cohort

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved auxiliary conditional-moment lemma and bounded-entropy
consequence; independent audit requested. The observation-kernel route
was suggested by `/root`. It fills the relative-moment premise F21 of
the new bounded entropy in this precise killed-cohort observation class.

This is a reuse and extension of an established mechanism, not a claim
that Student conditional estimates were absent. The COMPLETE KCS26 v2
source `../../2026-11-16-evening-continuation/notes/native_last_large_mark_conditional_velocity_spread.md`,
blob `0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9`, its matching audit
`ae4e863ed525c53dce676b7b3da527326154c10d`, and the COMPLETE MAL26 v2
source `339fb2fb8f461747a991a78c011f0af2b1660066` with audit
`c59ff55b9d0052d7bd876e7d2dd6a9e997825949` were read. Their small-
segment moment and Student-translation arguments are the antecedents.
KCS/MAL also prove every-output covariance floors in their full natural
law scope, with the exact ground/moment hypotheses retained.

The current-law inputs are the actual killed-cohort K1--K17 in
`challenge_large_mark_killing_relative_gap_and_affine_pressure.md`,
blob `53f86b5832e0701e60a8f23cdbc1385388faf3ae`, and the bounded
entropy transport theorem
`duality_bounded_entropy_physical_transport_fisher.md`, blob
`a05f02b63c31b004a8515f623612d08cbdb1e325`.

## 1. Same original histories and the observation kernels

Let an existing original kinetic process have X'=V, predictable
increment-even stable multiplier `0<=k_t(w)<=Lambda`, no additional
velocity drift and no continuous martingale. A positive lower row
bound is not needed for this moment lemma. Fix a past time s, a
finite past cohort of mass M>0, and a fixed velocity center v_* with

    |V_s-v_*|<=epsilon on the cohort,
    h=epsilon^sigma,
    tau=first ACTUAL mark after s with |w|>R epsilon, R>0 fixed.

The alive measure uses `1_(t<tau)`, with no terminal-survival
conditioning of the process. Put

    U_t=V_t-v_*,
    Xi_t=X_t-(t-s)v_*,
    delta=L h epsilon, L>0 fixed.                    (S1)

Choose any Student exponent N>d and let

    P_delta(x)=c_(d,N)delta^(-d)
                                (1+|x|^2/delta^2)^(-N/2).

We also allow every additional spatial Gaussian heat convolution

    Q_(delta,a)=G_(2a I_d)*P_delta,       a>=0,       (S2)

with Q_(delta,0)=P_delta. The same conclusions hold for a convolution
with any independent spatial probability noise; the heat version is
named because it is used by the entropy ledger.

## 2. Kernel comparison, uniformly through the additional heat

The elementary Student translation inequality gives, for every z,D,

    C_N^(-1)(1+|D|/delta)^(-N)P_delta(z)
       <=P_delta(z-D)
       <=C_N(1+|D|/delta)^N P_delta(z).               (S3)

Convolving both sides by a positive probability kernel preserves
these inequalities with exactly the same constants. Therefore (S3)
holds for every Q_(delta,a), uniformly for all a>=0.

This is a relative likelihood comparison at every output, including
rare outputs. A Gaussian kernel alone has no analogous polynomial
translation bound uniform in its output center.

## 3. Conditional same-history moment and survival bounds

Retain the original jump random measure. The compensated martingale
of marks |w|<=R epsilon is defined on the entire original history,
including after the alive record ends. On the alive event it equals
the velocity increment. For every finite j>0 the conditional jump-
martingale maximal bound gives

    E[sup_(s<=l<=s+h)|M_l^small|^j | F_s]
                                      <=C_(j,d,sigma,Lambda,R)epsilon^j.
                                                               (S4)

For j<2, this follows from the second moment. For larger noninteger
j, use a larger even integer and Holder. The explicit even-integer
bound is KG K16. Its coefficients may retain all the actual past;
independence of future intensity from the path is not used.

The large-mark hazard is at most
`C_(d,sigma)Lambda R^(-sigma)/h`. Conditional mass balance therefore
gives, simultaneously for s<=t<=s+h,

    P(t<tau | F_s)>=p_0,
    p_0=exp[-C_(d,sigma)Lambda R^(-sigma)]>0.         (S5)

Choose a finite B=B(d,sigma,Lambda,R) so the second-moment maximal
bound makes `P(sup|M^small|>B epsilon | F_s)<=p_0/2`.
Then the event

    E_good(t)={t<tau, sup_(s<=l<=t)|M_l^small|<=B epsilon}

has conditional probability at least p_0/2. This is a union-bound
argument on the SAME histories, not an independence statement between
survival and the small martingale.

On alive histories the exact Galilean displacement obeys

    |Xi_t-X_s|<=h sup_(s<=l<=t)|U_l|
                <=h[epsilon+sup_(s<=l<=t)|M_l^small|].          (S6)

The possibly unbounded incoming position and center v_* have canceled.

## 4. Pointwise output density and conditional-moment comparisons

Fix a>=0 and y. Conditional on F_s, the upper Student comparison,
(S4), and (S6) imply for every finite j>=0,

    E[1_(t<tau)|U_t|^j Q_(delta,a)(y-Xi_t) | F_s]
       <=C_j epsilon^j Q_(delta,a)(y-X_s),          (S7)

uniformly for s<=t<=s+h. For j=0 interpret epsilon^j=1.
Indeed the remaining conditional expectation is bounded by a constant
times

    epsilon^j E[(1+sup|M^small|/epsilon)^j
                   (1+L^(-1)(1+sup|M^small|/epsilon))^N | F_s].

One sufficiently high fixed moment in (S4) pays this expression.
Constants may depend on j,N,R,L and the stable upper tuple, but not
on the incoming phase, epsilon,t,y,a or the cohort mass.

On E_good(t), the lower translation bound in (S3) and (S6) give

    Q_(delta,a)(y-Xi_t)
       >=C_N^(-1)[1+(1+B)/L]^(-N)Q_(delta,a)(y-X_s).

Using its conditional probability at least p_0/2 proves

    E[1_(t<tau)Q_(delta,a)(y-Xi_t) | F_s]
                                  >=c_* Q_(delta,a)(y-X_s),    (S8)

with c_*>0 structural at the fixed R,L,N.

Integrate over the actual birth cohort. If rho_(t,a)(y) is the
Student/heat-observed ALIVE density, and rho_birth,a is the same
kernel applied to its birth position measure, then

    c_* rho_birth,a(y)<=rho_(t,a)(y)<=C_0 rho_birth,a(y),
    E[1_(t<tau)|U_t|^j Q_(delta,a)(y-Xi_t)]
                                  <=C_j' epsilon^j rho_(t,a)(y). (S9)

The denominator is positive at every y. Dividing proves the
EVERY-OUTPUT relative conditional moment theorem

    E[|V_t-v_*|^j | alive, Xi_t+Q-noise=y]
                                      <=C_j' epsilon^j.        (S10)

This is a conditional distribution of the alive measure, not a claim
that its future-conditioned process keeps the original compensator.
All dynamics and estimates were obtained before that division.

## 5. Arbitrary output weights, and the exact entropy implication

Since (S9) is pointwise, for EVERY nonnegative measurable output weight
A(y), without a rare-region mass loss,

    int A(y) E[1_(t<tau)|U_t|^2 Q_(delta,a)(y-Xi_t)]dy
       <=C epsilon^2 int A(y)rho_(t,a)(y)dy.          (S11)

In particular choose the density-dependent bounded entropy weight
`A(y)=w_kappa(rho_(t,a)(y))`. Then the previously unproved premise
F21 is now available for this observation:

    M2_w<=C epsilon^2 R_w,                           (S12)

uniformly in kappa and in the additional spatial heat age a.

The physical transport/Fisher argument of the cited entropy note
depends only on a current-position convolution, on common auxiliary
spatial heat, and on the scalar velocity Gaussian/Bessel observation.
It does not require that the BASE spatial kernel be Gaussian. Thus
F9--F17 hold with Q_(delta,a) here. At m epsilon squared=1, they and
(S12) give, along any positive auxiliary heat speed A_0,

    d/dt H(t,a(t))+(A_0/2)D_aux(t,a(t))
       <=C_R[epsilon^2/A_0+epsilon^(-sigma)]R_w(t,a(t))
       <=C_R[epsilon^2/A_0+epsilon^(-sigma)]H(t,a(t)),
    a'(t)=A_0>0.                                    (S13)

The literal large-mark exit contribution is included through F17.
This is a RELATIVE bounded-entropy ledger, with no additive total-
mass error in (S13). For A_0=h epsilon^2 its Gronwall rate is C_R/h,
and the additional heat variance over time h is natural kinetic size.

## 6. Precise remaining limitations

The base Student blur is delta=L h epsilon. It remains present when
the additional Gaussian heat age decreases to zero. Equation (S13)
does not run auxiliary heat backward or remove that base blur. It
also concerns one h-long honest small-mark cohort. Repeated fresh
cohorts carry their genuine birth faces and the stated rate C_R/h.

KCS/MAL already use this polynomial-kernel/conditional-small-segment
mechanism for related moment and covariance assertions. The useful
current connection is the SAME original killed cohort, arbitrary
retained past, every-output upper moments uniformly through added
spatial heat, and their exact payment of F21 in the new bounded entropy.
An every-output lower posterior spread estimate for this killed
Student observation can be derived separately by a compact-mark
minorant, with truncated-generator and sending-kill bookkeeping.
It is not silently included in the upper-moment proof above.
