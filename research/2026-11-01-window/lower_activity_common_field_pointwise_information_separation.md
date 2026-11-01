# Actual common-field raw/noisy information separation at one terminal time

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: complete conditional corollary of JFG; JFG is under independent
review. No positive-time occupation carrier or target counterexample
is asserted. This demonstrates that a POINTWISE-in-terminal raw-channel
cap is too strong even for a common state field with stable lower activity.

Input: root_common_field_terminal_velocity_graph.md, Git blob
e973b8fb0552de721b62d9ef71ec494cabec2161. Its one fixed actual scalar
kinetic law has a deterministic Borel common state coefficient between
1/2 and 2, global increment-even stable bounds, and

    exp(i V_T)=b(X_T) almost surely                        (CIS1)

at one deterministic terminal time T. The circle-valued Borel function
b is fixed before the following selected channels are introduced.

## CIS1. A source history and two actual Gaussian marks

Choose arbitrary deterministic sequences r_j down to zero and a_j down
to zero, and set

    h_j=a_j r_j^sigma,       s_j=T-h_j>0.

No carrier at s_j is assumed. Retain the actual source history F_(s_j).
For each j select from the ORIGINAL jumps the finite Gaussian channel

    J_(r_j)(w)=kappa r_j^(-sigma) gamma_(r_j^2)(w),

using fresh independent thinning seeds. Since the original lower bound
holds for every w!=0, this untruncated Gaussian channel is dominated
uniformly in j for a fixed small kappa>0. Choose it below half the
stable lower row. The physical coefficient and unmarked law are
unchanged for every j. The selected clock has deterministic marked
intensity J_(r_j)(w)dw dt relative to the augmented physical filtration.

Condition on exactly one selected jump in each of

    (s_j+h_j/8,s_j+h_j/4],
    (s_j+3h_j/4,s_j+7h_j/8],

and no other selected jump before T. Its conditional probability is

    p(a_j)=exp(-kappa a_j)(kappa a_j/8)^2>0,

independent of the source history. Thus the source-history marginal
is unchanged by this conditioning. The two normalized marks G_1,G_2
are independent standard Gaussians, independent of that history and
of their admitted selected times tau_1,tau_2. There is no radial
truncation or approximate-independence error.

Set theta_i=(T-tau_i)/h_j, e=(theta_1,theta_2)/|theta|, and

    A_j=e_1 G_1+e_2 G_2,
    B_j=-e_2 G_1+e_1 G_2,
    c_j=e_1-e_2>=c_*>0.

Retain the visible label

    L_j=(source history,theta_1,theta_2,A_j).

Then B_j is exactly standard Gaussian and independent of L_j. In
particular this retains more past information than the phase-only
source label, but no future hidden mark is inserted into L_j.

## CIS2. Conditional remainder bounds retain the rare-event probability

Subtract the selected jumps from the original velocity and call the
remaining increment from s_j to T U_j. Call its time integral R_j.
The finite-clock orthogonality argument in TGI2 preserves the actual
remaining compensated jump identities even after the COMPLETE selected
clock, including both marks, is revealed. Therefore

    P(|U_j|>r_j z |source history,complete selected clock)
                                      <=min(1,C a_j z^(-sigma)),
    P(|R_j|>h_j r_j z |source history,complete selected clock)
                                      <=min(1,C a_j z^(-sigma)). (CIS2)

The remaining row may respond to the past selected marks; it is not
frozen. These estimates hold under full clock conditioning before
averaging any marks. They do NOT acquire an artificial factor
p(a_j)^(-1) from the rare selected event.

Writing x=X_(s_j), v=V_(s_j), the exact physical endpoint identities are

    V_T=v+r_j[(e_1+e_2)A_j+c_j B_j]+U_j,

    X_T=x+h_j v+h_j r_j |theta| A_j+R_j.             (CIS3)

