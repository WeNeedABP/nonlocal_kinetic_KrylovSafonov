# All-order overshoot scales for the Riccati outflow

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: auxiliary proof, author checked; reconstruction requested.
Dependencies: REX1–5's actual explosion/mean-lifetime bound and the
stopped-noise estimate REX8.2. The actual-law realization for a bounded
C2 profile is in `counterexample_probe_riccati_realization.md`.

This refines the unresolved profile outflow trace at sigma>=1. It
does not prove that an arbitrary profile has the required modulus,
and it does not resolve the unrestricted kinetic regularity target.

## ROS1. Actual overshoot bound

Use one actual law Z=z+M+integral aZ^2dt from REX. For fixed z<R/2,
let tau_R=inf{t:Z_t>=R}. Let 0<ell<=R. Define

       B_sigma(R,ell) = R^(1-sigma),                 sigma<1;
                       1+log(1+R/ell),              sigma=1;
                       ell^(1-sigma),              sigma>1.

For all sufficiently large R,

       P(Z_(tau_R)>R+ell)
          <= C R^(-sigma)+C R^(-2) B_sigma(R,ell),            (ROS1.1)

provided, when sigma>1,

       ell>=L_* R^(-2/(sigma-1))                             (ROS1.2)

for one sufficiently large structural L_*. No restriction beyond
0<ell<=R is imposed when sigma<=1. All constants may depend on
a,sigma,lambda,Lambda; they are independent of the actual adaptive
coefficient and of the starting state subject to z<R/2.

## ROS2. A barrier with no upper-boundary corner

Put y=R-z. On y>=0 let

       H_ell(y)=integral_0^y (s+ell)^(-sigma)ds.

On -ell<=y<0 set H_ell(y)=y ell^(-sigma); below -ell set it equal
to -ell^(1-sigma). Cap its positive side at H_ell(R) for y>=R.
Then H_ell is bounded and C1 at y=0. It is concave on [-ell,infinity),
including the upper cap. Its only convex corner is at y=-ell,
which is at distance at least ell from every live y>=0.
Define

       V_(R,ell)(z)=H_ell(R-z)+ell^(1-sigma)>=0.

For R/4<z<R,

       V'_(R,ell)(z)=-(R-z+ell)^(-sigma).

Its maximum is at most C B_sigma(R,ell), including the added
constant. We claim the positive part of its centered stable operator
obeys

       L_k V_(R,ell)(z)
           <= C A_sigma(R,ell)(R-z+ell)^(-sigma),             (ROS2.1)

where A_sigma is R^(1-sigma), 1, or ell^(1-sigma) in the three
respective ranges sigma<1, sigma=1, sigma>1. This is uniform over
every even k in [lambda,Lambda].

### Subunit orders

The raw finite-variation integral may be used. Only negative jumps
of z increase V. For 0<u<=R, concavity gives an increment at most
(y+ell)^(-sigma)u. For u>R its positive increment is at most
C R^(1-sigma). Integrating these two bounds against Lambda u^(-1-sigma)
gives (ROS2.1), using y+ell<=2R. This is the same finite-variation
mechanism as REX8.

### Critical order one

Scale y and w by ell; the uncapped positive function is
h(y)=log(1+y), y>=0, with h(y)=y on [-1,0] and h(y)=-1 below -1.
Capping above R/ell can only decrease receiver values and hence
decrease the centered operator at live points y<R/ell.

For |w|<=y+1, concavity on [-1,infinity) makes delta_w h(y)<=0.
For w>y+1, a positive centered difference equals

       log(1+y+w)-1-2log(1+y).

Writing A=1+y>=1, positivity requires
w>w0=e A^2-A>0. Its positive integral is exactly

       integral_(w0)^infinity log((A+w)/(e A^2)) w^(-2)dw
          =(1/A)log(1+A/w0)<=1/w0<=C A^(-2).                 (ROS2.2)

The equality is integration by parts; the boundary logarithm is
zero at w0. Evenness accounts for both increment signs in the
centered operator. Restoring ell gives an upper bound
C ell/(y+ell)^2<=C/(y+ell), proving (ROS2.1). No logarithmic
loss occurs in the generator bound; the later logarithm comes from
the height of the nonnegative barrier.

### Superunit orders

After scaling by ell, write

       h(y)=[1-(1+y)^(1-sigma)]/(sigma-1),       y>=0,

