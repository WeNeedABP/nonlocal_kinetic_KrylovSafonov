# A small-power cap diagonal pays the entire frozen incoming heat

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **CTA34**.
Status: exact bounded-likelihood heat-gain comparison, its finite native
action consequence, and complete all-scale frozen incoming-heat
absorption. Independent audit requested. The actual residual matrix
history and the full native fine/coarse diagonal still require their
separate proofs; no unrestricted target resolution is claimed.

## 1. Inputs and the exact cap

FCH34, `root_finite_common_channel_height_contraction.md`, exact
**1ca0462642aaafe0772c3341afc44a5672f9162f**, keeps the actual common
Gaussian branch on the unchanged original law. BOTH branch Q clocks
are revealed, their endpoints are hidden, and only the residual clock
builds the observation covariance. Its full finite action is

    A_G=E_G^+-E-D_G=B_G+C_G>=0.                       (CTA1)

This source was read completely at v1, its complete v2 diff checked,
and audited in `challenge_audit_finite_common_channel_contraction.md`,
exact **c1243cc7d005a0ec8bdc1ea700dbf1f17cb337a1**.

FCI34, `root_finite_gaussian_action_tempered_heat_gain.md`, exact
**9e2ed469c5f29797b93a8f265f149d08d5ff6035**, was read completely and
its scalar Young proof reconstructed independently. For

    F(u)=u^(-p), p>0, eta=1/(p+1),
    a_i=K_C*(F(u_i)mu), e=sqrt(a0 a1), E=int e,
    b_i=e^(1-eta) a_i^eta,

it proves

    A_G >=(p+1)[H(G_*b0,G_*b1)-E].                   (CTA2)

The densities a_i use the SAME incoming parent mu and the SAME
Gaussian observation K_C of actual covariance 2C. Assume the actual
finite cap

    1<=u_i<=U<infinity.                              (CTA3)

Then U^(-p)<=a0/a1<=U^p wherever the common carrier is positive.
In the native concave height cap, U=1+tau M is sufficient. No density
assumption on the physical incoming law is needed.

## 2. Tempering preserves a definite fraction of every common-channel gain

Let P be ANY common positive mass-preserving channel on the observed
densities. It may in particular be convolution in a fixed velocity
direction. Define

    Gain_P(a)=H(Pa0,Pa1)-H(a0,a1)>=0,
    Gain_P(b)=H(Pb0,Pb1)-H(b0,b1)>=0.

Under CTA3,

    Gain_P(b)>=c_(p,U) Gain_P(a),
    c_(p,U)=eta^2 U^(-p(1-eta))
           =eta^2 U^(-p^2/(p+1)).                   (CTA4)

The estimate has NO additive E error. That distinction matters for
the infinite small-mark rate.

### Proof at one receiving output

Put t=(1/2)log(a0/a1), so a0=e exp(t), a1=e exp(-t),
and |t|<=(p/2)log U. At an output with Pe>0 normalize the ORIGINAL
channel's e-weighted incoming measure to a probability rho. For
0<=lambda<=1 set

    L_lambda=[E_rho exp(lambda t)
                         E_rho exp(-lambda t)]^(1/2).

