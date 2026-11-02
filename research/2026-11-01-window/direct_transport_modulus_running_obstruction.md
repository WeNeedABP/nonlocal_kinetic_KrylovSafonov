# A fixed spatial modulus below Lipschitz still permits controlled source separation

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: refinement of BRS for predictable controls with memory. This
does not assert the existence of one deterministic memoryless drift,
and it does not alter the original kinetic research target.

## TMR1. Precise modulus class and conclusion

Let omega be continuous, nondecreasing and concave, with omega(0)=0,
omega(h)>0 for h>0, and

    omega(h)/h -> infinity as h -> 0.                         (TMR1)

Fix K>0 and r>0. BRS's smooth complementary-running-source separation
remains possible with control fields satisfying, pathwise for every
time and all spatial points,

    |b_s(x)-b_s(y)|<=2K omega(|x-y|),  |b_s(x)|<=r.           (TMR2)

The modulus and K do not change along the counterfamily. This includes
every Holder modulus h^alpha, 0<alpha<1, and concave extensions of
h log(e/h) near zero. The latter is an Osgood modulus; finite-time
coalescence is not claimed for it. Only concentration in increasingly
thin relative tubes is needed for the smooth running-source test.

The fields are predictable random fields. They retain the frozen
velocity and target chosen from the trajectory at each deterministic
cell start, as in BRS. The assertion is not a regularity claim about
one deterministic feedback of (t,x,C_t) with no history variable.

## TMR2. Fixed-modulus repair

Use cells of length Delta and a FIXED velocity mesh d_0=r/4. Round
C_(t_i) to c_i in d_0 Z and X_(t_i) to a+ell k_i, with a either zero
or ell/2. Put L_i(s)=a+ell k_i+c_i(s-t_i) and replace BRS's repair by

    u(y)=sign(y) min(K omega(|y|),r/2),
    b_s(x)=clip(c_i-C_s-u(x-L_i(s)),[-r,r]).                  (TMR3)

Concavity gives |u(x)-u(y)|<=2K omega(|x-y|): on a fixed half-line
use subadditivity of omega, and on opposite half-lines bound each
term by K omega(|x-y|). Clipping is 1-Lipschitz, so TMR2 follows.
The error vector field is continuous and nonincreasing, giving the
same existence, uniqueness and adaptation argument as BRS.

On a quiet cell sup|C_s-C_(t_i)|<=r/8, one has |C_s-c_i|<=r/4 and
the clipping is inactive. The error solves Y'=-u(Y), initially with
|Y|<=ell/2. Fix eta in (0,1/16). For sufficiently small ell the time
to enter and remain in |Y|<=eta ell is at most

    R_eta(ell)=integral_(eta ell)^(ell/2) dy/[K omega(y)]
       <=ell/[2K omega(eta ell)] -> 0.                     (TMR4)

The final limit follows from TMR1 with eta fixed. Thus R_eta(ell)/Delta
can be made arbitrarily small after Delta and eta have been selected.
No finite integral down to zero, and hence no non-Osgood assumption,
is required.

## TMR3. A uniform bad-time estimate for the two line lattices

On the truncation event sup|C_s|<=M, rounded velocities belong to a
fixed finite set S contained in d_0 Z, with cardinality L depending
only on M/r. It is independent of ell and Delta. At a given cell time
s=t_i+u, the spatial distance between the full two lattices of lines
with slopes c,c' in S is

    dist((c-c')u, ell(Z+1/2)).

When c=c' this is ell/2. For c!=c', the set of u in [0,Delta] where
this distance is at most 4eta ell has length at most

    8eta Delta+16eta ell/|c-c'|
       <=8eta Delta+16eta ell/d_0.                         (TMR5)

This follows by counting the intervals of length 8eta ell in the
image variable (c-c')u; at most |c-c'|Delta/ell+2 such intervals
intersect the image range. Taking the union over the L^2 slope pairs
and T/Delta cells gives bad-time measure at most

    C L^2 T eta[1+ell/(d_0 Delta)].                         (TMR6)

Away from these times, the two eta ell spatial tubes are disjoint
with a positive margin. This estimate is independent of the number
of possible spatial intercepts; they were accounted for by the
periodic lattice distance. It avoids paying separately for every
pair of line segments.

## TMR4. Smooth complementary costs and the final bound

As in BRS, on sup|C|<=M all relevant intercepts are bounded, so only
finitely many line segments are needed. Enlarge the bad-time set
slightly and exclude the cell boundaries, at an additional time cost
zeta. The compact remaining eta ell tubes are disjoint. A smooth
function A_0 in [0,1] can be zero near the first tube family and one
near the second; put A_1=1-A_0.

For each of the two controlled paths, the expected running cost is
at most

    T P(sup|C|>M) + C T Delta r^{-sigma}
       + T R_eta(ell)/Delta
       + C L^2 T eta[1+ell/(d_0 Delta)] + zeta.             (TMR7)

Choose M large, then eta small depending on this fixed L, then Delta
small, and finally ell small. TMR4 and ell/Delta->0 let every term be
made arbitrarily small, with K, r and omega fixed. The smooth source
costs can again be written as the receiving averages of the same
smooth velocity-independent function f=1-2A_0.

For comparison, a fixed Lipschitz modulus omega(h)=h does not satisfy
TMR1. The repair time from ell/2 to eta ell is then
K^{-1} log(1/(2eta)), independent of ell, so this construction cannot
make the repair fraction vanish while Delta tends to zero. This is
only the boundary of the present argument; no positive overlap
theorem for arbitrary Lipschitz transport errors is asserted.

The retained limitations are the same as in BRS: the two controls may
differ, the fields may use frozen history, and the shared smooth
function is not asserted to satisfy the original PDE with a small
source. The conclusion concerns exactly the enlarged controlled
comparison and its proposed use of complementary running costs.
