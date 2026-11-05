# Fixed-center calibration and the exact cost of changing directions

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: auxiliary derivation, author checked; separate review requested.
The all-dimensional derivative-free flatness implication remains open.
This identifies a precise control estimate that would close the fixed-
center route, and computes why radial cone pursuit retains the old loss.

Inputs read completely: CR (`compactness_rigidity_20261025.md`), ADF,
and SGF (`supergeometric_flatness_20261026b_flatness.md`). The parent
requested fixed centers instead of differentiated radial velocity centers.
The center-Lipschitz observation was also communicated independently by
`/root/clock_hessian/general_prior_passive`.

## FCS1. Fixed-center bounds, including the center modulus

Use the original classical convention and essential-norm repair in CR2
and ADF2. Normalize 0<=f<=1 and |h|<=1. Suppose every admitted velocity
fiber B_(3/4) has oscillation <=epsilon. Put g(t,x)=f(t,x,0), choose a
fixed kappa>0, and assume epsilon/kappa is sufficiently small. For centers
|c|<=1/2 define, on the SAME compact velocity domain Bbar_(3/4),

    U_c=sup_v[f(t,x,v)-kappa|v-c|^2],
    L_c=inf_v[f(t,x,v)+kappa|v-c|^2].

All optimizers have |v-c|<=rho:=sqrt(epsilon/kappa). They stay uniformly
inside the admitted velocity domain. Both envelopes differ from g by at
most epsilon. At an upper contact the positive velocity second difference
is bounded by min(2kappa|w|^2,2epsilon) until a fixed structural radius;
the exterior tail has its original bounded-value estimate. Consequently

    U_(c,t)+c dot D_x U_c-rho|D_x U_c|<=B_kappa,
    L_(c,t)+c dot D_x L_c+rho|D_x L_c|>=-B_kappa,

    B_kappa<=C[1+kappa^(sigma/2)epsilon^(1-sigma/2)].   (FCS1.1)

The inequalities are in viscosity sense and hold in every dimension.
No kernel or source representative is evaluated at an exceptional base.
In particular kappa=1 gives a structural B and rho=sqrt(epsilon).

There is also the uniform CENTER Lipschitz bound

    |U_c-U_d|+|L_c-L_d|<=4sqrt(kappa epsilon)|c-d|.     (FCS1.2)

For one envelope compare at an optimizer for c to obtain the one-sided
bound 2sqrt(kappa epsilon)|c-d|+kappa|c-d|^2. Divide a line segment of
centers into n parts, sum, and let n tend to infinity. This proves the
bound 2sqrt(kappa epsilon)|c-d| for each envelope, including nondifferentiable
centers. The segment stays in the admitted center ball.

## FCS2. A calibrated path pays total center variation

CR4's cone comparison and polygonal construction work in R^d with the
Euclidean ball: for fixed c there is an upper calibrated backward path
gamma with |gamma'+c|<=rho and

    U_c(t,x)<=U_c(t-q,gamma(q))+B_kappa q

at every prefix time q in an admitted backward cone. Lower envelopes have
the reverse inequality and the same speed constraint. The proof uses
the radial barrier for W_t-rho|D_xW|<=0 after removing c; it does not
use scalar ordering.

Concatenate finitely many such calibrated segments with centers c_j.
At each switch, (FCS1.2) changes the relevant envelope by at most
ell|c_(j+1)-c_j|, where ell=2sqrt(kappa epsilon). Thus

    U_(c_0)(t,x)
      <=U_(c_final)(t-q,gamma(q))+B_kappa q
                                      +ell Var(c;[0,q]). (FCS2.1)

The lower version has the reversed inequality. This is a genuine
refinement over charging epsilon separately at every switch. It retains
the original calibrated path on every segment and has no probabilistic
or free-transport substitution.

If an upper path from x and a lower path from y meet at the SAME earlier
time q, their envelope gap at that point is at most 2epsilon. Including
the two starting replacements yields

    g(t,x)-g(t,y)
      <=4epsilon+2B_kappa q
           +ell[Var(c_upper)+Var(c_lower)].            (FCS2.2)

Reversing upper/lower gives the other sign. All paths and centers must
stay inside the stated comparison domains.

Therefore a structural construction of such meetings with

    q<=C|x-y|,    Var(c_upper)+Var(c_lower)<=C           (FCS2.3)

would prove, with kappa=1,

    |g(t,x)-g(t,y)|<=C sqrt(epsilon)+C|x-y|,

and the fixed c=0 cone comparison would give the analogous time modulus.
This is a precise sufficient control closure. It has NOT been proved for
the family of actual calibrated paths. Bounded-variation center paths
can be treated by finite-step approximation only when their variation
bound is already available; that approximation cannot manufacture it.

## FCS3. Radial cone pursuit has an exact logarithmic variation cost

In two dimensions let R be the relative displacement of two calibrated
paths. The standard radial pursuit chooses opposite centers a e_R and
-a e_R, with a>rho structural. The cone inequalities alone permit

    R'=-2a e_R+2rho e_theta,

where e_theta is the unit perpendicular vector. In polar coordinates,

    r'=-2a,    theta'=2rho/r.

Thus the paths reach the same limiting point in time r_0/(2a), but each
center turns infinitely often before that time. Up to radius r_min>0,
the SUM of the two center variations is exactly

    2a int |theta'|dq=2rho log(r_0/r_min).              (FCS3.1)

Multiplication by ell gives

    ell[Var(c_upper)+Var(c_lower)]
                       =4epsilon log(r_0/r_min).       (FCS3.2)

The penalty curvature kappa cancels. Increasing kappa narrows the cones
but steepens the envelope's center modulus by the reciprocal factor.
This recovers the same logarithmic microscopic-scale charge identified
by ADF's angular derivative calculation, now without differentiating the
radial center in the original spatial test.

The displayed disturbance is an admissible trajectory of the CONE
RELAXATION. It is not shown to arise from a single admissible classical
kinetic solution, and it does not rule out a different calibrated-path
construction satisfying (FCS2.3). In one dimension the perpendicular
term is absent and a constant-center meeting has zero variation; this
is exactly the feature used in CR's derivative-free scalar result.

## FCS4. Other exact information that remains available

Where the center envelope is differentiable, its actual optimizer obeys

    v=c+D_cU/(2kappa),    w=c-D_cL/(2kappa).

Keeping that relation gives the exact mixed first-order Hamiltonians
recorded in `fixed_center_minimax_covariance_diagnostic_20261026b.md`.
That file also shows why minimizing over a common transverse center does
not automatically close the route: matching average contact velocities
can leave an arbitrarily adverse velocity/spatial-gradient covariance,
even with a smooth outer minimized value.

The current remaining choices are mathematical, not notational: find a
calibration with a controlled total turning cost; exploit global time-
and-center compatibility beyond the cone relaxation; or estimate the
retained contact covariance using an additional consequence of the
original equation. None is established here. The exact target remains
open, and no derivative-free all-dimensional flatness theorem is claimed.
