# Transported complementary caps have a quantitative full-history source obstruction

Date: 22 November 2026. Author: /root/original_communication.
Identifier: **BHF35**.
Status: proved auxiliary full-source obstruction, not a theorem for
general native fields.

## 1. Why this test is being recorded

TSL35, exact **655b82ee1bb8f417c61dbd4fc0791d13c7cedf3b**, has smooth
transported spatial caps with zero instantaneous velocity birth.
Its negative tilted-observer current is therefore a valid test of
instantaneous data. Its source at later times was explicitly left
outside the native fixed-horizon class.

The elementary estimate below quantifies that distinction. It uses
the COMPLETE future upper source at the actual spatial minima and
the full receiving lower row. No law, observed coefficient or
adjoint density is substituted. The same-point common-receiver
integration is an elementary stable potential estimate; no new
general nonkinetic regularity theorem is claimed.

## 2. Frozen profiles: exact H times t^sigma forcing

Let d>=1 and 0<sigma<2. Suppose two smooth spatial profiles satisfy

    0<=F_i(y)<=H,  max(F_0(y),F_1(y))=H,
    F_i(x_i)=0,  D=|x_0-x_1|>0.                              (H1)

Define full phase fields

    f_i(t,x,v)=F_i(x-tv),  0<=t<=T.                          (H2)

They obey Yf_i=0 identically for Y=partial_t+v.grad_x.
At t=0 all full velocity receiving increments vanish, as in TSL.
At t>0 and phase (x_i,0), each individual velocity increment from
the zero minimum is nonnegative. For ANY increment-even row
q_i(t,x_i,0,w)>=a>0,

    (L_(q_i) f_i+delta J_i)(t,x_i,0)
      >=(a+delta)t^sigma int F_i(y)
                         c_(d,sigma)|y-x_i|^(-d-sigma)dy,     (H3)

where delta>=0 and J_i=(1/2)int |delta_w^2 f_i|nu(dw).
This is a change of variables y=x_i-tw after using nonnegativity;
the rows may even be different in H3. All small and large marks
are retained.

Put c=(x_0+x_1)/2 and integrate the two right sides on B(c,D).
On that ball |y-x_i|<=3D/2 and F_0+F_1>=H. Thus

    sum_i (L_(q_i) f_i+delta J_i)(t,x_i,0)
                       >=c_* (a+delta) H (t/D)^sigma,        (H4)

with the explicit positive constant

    c_*=c_(d,sigma)|B_1|(3/2)^(-d-sigma).                     (H5)

Possible kernel singularities at x_i only improve this lower bound.
If each full upper source is at most C(t), then

    2 C(t)>=c_* (a+delta) H (t/D)^sigma.                      (H6)

In particular a uniform C_0 on [0,h] forces

    h<=D [2C_0/(c_*(a+delta)H)]^(1/sigma).                    (H7)

Exact zero birth at the initial calendar instant cannot extend over
a fixed positive horizon with a structural source as H tends to
infinity and the two spatial minima remain at bounded separation.

## 3. Time-varying transported profiles and the cumulative minimum debit

The same idea allows the profile itself to change. Let

    f_i(t,x,v)=F_i(t,x-tv),
    0<=F_i(t,.)<=H,  max(F_0(t,.),F_1(t,.))=H.                (H8)

Assume the fixed classical profiles have attained minima

    m_i(t)=min_y F_i(t,y),

and the usual minimum-envelope regularity on the finite strip.
For example it suffices that the minima below H occur in one fixed
compact and that the profiles and their first time derivatives are
bounded there. Choose minimizing points xi_i(t), with

    |xi_0(t)-xi_1(t)|<=D_*                                   (H9)

at almost every time under consideration, for one fixed D_*>0.
No regularity of the minimizing selections themselves is needed.

In this cumulative statement assume C(t)>=0 is integrable on the
finite strip, as for the DCC source bounds. At almost every relevant
time, partial_t F_i(t,xi_i)=m_i'(t).
Also Yf_i=partial_t F_i(t,x-tv). Since the velocity receiver
again ranges over the whole spatial profile, every increment from
xi_i is nonnegative. Each upper source

    (Y+L_(q_i))f_i+delta J_i<=C(t)                            (H10)

therefore gives m_i'<=C(t). Writing m=m_0+m_1 and
A_h=int_0^h C(t)dt, we have

    m(t)<=m(0)+2A_h=:B_h,  t<=h.                             (H11)

Apply the common-receiver argument on the ball of radius D_*
about the midpoint of the two minima. Its kernel lower bound uses
|y-xi_i|<=3D_*/2, while the sum of the two subtracted receiving
profiles is at least H-m(t). Hence the FULL source implies

    m'(t)+c_*(a+delta)D_*^(-sigma)t^sigma[H-m(t)]
                                                       <=2C(t). (H12)

If B_h<=H/2, integration, m(h)>=0 and H11 yield

    [c_*(a+delta)H/(2(sigma+1)D_*^sigma)] h^(sigma+1)
                                                   <=m(0)+2A_h. (H13)

Thus bounded initial minima and bounded accumulated source forbid
a fixed h,D_* as H tends to infinity. If m(0)=0 and C<=C_0,
H13 again implies a bound of the form h<=C D_* H^(-1/sigma).

If the two minimizing points coincide while H-m(t)>0, H8 already
contradicts that coincidence, since their minimum sum at one point
must be at least H. Thus no zero-distance exception is hidden in
the common-ball argument.

This cumulative version retains the actual negative minimum
variation: it is contained in m(0)-m(h), not assumed absent.
It is the same elementary minimum-envelope bookkeeping as GMT/MNN,
now with an explicit lower receiving term forced by H8.

## 4. Exact application and limitation

The transported profiles used by TSL satisfy H1--2 with D equal to
the distance between any selected opposite-color plateau atoms.
Their initially zero source therefore has the explicit later
lower bound H4. Increasing the number of interlaced plateaux can
make a selected D still smaller and strengthens this obstruction.

The result does NOT show that arbitrary native caps have the form
H8, that their minimum locations remain at bounded separation in
those transported coordinates, or that an actual evolved source
can be replaced by a transported spatial profile. Those are genuine
additional hypotheses. In a general kinetic field, velocity
receiving from two different spatial sources does not access one
common spatial profile, so H3 cannot be imported without proof.

This is a precise full-history check on the instantaneous
countertest, rather than an unrestricted communication lemma.
It identifies where the future global source adds information that
was absent from the single-instant calibration.

This note was preserved directly through the GitHub blob API during
the observed execution-environment outage. No local save or branch
update is claimed.