Then

    sqrt((Pa0)(Pa1))=(Pe)L_1,
    sqrt((Pb0)(Pb1))=(Pe)L_eta,
    L_lambda^2=E_(rho x rho) cosh(lambda(t-t')).       (CTA5)

The last identity symmetrizes two independent draws from this SAME
conditional channel. The oscillation obeys |t-t'|<=p log U.

For every real x and 0<=eta<=1,

    cosh(eta x)-1
       >=eta^2 exp[-(1-eta)|x|](cosh x-1).           (CTA6)

Indeed cosh x-1=x^2 int_0^1(1-r)cosh(rx)dr, while
cosh(eta r x)>=exp[-(1-eta)|x|]cosh(rx). Applying
CTA6 to CTA5 yields

    L_eta^2-1>=c_(p,U)(L_1^2-1).

Since 1<=L_eta<=L_1, division by L_eta+1<=L_1+1 gives
L_eta-1>=c_(p,U)(L_1-1). Multiply by Pe and integrate
the output. Mass preservation gives int Pe=E, proving CTA4.
Zero-carrier outputs contribute zero. Finite cap and finite feature
mass justify the disintegrations and integrals directly.

## 3. The full finite physical action controls untempered heat gain

Combining CTA2 and CTA4 gives the exact finite-channel estimate

    A_G>=chi_(p,U) Gain_G(a),
    chi_(p,U)=(p+1)c_(p,U)
             =eta U^(-p^2/(p+1)).                   (CTA7)

Thus the SAME complete source action, with its genuine receiving
heights and base first variation, controls the ordinary heat gain of
the ORIGINAL frozen feature populations. Neither the full B_G nor
C_G is also spent separately unless its allocation is split.

The exponent p^2 log U is the relevant cap dependence. Merely taking
p small at a fixed unbounded cap would not justify CTA7 uniformly.
For fixed p>0, chi_(p,U) tends to zero as U tends to infinity.

## 4. The exact all-scale incoming debit

Let the original common Gaussian branch be

    G_Q=N(0,c_-Q I),
    nu_a(dQ)=c_a Q^(-1-a)dQ,   a=sigma/2 in (0,1),

with actual rate c nu_a, 0<c<=1/2. The residual rate is
(1-c)nu_a. At its physical incoming frame, keep the PRE heights and
PRE physical parent frozen. If the base observer has covariance 2C
and its residual mirror has heat matrix bQ DD^T, the EXACT incoming
frame loss is

    Heat_in(Q)=E_(C+bQ DD^T)(u)-E_C(u)
              =Gain_(P_(2bQ))(a),                  (CTA8)

where P_l is convolution of actual increment covariance l DD^T.
This is the incoming heat debit retained before its older risk-log
upper bound. It is not an arithmetic bridge population and is not
being replaced by one.

Apply the exact scale change Q'=(2b/c_-)Q only to this NONNEGATIVE
heat gain. The stable mark measure gives

    int Heat_in(Q)nu_a(dQ)
       =(2b/c_-)^a int Gain_(G_Q')(a)nu_a(dQ')
       <=(2b/c_-)^a chi_(p,U)^(-1)
                                      int A_(G_Q')nu_a(dQ'). (CTA9)

This identity is pointwise in the SAME past conditional parent and
future residual base observer. No signed physical generator is
rescaled. A current residual insertion and a current common Gaussian
insertion have the same base parent/covariance in FCH's experiment,
and the latter's observer excludes its own Q. Thus their original
Palm averaging permits CTA9 with their stated rates:

    (1-c) int Heat_in(Q)nu_a(dQ)
       <=zeta c int A_(G_Q)nu_a(dQ),                (CTA10)

provided

    zeta=[(1-c)/c](2b/c_-)^a chi_(p,U)^(-1).        (CTA11)

Every time/age weight common to these terms can then be integrated
without changing this pointwise inequality. No conditional action
is factored from a random clock shape. All mark integrands in this
comparison are nonnegative, so finite bands pass by Tonelli/monotone
convergence, including extended values. At the finite classical
positive-lag stage the preceding FCH localization supplies finiteness.

For example, if chi_(p,U)>=1/2, the fixed structural choice

    2(1-c)(2b/c_-)^a <= c/4                         (CTA12)

makes zeta<=1/4. Impose this together with the existing residual
matrix/bridge restrictions on b. This spends at most one quarter of
the Gaussian action and absorbs the ENTIRE frozen incoming heat,
without a risk-log history, a future-clock inverse moment, or a
square-root capacity estimate.

## 5. The resulting exact finite rectangle

Return to the pre-upper-bound version of FCH13, whose incoming frame
debit is the exact Heat_in integral CTA8. One cannot replace an
already displayed upper bound by a smaller quantity using algebra
alone; here the exact frame identity supplies that preceding version.
Using CTA10 there gives

    [1-(gamma+c0)R] C_coarse^psi+A_initial
       +c_F I_res^psi+eta_p S_res^psi+B_res^psi+R_phys^psi
       +(1-zeta)c A_G^psi
      <=F_fine^psi+(M_pair,M R/2)exp(-gamma T)
                    +(Delta_R/4)H_res,act^psi+Exit_M. (CTA13)

All terms are those of the BOTH-clocks-revealed/residual-observer
experiment; A_G=B_G+C_G. There is no frozen incoming risk-log term
in CTA13. The actual residual matrix history remains, with its exact
source/carrier dependence. The unused fraction of A_G remains
available, but it has not already paid that second history.

## 6. A cap/power diagonal that keeps CTA12 uniform

This paragraph proves the parameter facts, not all native boundary
estimates. Put L=log(1/alpha), fix K>1 and 1/2<beta<1, and choose

    p_alpha=L^(-beta), M_alpha=alpha^(-K),
    U_alpha=1+tau M_alpha,   tau>0 fixed.            (CTA14)

As alpha tends to zero,

    p_alpha log U_alpha -> infinity,
    p_alpha^2 log U_alpha ->0,
    U_alpha^(-p_alpha)->0,
    chi_(p_alpha,U_alpha)->1.                       (CTA15)

Also alpha M_alpha tends to infinity, so the concave cap does not
flatten heights of order 1/alpha: rho_(M_alpha)(C/alpha)/(C/alpha)
tends to one for fixed C>0. For 0<p<=1 the exact uniform feature cap
error is at most (1+tau M)^(-p), which tends to zero on CTA14.
Consequently CTA12 can be imposed with ONE fixed structural b for
all sufficiently small alpha.

This uses a NEW diagonal: take the classical index to infinity at
each fixed alpha,p_alpha,M_alpha and positive fine lag, then send
alpha to zero with the declared parameters. It does not use the
older limit M to infinity at fixed positive p, which destroys the
uniform coefficient in CTA7. True exits must be removed at each
fixed capped stage before the alpha limit. In particular the old
fixed-p absolute-history summability is not available automatically.

The fine native observer must be chosen sufficiently small that its
actual height-pair gap is of order 1/alpha; at a merely fixed spatial
scale the p_alpha power tends to zero and would not give a vanishing
feature. The root's separate native diagonal audit is responsible for
that boundary, the true receiver tails and the coarse lower bound.
The exact new conclusion of this note is CTA13 with the uniform
incoming-heat allocation, not an unproved complete target theorem.
