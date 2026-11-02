# The focal zero-speed entrance gate and the retained common time coordinate

Date: 2026-11-02. Author: /root/direct_contact.
Status: exact limitation of the closed focal equation, plus an actual
source-germ calculation. This is not a counterexample to the original
kinetic law or to the Holder target.

Dependencies: FSI/FCS, the bounded full-phase source measure constructed
there, and the deterministic Lipschitz inverse time coordinate
`t=T(z,y)`. For the explicit germ formula use FSC's actually available
stronger band `0<w_0<=W<=w_1`. All actual cohort paths keep the common
time-coordinate identity.

## ZFE1. The active graph makes a zero-a.e. speed version available

FCS gives a nonnegative occupation measure rho and the active measure
p=a rho, with 0<=a<=1/b. The whole graph says

              p is carried by E={W=U(y,z)}.            (ZFE1)

Consequently replacing a by a 1_E leaves a unchanged rho-almost
everywhere and leaves the actual weak equation and martingale
characteristics unchanged. But E is a Borel graph in the one velocity
variable, so this version of a is zero with respect to full
Lebesgue measure dy dz dW.

This observation is about a version of the already closed coefficient.
It is not a construction of an actual whole-graph law, and it does not
justify setting the coefficient to zero along its singular actual
occupation.

## ZFE2. A vertical competitor solves only the bare focal generator

Temporarily retain only the focal martingale generator

 partial_y+a(y,z,W)[W partial_z+L_(k^f)],             (ZFE2)

and bounded full-phase birth beta. By Fubini, for Lebesgue almost
every (z_0,W_0), the graph E has zero y measure on that vertical line.
The same is true for beta-almost every birth point (y_0,z_0,W_0).
Thus the path

                z(y)=z_0,       W(y)=W_0            (ZFE3)

has integral a(y,z_0,W_0)dy=0 and solves the bare martingale problem
ZFE2 from that birth, until an imposed level/buffer boundary. Its
putative physical clock obtained by integrating a is constant.

This shows why bounded full-phase birth and the closed equation alone
cannot force positive active occupation. It does NOT give a competitor
in the original physical-time martingale problem, and EOS's physical
restricted uniqueness cannot be applied to it. No domination by the
actual focal occupation has been proved either.

There is an additional important distinction: ZFE3 generally also
fails the actual common-coordinate identity

       t(y)=T(z(y),y),       dt/dy=a(y,z(y),W(y)).   (ZFE4)

Even if a is zero along the vertical line, T(z_0,y) generally changes
with y. The actual partial cumulative inverse is strictly monotone,
so constant physical time on an entire traversed level interval is
excluded. ZFE3 is a calibration of the BARE generator, not of FCS's
full intrinsic coordinate structure. Losing ZFE4 would throw away a
material part of the actual problem.

## ZFE3. The actual inverse clock cannot freeze on a whole interval

For an actual upper cohort, y_t=S_t(X_t) is continuous strictly
increasing, with dy>=b dt. Its inverse t(y) is continuous,
1/b-Lipschitz and strictly increasing. Hence

    integral_(y_1,y_2) a(y,z_y,W_y)dy=t(y_2)-t(y_1)>0

for every two traversed levels y_1<y_2. Zero-speed sets can have
positive level measure, but cannot have full measure in any traversed
level interval. This path property is stronger than a>=0 and is
retained in the actual equation's interpretation.

## ZFE4. At a typical full-phase birth the clock germ is determined

The full birth measure in FSI is absolutely continuous in (y,z,W).
The Lipschitz function T(z,y) is differentiable at beta-almost every
birth point. Its derivative in z is strictly negative and uniformly
bounded away from zero in magnitude, because the focal map satisfies
c>|Q_t|. Where Q is differentiable, with q=Q_y,

       T_z=-1/(c-Q_t),       T_y=q/(c-Q_t).          (ZFE5)

Let (y_0,z_0,W_0) be such an actual birth. The inverse physical clock
is Lipschitz and W is right-continuous. Write Delta t=t(y_0+r)-t_0.
The exact kinetic identity gives

 z(y_0+r)-z_0 = W_0 Delta t+o(r),
                         0<=Delta t<=r/b.          (ZFE6)

Differentiability of T at the birth and ZFE4 then give

 Delta t=T_y r+T_z W_0 Delta t+o(r).

Since 1-W_0 T_z is bounded away from zero on the retained positive
velocity band, the right germ exists and equals

 lim_(r down 0) Delta t/r
       =T_y/(1-W_0 T_z)
       =q/(c+W_0-Q_t).                             (ZFE7)

This is an ACTUAL source-a.e. germ statement. It uses the full-phase
birth density to pay differentiability at the initial point. It does
not extend ambient differentiability to later singular occupation.

In particular critical births with q=0 have zero initial physical
speed in the level clock, even though their actual inverse clock is
strictly increasing on every later interval. Thus the availability
of a full-phase source density does not itself give a positive initial
lower speed. The critical entrance is a genuine feature of the common
partial-cumulative geometry, not an omitted positivity assumption.

## ZFE5. The remaining question is now sharply located

The relevant continuation must satisfy both the state-closed focal
martingale problem and the common-coordinate identity ZFE4, and must
retain the actual strict clock and genuine stopped source. A proof
of active receiving regularity needs to use this extra structure;
ordinary nonnegative-coefficient evolution or a zero-speed comparison
alone does not supply it.

The equivalent z-clock equation FSC retains uniformly nondegenerate
velocity noise but moves the same obstruction into its positive
singular y-current, constrained by dT(z,Y)=dz/W. These are two exact
forms of one remaining gate, not two independently paid density
arguments.
