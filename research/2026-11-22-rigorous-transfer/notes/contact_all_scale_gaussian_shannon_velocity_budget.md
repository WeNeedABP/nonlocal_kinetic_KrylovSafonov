# An all-scale Shannon velocity budget from an exact native classifier

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **GSV35-contact**.
Status: **proved auxiliary theorem; independent audit requested**.

An exact source classifier with finite full first-increment action pays
the Shannon uncertainty of Gaussian velocity observations at EVERY
scale, with the critical stable weight. It also pays the corresponding
Shannon Fisher integral, including the reciprocal binary ambiguity.
The theorem holds for every 0<sigma<2 and arbitrary singular source
measures. No implementation mesh or spatial observation is involved.

## 1. Statement and actual native scope

Let mu be a finite positive measure on (b,v,I), where b is any retained
base variable, v in R^d and I in {0,1}. It can include calendar time,
position and hidden row indices. Let X(b,v) be measurable in [0,1]
and suppose

    X(b,v)=I       at mu-almost every source.             (S1)

Write X_1=X, X_0=1-X. Thus X_I(b,v)=1 at the actual source.
Assume the full native receiving action is finite:

    D_X=int mu(db,dv,dI) int_Rd
              [1-X_I(b,v+w)] |w|^(-d-sigma)dw <infinity. (S2)

This is exactly int J1_X dmu at binary source values. It refers to
the original same-base receivers, not to a posterior field.

Let P_r be convolution in velocity with N(0,r^2 Id), r>0. Observing
(b,v+rZ), with Z a fresh standard Gaussian, define the two actual
output submeasures u_(i,r), their sum u_r, and their posterior
p_r=u_(1,r)/u_r. Densities in velocity are taken relative to any common
base marginal. Define the unnormalized Shannon uncertainty

    H_r=int u_r[-p_r log p_r-(1-p_r)log(1-p_r)].          (S3)

The zero-density conventions are the usual ones. Then

    int_0^infinity H_r r^(-sigma) dr/r <= C_(d,sigma) D_X. (S4)

Moreover, for the same actual posterior and carrier,

    int_0^infinity r^(2-sigma)
        int u_r |D_v p_r|^2/[p_r(1-p_r)] dr/r
                                         <= C_(d,sigma) D_X. (S5)

An identically pure fiber contributes zero. There is no normalization
by a color mass, no lower bound on either color's prior probability,
and no source moment assumption.

For the actual COL/SCP physical carrier, or its pooled physical and
auxiliary occupation, SCP35 supplies an exact saturated X and
D_X=O(alpha) for EVERY sigma<2. Thus S4--5 are O(alpha) on those
literal occupations. The first-increment finiteness for sigma>=1
comes from flatness and binary values at the original source. It is
not asserted for the Gaussian-smoothed native field.

## 2. The Gaussian log comparison

For any measurable 0<=f<=1, any v and any r>0,

    P_r[-log P_r f](v) <= -2 log P_(sqrt(2) r) f(v).     (S6)

Both sides may initially be infinite, with the standard extended
nonnegative interpretation. This is a particular reverse Gaussian
hypercontractive inequality. The short proof is included so its
orientation and constants do not depend on an unchecked import.

Let gamma be standard Gaussian measure and T_s its Ornstein--Uhlenbeck
semigroup, with generator Delta-z.D_z and correlation exp(-s).
Gaussian logarithmic Sobolev in this normalization is

    Ent_gamma(g^2)<=2 int |Dg|^2 dgamma.                  (S7)

One proof, first for smooth bounded positive functions, is the exact
entropy dissipation identity

    Ent_gamma(h)=int_0^infinity int |D T_t h|^2/(T_t h) dgamma dt.

The commutation D T_t h=exp(-t)T_t Dh and conditional Cauchy--Schwarz
bound its integrand by exp(-2t)int |Dh|^2/h dgamma. Integration gives
Ent_gamma(h)<=(1/2)int |Dh|^2/h; put h=g^2. Approximation gives S7
in the range used below. The entropy identity follows by differentiating
int T_t h log T_t h and then letting t increase to infinity.

