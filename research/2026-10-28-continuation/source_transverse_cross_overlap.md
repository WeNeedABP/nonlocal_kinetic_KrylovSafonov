# Transverse actual crossings force nonvanishing local smoothed overlap

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: auxiliary positive source estimate and a direct reconstruction of
the local dual-density exclusion; independent audit requested.
Dependencies: actual tagged phase support TFS1.2 (blob
4485189182ba4780faeb435e6d169f94bf32ab90), and the elementary conditional
short-velocity-tube estimate reconstructed in SPT2. No conditional
crossing-time density is assumed.

## TCO1. A universal local product lower bound

Let an actual d=1 kinetic stable law satisfy the characteristics in SPT1,
with an initial binary tag having probabilities p_0,p_1>0. Define its
weighted tagged spatial marginals by

    mu_i(t,dx)=E[1_{I=i} W(V_t) delta_(X_t)(dx)],
    W(v)=(1+|v|)^(-1-sigma).

No spatial visibility of the tag is needed for this section. Let phi be
a bounded nonnegative probability density on R such that for some
c_phi>0,

    phi(z)>=c_phi for |z|<=1,
    phi_r(z)=r^(-1)phi(z/r),
    f_(i,r)(t,z)=int phi_r(z-x) mu_i(t,dx).           (TCO1.1)

For EVERY nonempty interior open spacetime rectangle O there are c_O>0
and r_O>0 such that

    integral_O f_(0,r)(t,z) f_(1,r)(t,z)dt dz
                                    >=c_O, 0<r<r_O. (TCO1.2)

In particular this is a full-small-scale lower bound, not merely a
subsequence statement. Compactly supported kernels and Gaussian kernels
both fit the hypothesis (after a harmless fixed rescaling if needed).
The constants may depend on the law, the rectangle, and the kernel.

## TCO2. Source construction of the crossing event

Choose s,h,x_* inside O as in SPT3. Under independent normalized tagged
laws Q_0 tensor Q_1, use TFS1.2 to start at time s in the positive-mass
boxes

    |X^0_s-(x_*-h/4)|<h/16,   |V^0_s-1|<1/8,
    |X^1_s-(x_*+h/4)|<h/16,   |V^1_s+1|<1/8.

Choose h so small that the conditional stable-upper-bound probability
of either velocity changing by more than 1/8 is at most 1/2. That bound
follows by splitting at |w|=1/16, using the large-jump compensator and
Doob for the compensated small jumps; evenness removes annular drift.
It holds conditionally on the entire past, so the positive probability
of the initial boxes is paid AFTER the conditional estimate.

The resulting original-law product event G has probability q>0 and,
on [s,s+h], has

    |V^i|<=B=5/4,  3/2<=V^0-V^1<=5/2,
    X^0_tau=X^1_tau for one tau in [s+3h/20,s+5h/12].

Both paths remain within x_* plus or minus 2h, a compact subinterval of
O's spatial section. In particular they have a fixed positive distance
from that section's boundary, and tau has a fixed positive time margin.
These claims follow from the initial relative gap lying between 3h/8
and 5h/8 and the displayed relative-speed bounds.

## TCO3. The crossing spends time r in an overlap kernel of height 1/r

Take r small compared to the fixed spatial and temporal margins above.
On G, for |t-tau|<r/5,

    |X^0_t-X^1_t| <=r/2.

For such t, every z with |z-X^0_t|<r/4 remains in O and satisfies
|z-X^1_t|<3r/4. Therefore

    integral_(z in O_t)
       phi_r(z-X^0_t)phi_r(z-X^1_t) dz
                                      >=c_phi^2/(2r).

The time interval has length 2r/5. Hence, pathwise on G,

    integral_O phi_r(z-X^0_t)phi_r(z-X^1_t)dt dz
                                      >=c_phi^2/5.           (TCO3.1)

