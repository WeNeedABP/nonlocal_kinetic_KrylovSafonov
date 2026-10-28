# The conditional NVC estimate retains history, but has no automatic entropy sign

Date: 2026-10-28. Author: /root/label_rigidity.
Status: exact consequences of the audited NVC estimate and a scoped obstruction.
Inputs read in full: natural_scale_weighted_covariance_coercivity.md (NVC),
entropy_approximation_kinetic_endpoint_segregation.md (KES), and the explicit
preterminal analysis label_rigidity_kes_preterminal_density.md (KPD).

## PCR1. Conditional matrix renewal and two-sided mass comparison

Use exactly NVC's bounded-jump d=1 setting with 1<sigma<2, 1<p<sigma,
delta=epsilon^sigma, r=delta epsilon, s=t-delta, and its weights W,phi_r.
For fixed y set

    a_s(y)=W(V_s)phi_r(y-X_s-delta V_s),
    m_j(y)=E[W(V_t)V_t^j phi_r(y-X_t)|F_s],   j=0,1,2.

All quantities are finite and a_s,m_0 are strictly positive. NVC4.5 and
NVC3.3 imply, with structural c,C>0,

    c a_s <= m_0 <= C a_s,                              (PCR1.1)
    [[m_0,m_1],[m_1,m_2]]
      >= c a_s { (1,V_s) tensor (1,V_s)
                             +epsilon^2 e_2 tensor e_2 }. (PCR1.2)

The lower mass comparison follows by dividing NVC4.5 by b^2 and sending
|b| to infinity. The full matrix inequality follows by multiplying its
quadratic in (V_t-b) by an arbitrary scalar square; vectors with second
component zero follow from the mass limit.

At EACH FIXED deterministic pair (s,t), these statements can be chosen
simultaneously for all y and all quadratic test vectors. No simultaneous
null-set assertion for uncountably many physical times or stopping times
is made. First take rational y and b on one conditional-probability-one
set, then use continuity of phi_r and its bounded score for conditional
moment continuity in y, and polynomial continuity in b. The weights
W,VW,V^2W are bounded for m>=1, so these continuity extensions have bounded
conditional dominating functions. Consequently an F_s-measurable b may
also be substituted in NVC4.5; no uncountable exceptional-set assumption
is needed.

For the child law reweighted by W(V_t)phi_r(y-X_t), conditionally on the
entire past F_s, let mu_s^y and Var_s^y denote its velocity mean and variance.
Putting b=mu_s^y in (PCR1.2) gives the genuinely fresh conditional bound

    Var_s^y(V_t)
       >= (c/C)[(V_s-mu_s^y)^2+epsilon^2].                (PCR1.3)

Thus NVC retains fresh velocity uncertainty EVEN AFTER the noisy child
position is observed and the whole past is known. It is substantially
stronger than a covariance produced by mixing unrelated ballistic histories.

## PCR2. The exact history and binary-label comparison

The posterior distribution of F_s under the child observation has density
m_0/E m_0 with respect to the original past distribution. The corresponding
ballistic-parent observation has density a_s/E a_s. Equation (PCR1.1)
shows that these two posterior-history laws have Radon--Nikodym ratio
between c/C and C/c. This is a comparison at the stated noise scale,
not at zero noise.

Let I be ANY F_s-measurable binary tag, in particular a conserved initial
tag. Define its unnormalized noisy child and ballistic-parent densities

    p_i(t,y)=E[1_(I=i) W(V_t)phi_r(y-X_t)],
    q_i(t,y)=E[1_(I=i) W(V_s)phi_r(y-X_s-delta V_s)].

Multiplication of (PCR1.1) by the initial tag gives c q_i<=p_i<=C q_i.
The overlap function H(a,b)=ab/(a+b), with H(0,0)=0, is increasing in each
argument and homogeneous of degree one. Therefore the SHARP direct
comparison supplied by these constants is

    c H(q_0,q_1) <= H(p_0,p_1) <= C H(q_0,q_1).           (PCR2.1)

The same is true for min(a,b) and the homogeneous binary Shannon entropy.
After integration in y this compares the actual UNNORMALIZED W-weighted
noisy binary risks. If each weighted law is normalized to a probability,
its total weight also changes between parent and child; the corresponding
comparison constants become c/C and C/c.
Thus a small child spatial-label trace forces a small ballistic-parent
trace at the natural kinetic scale. There is no claim that it forces
mixing of the two histories.

An equivalent quadratic-test form, for any deterministic real a,b, is

    E[W(V_t)phi_r(y-X_t)(a+bV_t)^2|F_s]
       >= c a_s(y)[(a+bV_s)^2+epsilon^2 b^2].             (PCR2.2)

For a smooth deterministic scalar u(t,y), one may substitute
a=partial_t u(t,y), b=partial_y u(t,y). This retains the parent material
derivative square together with the new spatial-gradient term. It is
the exact renewal information lost by using only the unconditional
covariance corollary.

## PCR3. Why a generic time-entropy monotonicity is false

There can be no assertion from NVC alone that the zero-noise spatial
posterior entropy of an arbitrary conserved initial tag is nondecreasing.
Take the actual KES pair, mix its two laws using a fair initial tag I,
and suppress jumps |w|>R by NVC7's bounded likelihood. The likelihood has
conditional mean one given the initial sigma algebra, so the common smooth
product initial phase law and the fair tag are preserved. In particular

    I is independent of (X_0,V_0),   H(I|X_0)=log 2.

The changed law is absolutely continuous with respect to the original
mixed KES law, so its two endpoint carriers remain disjoint and

    H(I|X_T)=0.

Its velocity dynamics satisfies exactly NVC's truncated lower and upper
bounds, including the conditional renewal estimate throughout its interval.
Thus all these actual dynamic estimates coexist with increasing spatial
information about the tag. This rules out a generic posterior-entropy sign
or a one-step mixing conclusion for arbitrary tags. It does not contradict
an implication that additionally uses exact spatial visibility at ALMOST
EVERY time, which this KES example lacks.

For precision, the latter preterminal assertion after suppression is not
inferred from absolute continuity of the path change alone. In the explicit
KES lift, Delta V_u=Delta Y_(tau(u))/(T-u), and its coefficient is
khat_b(Y_(tau(u))+NP,(T-u)w)=khat_b(Y_(tau(u)),(T-u)w) by periodicity.
Both the no-big-jump event and the compensating likelihood therefore depend
only on the unshifted Y path, independently of the initial velocity v and
the integer N conditional on r. The KPD sampling formula survives with
the reweighted Y law. Its unshifted kinetic lift has the bounded-jump
stable lower bound, whose tagged full support follows from the finite
packet argument in NVC7. KPD4 then again gives strictly positive
preterminal spatial densities for both tags. Thus the suppressed pair
still lacks exact spatial-label visibility on every preterminal interval.

## PCR4. Exact remaining mathematical step

For an LSP label, the posterior risk vanishes at zero spatial noise
for almost every physical time, in the exact dt x P sense. PCR2 propagates
this near-perfect visibility to the
ballistic-parent observation, and PCR1 gives fresh conditional velocity
variance in the same observed cell. Neither conclusion by itself supplies
a signed temporal dissipation law. The point requiring proof is an
estimate combining the parent material-derivative term in (PCR2.2) across
physical times with the exact conserved spatial label.

Replacing that estimate by the unconditional observed covariance is
invalid, as the free SOC example shows. Replacing it by generic entropy
monotonicity is also invalid, by PCR3. No such closing estimate is claimed
here, and no arbitrary Borel trace or coefficient-regularity assumption
has been inserted.