Fix p_0=1/2 and set p(s)=1-(1-p_0)exp(2s), until
s_*=(log 2)/2, when p(s_*)=0. For g_s=T_s g, differentiation gives

    d_s[(1/p)log int g_s^p dgamma]
      =p'/p^2 * Ent_gamma(g_s^p)/(int g_s^p)
       -(p-1) * int g_s^(p-2)|Dg_s|^2/(int g_s^p).      (S8)

Here p'=2(p-1)<0. Apply S7 to g_s^(p/2). Multiplication by the
NEGATIVE p' reverses its inequality, so the right side of S8 is
nonnegative. Letting p decrease to zero yields

    int log T_(s_*) g dgamma
       >=2 log int sqrt(g) dgamma >=2 log int g dgamma, (S9)

where the last step uses 0<=g<=1. Take g(z)=f(v+sqrt(2)r z).
Since exp(-s_*)=1/sqrt(2), T_(s_*)g(z)=P_r f(v+r z).
Equation S9 is exactly S6. Replacing f by (f+epsilon)/(1+epsilon)
and taking epsilon down to zero justifies all possible zeros; a
preliminary OU smoothing removes any regularity assumption.

## 3. A sourcewise scale-doubling logarithm lemma

Fix v and f in [0,1] with

    int [1-f(v+w)]|w|^(-d-sigma)dw <infinity,
    f(v)=1.                                             (S10)

Then, putting a(r)=P_r f(v),

    int_0^infinity [-log a(r)] r^(-sigma)dr/r
       <=C_(d,sigma) int_0^infinity [1-a(r)]r^(-sigma)dr/r. (S11)

The point-value premise can equivalently be replaced by a(r)->1 at
zero. In the present setting that limit follows directly from S10:
the Gaussian density satisfies g_r(w)<=C r^sigma |w|^(-d-sigma),
so 1-a(r)<=C r^sigma times the finite integral in S10.

The Gaussian pointwise scale comparison gives

    a(2r)>=2^(-d)a(r).                                  (S12)

For a fixed r_0 in [1,2), write a_j=a(2^j r_0), j in Z. If a_j>=1/2,
then -log a_j<=2(1-a_j). Otherwise let k<j be the last index with
a_k>=1/2. Such an index exists because a_j->1 as j->-infinity.
Then a_l<1/2 for k<l<=j, while S12 gives

    -log a_j<=log 2+(j-k)d log 2
               <=C_d sum_(l=k+1)^j (1-a_l).

Consequently in every case

    -log a_j<=C_d sum_(l<=j)(1-a_l).                     (S13)

In particular every a_j is positive. Multiply S13 by 2^(-sigma j)
and sum. Tonelli and the geometric tail sum give

    sum_j 2^(-sigma j)(-log a_j)
       <=C_(d,sigma) sum_l 2^(-sigma l)(1-a_l).

Integrate r_0 in [1,2) against r_0^(-sigma)dr_0/r_0. This proves
S11 with the full range of scales. No monotonicity of a(r) is assumed;
the last-crossing argument uses only S12 and the limit at zero.

Finally, nonnegative changes of order and Gaussian scaling give

    int_0^infinity [1-P_r f(v)]r^(-sigma)dr/r
       =c_(d,sigma) int [1-f(v+w)]|w|^(-d-sigma)dw.      (S14)

Indeed int_0^infinity r^(-1-sigma)g_r(w)dr
=c_(d,sigma)|w|^(-d-sigma). The integral is finite and positive
for w!=0. Thus S11 is a genuine sourcewise logarithmic improvement
of the elementary scale identity, not a logarithm applied after
averaging a possibly rare output event.

## 4. Proof of the Shannon budget

At each observed (b,y), use the probabilistic decoder

    d_r(b,y)=P_r X(b,y),       1-d_r=P_r X_0(b,y).