By independence, Tonelli, and the definition of the weighted marginals,

    integral_O f_(0,r)f_(1,r)
      =p_0p_1 E_(Q0 tensor Q1) integral_O
           W(V^0_t)W(V^1_t)
           phi_r(z-X^0_t)phi_r(z-X^1_t)dt dz.

On G each W is at least w_B=(1+B)^(-1-sigma). Restricting this
nonnegative integral to G proves (TCO1.2), with for example

    c_O=p_0p_1 q w_B^2 c_phi^2/5.

No value of a spatial density at a crossing time is evaluated. The
finite positive lower bound comes from an entire short time interval
around the crossing, before taking r to zero.

## TCO4. Local spatial label uncertainty cannot decay faster than linearly

Since W<=1 and p_0+p_1=1,

    f_(0,r)+f_(1,r)<=||phi||_infinity/r.

Consequently the unnormalized posterior variance from the spatial-only
observation obeys

    D_O(r):=integral_O f_(0,r)f_(1,r)/(f_(0,r)+f_(1,r))
                       >= (r/||phi||_infinity)
                                   integral_O f_(0,r)f_(1,r)
                       >= c'_O r.                    (TCO4.1)

Use zero for 0/0. The corresponding Bayes error integral
integral_O min(f_(0,r),f_(1,r)) has the same lower bound.

If the tag is exactly visible from X, these uncertainties may tend to
zero, but cannot be o(r) on any open rectangle. Dini integrability
integral D_O(r)dr/r is entirely compatible with this lower bound.

This is a SPATIAL-ONLY observation at spatial noise radius r. It is not
a lower bound for the full-phase posterior D_h in the triangular
smoother BDC/BSD: noisy velocity reveals extra information, and its
spatial radius is proportional to h^(1+1/sigma). Neither the observation
nor the scale may be silently replaced in (TCO4.1).

## TCO5. A direct local dual-density exclusion, without CDF reconstruction

Now assume the tag is spatially visible at almost every physical time,
and suppose on one nonempty open rectangle O the ordinary tagged
occupations have local densities

    rho_0 in L^p_loc(O), rho_1 in L^q_loc(O),
    1<=p,q<=infinity, 1/p+1/q=1.                    (TCO5.1)

Spatial visibility implies rho_0 rho_1=0 almost everywhere there.
The weighted densities r_i satisfy 0<=r_i<=rho_i and likewise
r_0 r_1=0. Choose a smaller rectangle O' compactly inside O and use a
compactly supported phi as in TCO1. Cut off r_i on a slightly larger
rectangle inside O, extending by zero outside. For all sufficiently
small r their spatial convolutions agree with f_(i,r) on O'.

If 1<p,q<infinity, strong spatial approximate-identity convergence in
the respective local Lp spaces gives

    integral_(O') f_(0,r)f_(1,r) ->integral_(O')r_0r_1=0.

For p=1,q=infinity, write

    |(r_0*phi_r)(r_1*phi_r)-r_0r_1|
      <=|r_0*phi_r-r_0| |r_1*phi_r|
                       +r_0 |r_1*phi_r-r_1|.

The first term tends to zero in L1 by the uniform L-infinity bound and
strong L1 convergence. The second tends to zero by bounded convergence
against r_0, since spatial Lebesgue differentiation holds for almost
every (t,x). The reversed endpoint is identical. All cutoffs have a
buffer, so no exterior singular mass or boundary flux is used.

The limit contradicts TCO1.2 on O'. Thus no such local dual-density
patch exists. This proves the same local density exclusion as RLD by a
different and shorter mechanism: actual full support and a transverse
source-supported crossing, followed by the local approximate-identity
product limit. It avoids CDF constancy, quantile inversion, path-valued
Borel reconstruction, and any conditional hitting-time law.

The result still does not provide an unconditional L1 or L2 density
patch for the sharp failure law. HLP does not refute the dual threshold,
and DPO explains why ordinary L1 plus Dini separation does not justify
the product limit. The new source estimate identifies exactly what such
a product limit would contradict.