with the same linear extension y on [-1,0] and constant -1 below.
Its upper limit is h_infinity=1/(sigma-1). Again, positive centered
increments require |w|>y+1. On that region they are at most
h_infinity-1-2h(y), which is nonpositive once

       y>=Y_sigma=(2/sigma)^(1/(sigma-1))-1.

For 0<=y<=Y_sigma, h is uniformly C1,1 on each receiver neighborhood
of radius 1/2, and is bounded globally. Splitting at |w|=1/2
therefore bounds its full positive stable integral by C_sigma.
Consequently it is bounded by
C_sigma(1+y)^(-sigma) for all y>=0, after enlarging the constant
on the fixed compact interval [0,Y_sigma]. Restoring the amplitude
ell^(1-sigma) and increment scale ell yields

       L_k V_(R,ell)(z)
          <= C ell^(1-sigma)(y+ell)^(-sigma),

which proves (ROS2.1). All uses of second differences are legitimate
at the live points; the distant corner at -ell has an integrable
tail contribution.

## ROS3. Occupation and the exit jump

On R/4<z<R the Riccati drift contributes at most

       a z^2 V'_(R,ell)(z)
          <=-(a/16)R^2(R-z+ell)^(-sigma).

For sufficiently large R this absorbs (ROS2.1) when sigma<=1.
When sigma>1 it does so under (ROS1.2), with L_* chosen large.
Thus

       (L_k+a z^2 partial_z)V_(R,ell)(z)
                    <=-c R^2(R-z+ell)^(-sigma).              (ROS3.1)

Start in [R/2,R) and stop upon exiting (R/4,R). Dynkin's formula,
nonnegativity of V, and its height give

       E integral_0^exit (R-Z_t+ell)^(-sigma)dt
                         <= C R^(-2) B_sigma(R,ell).         (ROS3.2)

One can stop first below R-epsilon, smooth the two exterior corners,
and pass to the exit as in REX8. Because the barrier is C1 across R,
this passage has no artificial singular upper-boundary jump charge.
Even its second derivative is locally bounded at R for each fixed
ell, so smooth approximation is harmless.

A positive jump from z<R to above R+ell has rate at most
(Lambda/sigma)(R-z+ell)^(-sigma). The stopped Levy system bounds
the probability of such an upper exit jump by the right side of
(ROS3.2). The entrance overshoot from below R/2 and the lower exit
from (R/4,R) each cost at most C R^(-sigma), exactly as in REX8:
use the uniform mean lifetime for jumps of size >=R/2, and the
stopped noise maximal bound for a downward displacement >=R/4.
Combining these events proves (ROS1.1).

## ROS4. Exact remaining profile modulus

For a bounded harmonic profile F under the actual realization, set

       omega_F(R,ell)=sup_(0<=h<=ell)|F(R+h)-F(R)|.

Bounded optional stopping and (ROS1.1) give

       |F(z)-F(R)|
          <=omega_F(R,ell)
            +2||F||_infinity[C R^(-sigma)
                             +C R^(-2)B_sigma(R,ell)].       (ROS4.1)

Thus a single sequence R_n->infinity and admissible ell_n with both
terms on the right tending to zero makes F constant. The sequence
may depend on F; no uniform modulus over all profiles is required
at this auxiliary Liouville stage.

At sigma=1, every scale ell_R=exp(-R^kappa), 0<kappa<2, makes the
probabilistic error tend to zero. Polynomial growth of F' at positive
infinity, for example, therefore suffices to close (ROS4.1).
The argument does not supply that derivative bound for an arbitrary
bounded C2 profile.

At sigma>1, every ell_R=R^(-kappa), 0<kappa<2/(sigma-1), makes
the probabilistic error tend to zero. At the critical scale
ell_R=L R^(-2/(sigma-1)), one only obtains an error at most
C L^(1-sigma)+o(1). If omega_F(R,L R^(-2/(sigma-1)))->0 for
each fixed sufficiently large L, first send R to infinity and then
L to infinity in (ROS4.1). This also makes F constant. The required
critical-scale modulus is not proved here.

For sigma<1, letting ell decrease to zero recovers REX8's actual
continuous-passage statement and removes the modulus premise
entirely. For sigma>=1, (ROS4.1) is a precise conditional outflow
criterion, not an unconditional profile theorem.
