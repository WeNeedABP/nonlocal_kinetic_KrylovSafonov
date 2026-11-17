# Ordinary fixed-gap affine pressure: an actual-law failure of linear risk payment

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **OAF26**, version 2, with explicit birth-likelihood normalization.
Status: complete candidate conditional on the separately frozen HVL26
semigroup theorem. It is an ordinary positive-age one-color calibration.
It is NOT a counterexample to the Holder target or to nondegenerate
native two-color communication.

## 1. Same actual law and exact assertion

Fix d=1 and 3/2<sigma<2, so P_*=1+2sigma>4. Use ONE original row
q=1 for every D, relative to nu(dw)=|w|^(-1-sigma)dw, and its complete
conservative natural law with

    g(v)=c_g<v>^(-1-sigma),   eta=g^2/int g^2.

Start at time zero with a fixed compactly supported spatial
probability and independent eta velocity. All natural drift and
receiving marks remain. Write mu_t for this actual ordinary law.

Observe the ACTUAL law at the fixed positive time t_0=1 through
raw Euclidean position noise Y=X_1+epsilon_0 Z, with a fixed positive
Student width epsilon_0 small enough for MAL's buffered floor.
This width does not depend on D.

Choose the same smooth 0<=Phi<=1 as in RFP: supported in (1.5,2.5)
and equal to one on [1.75,2.25]. Let U_D be the actual bounded
backward harmonic field at time one for either

    Phi(X_2/D),

or the fixed time-averaged spatial reward

    10 int_2^(2.1) Phi(X_s/D)ds.

The future gap is fixed and positive. The immutable bit is I=0.
The law, generator, initial measure and observation are all unchanged
as D varies.

At time one, form the EXACT zero-ridge conditional affine predictor

    F_D(Y,V)=a_D(Y)+b_D(Y)V,
    e_D=U_D(1,X_1,V_1)-F_D(Y,V_1),
    vbar(Y)=E[V_1|Y].

Let

    R_D=E e_D^2,
    M_D=E[e_D^2 |V_1-vbar(Y)|^2].

Then, for all sufficiently large D,

    c D^(-P_*) <=R_D<=C D^(-P_*),
    M_D>=c D^(2-P_*),           M_D<infinity.        (OAF1)

In particular

    M_D/R_D >= c D^2 ->infinity.                    (OAF2)

This disproves a generic ordinary-law bound M<=C R from the listed
premises, even at one fixed observation width, with a genuine
fixed-gap future spatial harmonic field and finite fourth moments.
It does NOT establish a comparison involving the retained damping
E[b^T Gamma_Q(V)b], which remains a separate ordinary-law question.

## 2. Actual joint phase minorant, with no posterior denominator

Use the original additive symmetric stable law with initial velocity
r=g/int g and the same compact initial X. Define the birth-likelihood
normalization a_g=int r(v)g(v)dv=(int g^2)/(int g). No identification
with a selected physical reset rate is needed. The exact product-born
ground likelihood is

    dP^g/dP |F_1
      =[g(V_1)/a_g] exp(-int_0^1 (L_1g/g)(V_s)ds).

The ground potential is bounded. Hence, as measures of terminal phase,

    mu_1^g(dx,dv)>=c g(v) mu_1^orig(dx,dv).          (OAF3)

This inequality retains the complete original path and its endpoint
ground factor; it does not replace the natural dynamics.

Split the ORIGINAL additive stable velocity into its compensated
marks of size <=1, denoted S, and its independent finite Poisson
marks of size >1. Restrict to exactly one >1 mark w at time tau in
(0,1). The exact joint mark/time measure is

    e^(-lambda_1) 1_(|w|>1)|w|^(-1-sigma) dw dtau,

where lambda_1=int_(|w|>1)nu(dw). Choose a fixed M so the event
|V_0|<=M and sup_(s<=1)|S_s|<=M has positive probability.
The bounded small-jump martingale has finite quadratic variation,
so such an M exists. This event is independent of the large
Poisson mark and time.

Condition on any initial point and small path in that event.
There are bounded constants C_x,C_v, independent of tau,w,D, such that

    X_1=C_x+(1-tau)w,
    V_1=C_v+w.

Here C_v=V_0+S_1 and
C_x=X_0+V_0+int_0^1 S_s ds. The EXACT Jacobian of the map
(tau,w) -> (X_1,V_1) has absolute value |w|.