The deterministic terminal graph CIS1 holds almost surely under the
original law, so it continues to hold after this positive-probability
selected-clock conditioning and after disintegration over source
history. No source-carrier return argument is needed.

## CIS3. Unwrap the terminal graph and recover the hidden Gaussian

For v real and zeta on the unit circle define the Borel unwrapping map

    unwrap(v,zeta)=v+Arg(zeta exp(-iv)),

where Arg has values in [-pi,pi). It equals a real w with exp(iw)=zeta
whenever |w-v|<pi. Set

    Bhat_j=[(unwrap(v,b(X_T))-v)/r_j-(e_1+e_2)A_j]/c_j.

This is a measurable function of L_j and the exact spatial endpoint
only. Its definition does not observe terminal velocity. The Gaussian
selected increment in CIS3 tends to zero in probability as r_j does;
the remaining increment obeys CIS2, or its unscaled stable upper
bound. Hence

    P(|V_T-v|>=pi)->0.

On its complementary event, CIS1 gives

    Bhat_j-B_j=U_j/(r_j c_j).

Consequently, for every fixed eta>0,

    P(|Bhat_j-B_j|>eta)
       <=P(|V_T-v|>=pi)+C a_j(c_* eta)^(-sigma)->0.  (CIS4)

There is no boundedness restriction on the incoming velocity: the
retained v is used to choose the correct representative of the circle
value, and only the smallness of its future increment is needed.

For every fixed integer m, quantize B_j into m equal-Gaussian-mass
intervals. Its conditional entropy given L_j is exactly log m. CIS4
and Gaussian continuity at the finitely many quantizer boundaries make
the decoded error tend to zero. The finite-alphabet entropy inequality
and conditional data processing therefore imply

    liminf_j I(B_j;X_T|L_j)>=log m.

Since m is arbitrary,

    I(B_j;X_T|L_j)->infinity.                         (CIS5)

The extended value infinity is allowed at individual j. No differential
entropy existence is assumed in this argument.

## CIS4. The matching positive-width channel has vanishing information

Let C be an independent standard scalar Cauchy variable and define

    X_T^(delta)=X_T+delta h_j r_j C.

Its visible center in CIS3 is L_j-measurable. The second bound in CIS2
remains valid after averaging the unrevealed B_j. Cauchy translation
entropy satisfies D(q(.-z)||q)<=C log(1+z^2). As in TGI8, comparison
with this unshifted noise law yields

    I(B_j;X_T^(delta)|L_j)
       <=E D(q(.-R_j/(delta h_j r_j))||q)
       <=C a_j delta^(-sigma).                      (CIS6)

The last integral is finite because
integral_0^infinity u^(1-sigma)/(1+u^2)du<infinity for 0<sigma<2.
Taking delta_j=a_j^(1/(2sigma)) gives

    delta_j->0,
    I(B_j;X_T^(delta_j)|L_j)->0,
    I(B_j;X_T|L_j)->infinity.                        (CIS7)

Thus the raw/noisy gap is realized by ONE actual common-field stable
kinetic law. It is not merely an arbitrary measurable endpoint channel,
a frozen-prior example, or a family of history-parameterized rows.

## CIS5. Why this does not close or refute the occupation gate

Every experiment above has the same distinguished endpoint T and its
source at T-h_j. JFG supplies a terminal graph at that ONE time. The
occupation-weighted TGI experiment instead integrates source time over
a set of positive ordinary occupation mass and requires carrier return
for those shifted endpoints. A singleton terminal time contributes
zero to that integral. CIS does not create a positive source measure
on a persistent carrier and does not contradict a genuinely
source-time averaged observation-stability estimate.

The precise inference now excluded is any universal estimate forcing
small raw information at every terminal time solely from the actual
common field, stable lower/upper compensators, and the two-mark
chronology. Even those facts permit CIS7. A viable proof must exploit
the positive-time/source structure that is absent here, or a different
strict entropy/current mechanism. The original Holder problem remains
unchanged and unresolved.