Conditional entropy is no larger than the crossentropy of this
particular decoder. Therefore

    H_r <= int mu(db,dv,dI) P_r[-log P_r X_I(b,.)](v)
         <=2 int mu(db,dv,dI)
                     [-log P_(sqrt(2)r) X_I(b,.)](v),  (S15)

where S6 supplies the second inequality. S1--2 imply S10 at
mu-almost every actual source. Integrating S15 against
r^(-sigma)dr/r, rescaling r once, and applying S11--14 sourcewise
proves S4. All changes of order use nonnegative quantities.

This proof retains the same source bit, the same base, the actual
Gaussian output and the original field X. The decoder is only a
test used to upper bound the true posterior entropy; no equation
or source estimate is assigned to that decoder.

## 5. Shannon Fisher at the same scales

For compactly supported finite velocity priors, positive Gaussian
smoothing and the heat product rule give

    d_r H_r = r int u_r |D_v p_r|^2/[p_r(1-p_r)].       (S16)

The factor r follows because the covariance is r^2 Id, so the
variance-time generator is (1/2)Delta. Standard positive-denominator
and binary-entropy regularizations justify pure fibers and tails.
One can also bound the instantaneous Fisher integrand by C_d M/r^2
using the Gaussian conditional score and Cauchy--Schwarz, so every
fixed positive-scale interval is legitimate.

The total mass M bounds H_r by M log 2. S4 and monotonicity in r
imply r^(-sigma)H_r->0 at zero, since its value is bounded by a
constant times the integral over [r,2r]. The infinity endpoint also
vanishes. Integration by parts in S16 therefore gives

    int_0^infinity r^(1-sigma)
         int u_r |D_v p_r|^2/[p_r(1-p_r)]dr
        =sigma int_0^infinity H_r r^(-1-sigma)dr.        (S17)

For a general finite prior, restrict its original velocities to
larger compact balls. S1 is preserved and its D_X is at most the
full D_X. The Gaussian output densities and their fixed-scale
derivatives converge to the original ones. Fatou passes the
nonnegative Fisher integral to the limit. This proves S5 without
any latent velocity moment assumption. The same procedure can be
performed after disintegrating the retained base.

## 6. Native use, provenance, and remaining obligation

SCP35, `contact_separated_label_posterior_and_two_direction_current.md`,
exact **b5c0031a012264a08b63ebb68981af038d1dc6cc**, audited at
**2596abbd9dc6c149b5977393496e55006f8f454b**, proves S1--2 with
D_X=O(alpha) on the actual physical and residual occupations for
all sigma. Its exact binary source plateau is indispensable here.

MVC35, `communication_multiscale_velocity_label_uncertainty.md`,
exact **d773f6fffdada4b9e295079f132b2c989c328c51**, audited at
**3822b45acec3b90019422600153bd1c8845630d7**, already proves the
all-scale Brier bound and the Student-observed rough current. The
new deduction here is the stronger GAUSSIAN SHANNON bound, through
S6 and the sourcewise doubling lemma, and its Shannon Fisher
consequence. The elementary Gaussian reverse-hypercontractivity
argument is classical and has been reconstructed above; it is not
claimed as a new Gaussian functional inequality.

The archived GFS27, exact **adc9aa6e42de48eff6a63cef9d885d074b34a745**,
concerns a different frozen two-spatial-atom/full-velocity-fiber
Shannon experiment. CVT, exact **13bc706e827e7d8beb5b1145b012e5d3974fbb93**,
is a Frostman/relative-entropy trace. NST29, exact
**a0fbac212c45452d907074e56c23cd70ff49eb03**, pays a particular
moving killed Shannon rectangle. Those sources were read and none
is substituted for this literal same-base velocity observation.

Neither S4 nor S5 controls a spatial derivative. The kinetic
horizontal current, true-removal terms over infinitely many scales,
and any change from velocity-only to a full-phase observer remain
separate obligations. In particular GOC35's global B log(M/B)
factor is not simply bounded by the Shannon uncertainty: ambiguity
may be concentrated on a very small output set. No such false
replacement is made here. The unrestricted target remains open.