Fix

    J_x=[0.24,0.26],
    I_1=[0.38,0.42],
    I_2=[0.58,0.62],
    I_3=[1.72,1.78].

For x/D in J_x and v/D in any I_j, the inverse age is

    1-tau=(x-C_x)/(v-C_v)= (x/D)/(v/D)+O(1/D).

All these ratios lie in one fixed compact subinterval of (0,1).
For large D, therefore, the inverse (tau,w) is admissible,
w>1 and w is comparable to D, uniformly over every conditioned
bounded initial/small path. The pushed original density is at least

    c D^(-2-sigma)

on EACH of these terminal phase rectangles. Integrating the
fixed positive conditioning event preserves that lower bound.
Multiplication by g(v)>=c D^(-1-sigma) in OAF3 proves the actual
ordinary joint-density minorant

    mu_1^g(dx,dv)
       >=c D^(-P_*-2) 1_(x/D in J_x,
                              v/D in I_1 union I_2 union I_3) dx dv.
                                                               (OAF4)

This is a positive submeasure of the SAME actual ordinary law.
The full law need not be replaced by this component. There is no
conditional-density upper bound, weak-limit substitution, or
independence assumption between ordinary X_1 and V_1.

## 3. Uniform actual future reward values on the three blocks

Use the separately frozen HVL26 theorem,
b4cb41e42319580b8af56a9bf74a7d56f3054fe2, in exactly its uniform
compact initial-phase form. With

    kappa=(int g)/c_g,

it gives at time one for the terminal reward

    U_D(1,Dz,Du) ->
      F(z,u)=E Phi(z+(1 wedge tau)u),
      tau exponential of rate kappa,               (OAF5)

uniformly for z in J_x and u in the three fixed intervals.
For the averaged reward use the corresponding average over elapsed
times s in [1,1.1]. The proof below uses only the following common
consequences.

On I_1 union I_2 every limiting trajectory remains below 1.5
through the entire relevant reward interval:
z+1.1u<=0.26+1.1(0.62)<1.5. Thus its limiting reward is ZERO.

On I_3, for every z in J_x and every elapsed reward time
s in [1,1.1],

    1.75<z+s u<2.25.

On the event tau>1.1 the whole reward interval is therefore on
the plateau. The limiting reward is at least exp(-1.1 kappa)>0.
The terminal reward has the same lower bound.

Consequently there is a fixed c_0>0 and a sequence eta_D->0 such
that, uniformly on those actual scaled rectangles,

    0<=U_D(1,Dz,Du)<=eta_D,      u in I_1 union I_2;
    U_D(1,Dz,Du)>=c_0,          u in I_3.             (OAF6)

No future terminal velocity payoff has been used: both fields
come from genuine future SPATIAL rewards with fixed gaps.

## 4. Uniform nonaffinity, including an arbitrary pressure center

Here is the elementary finite-interval lemma used for the actual
posterior optimizer. For functions f with 0<=f<=eta on I_1,I_2
and c_0<=f<=1 on I_3, with eta sufficiently small, there is c>0
such that for EVERY a,b,z_0 in R,

    sum_j int_(I_j) |f(u)-a-bu|^2du >=c,             (OAF7)
    sum_j int_(I_j) |u-z_0|^2|f(u)-a-bu|^2du >=c.   (OAF8)

For OAF7, the positive Gram matrix of (1,u) on the two separated
low intervals controls a^2+b^2 by the squared affine function
there. If that coefficient norm is not small, the low intervals
force a fixed error after eta is chosen small. If it is small,
the affine function stays below c_0/2 on the third interval and
that interval forces a fixed error.

For OAF8 choose fixed delta>0 smaller than one quarter of the
length of EVERY I_j. Remove |u-z_0|<delta from each interval.
Each retained set has at least half the original interval length.
The two separated retained low sets still have a uniform positive
affine Gram constant, independently of z_0: their measures are
bounded below and their separation is fixed. The preceding
two-case argument therefore gives a fixed unweighted error on
the retained sets. Multiplication by |u-z_0|^2>=delta^2 proves
OAF8. This proves the pressure statement for an ARBITRARY center,
not only for zero or a prescribed conditional mean.

The argument allows f to vary with any additional parameter,
provided the uniform upper/lower block bounds hold. This will
include the actual small observation shift.

## 5. Apply the minorant to the exact output-dependent affine fit

Restrict output positions to y/D in
J_y=[0.245,0.255] and actual observation shifts to |y-x|<=1.
For all large D these x satisfy x/D in J_x. The fixed-width
Student density is bounded below on that shift interval.
Therefore OAF4 gives the positive observed joint submeasure

    c D^(-P_*-2) dx dv dy

on the stated x,y,v region, multiplied by the fixed positive
kernel lower bound.

For each fixed y and shift z=y-x in [-1,1], set

    alpha=a_D(y),     beta=D b_D(y),
    z_0=vbar(y)/D,    u=v/D.

The actual function
f(u)=U_D(1,y-z,Du) satisfies OAF6 uniformly. Apply OAF7--8 with
these EXACT coefficients and center, regardless of their values.
Integrate u over the three intervals, the observation shift over
[-1,1], and y over D J_y. The changes dv=D du and dy=D d(y/D)
cancel the D^(-2) in the phase minorant. Thus

    R_D>=c D^(-P_*),
    M_D>=c D^(2-P_*).

This step does not condition a weak limit on increasingly fine
outputs. It uses an actual density SUBMEASURE at each finite D,
and a deterministic uniform nonaffinity inequality for EVERY
possible current affine optimizer.

## 6. Upper risk and finite centered pressure

The affine predictor is an L2 projection, so

    R_D<=E U_D(1,X_1,V_1)^2
         <=E H_D^2<=E H_D,

where H_D is the chosen terminal or averaged future reward.
A positive reward requires the actual position to reach distance
comparable to D before time 2.1. Since initial X is compact,
the full product-born NML path tail gives

    E H_D<=C D^(-P_*).

This proves the upper half of OAF1. No source independence is used.

For completeness M_D is finite. At the fixed observation width,
MAL gives Sigma(Y)>=kappa_epsilon0>0. The exact affine coefficient
satisfies |b_D(Y)|<=C kappa_epsilon0^(-1/2), and
e_D=U_D-u_D-b_D(V-vbar). Consequently

    e_D^2|V-vbar|^2
       <=C[|V-vbar|^2+
                         kappa_epsilon0^(-1)|V-vbar|^4].

Conditional Jensen bounds its expectation by a fixed multiple
of 1+E|V_1|^4. This is finite because P_*>4. Thus the divergence
of M_D/R_D is a genuine finite-pressure comparison, not an
infinite-moment artifact.

## 7. Exact limitations and continuation

The target field is actual and harmonic before the fixed reward
strip. Its ordinary integrated quadratic work vanishes with the
remote reward probability; permitted fixed count weights also
vanish by the inherited bounded-martingale/PWW argument. The
immutable bit remains I=0, so there is NO nondegenerate two-color
coarse face.

OAF proves an ORDINARY positive-age failure of M<=C R under the
listed assumptions. It does NOT prove that the signed transport
current itself is large, and it does NOT bound or compare the
ordinary damping E[b^T Gamma_Q(V)b]. A physical cancellation or
a payment using that damping remains possible. No source is
relabeled as the ordinary law.

The original q=1 class has established regularity; this functional
calibration therefore cannot be read as a counterexample to the
Holder problem. Its purpose is to rule out one proposed pressure
closure from generic actual harmonicity, moments and covariance
coercivity alone.

Dependencies:
- HVL26 v1 b4cb41e42319580b8af56a9bf74a7d56f3054fe2:
  the actual uniform terminal/averaged spatial semigroup limit.
- NML v2 4e3c82f3e99140dcb5623cce6f500514d923e758:
  exact product-born likelihood and sharp actual path tails.
- MAL26 v2 339fb2fb8f461747a991a78c011f0af2b1660066:
  fixed-positive-noise covariance and regression legality.
- RFP26 v2 and AFP26 v1:
  preceding source-only calibrations, whose independence
  identities are deliberately NOT used under this ordinary law.

Root proposed the direct original one-mark density minorant and
the two-zero-block nonaffinity after the ordinary excursion probe.
Challenge supplied the exact Jacobian, centered-pressure trimming
lemma and complete same-output affine lower bound. The need for
an actual minorant, rather than weak conditional convergence,
was retained throughout.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.


## Version history

Version 1 is preserved as 556f0a9b78cdec60cd53a5e9eb0cec7b12cebc1f.
Version 2 explicitly defines a_g=(int g^2)/(int g) in the birth
likelihood and replaces the potentially ambiguous symbol a_* there.
No physical reset-rate identification is used. All proofs and
conclusions are unchanged.
