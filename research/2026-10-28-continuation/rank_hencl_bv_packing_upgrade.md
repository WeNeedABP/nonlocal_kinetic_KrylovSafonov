# A rank-weighted packing budget gives BV velocities in the Hencl diagnostic

Date: 2026-10-28. Author: /root/l1_quantile, with /root/l1_countertest.
Status: proposed strengthening of HTC; independent audit requested.
HTC's frozen Lipschitz-only source is not changed by this note.
This concerns a deterministic countertest, never an actual stable law.

## HBP1. The quantity that can be summed

Globally summable angle caps cannot simply be assigned to future diamonds:
width determines area, and at a bounded maximum height, covering positive
area imposes a lower bound on the sum of widths.

Instead sum variation EXPECTED OVER THE COLOR'S CDF RANK. An active-color
level only meets a diamond if that rank lies in its narrow active-coordinate
projection. This supplies a second width factor. The inactive color's
velocity direction is unchanged by the elementary compression.

## HBP2. Direct adaptive packing

Fix a bounded open image-plane set U, an inner depth k, positive A_cap,
epsilon, and a finite positive parent constant C_P. There is a countable
packing by closed diamonds, covering U up to a null set, with closures
inside U and parameters

    eta_D <= min(A_cap, epsilon r_D/C_P),
    w_D=eta_D (k+1)/(L k^2-1),                        (HBP2.1)

where r_D is half-height and w_D r_D is half-width. No differentiation
theorem for arbitrary eccentric rectangles is required.

For a sufficiently small common r>0 put
eta=min(A_cap/2,epsilon r/(2C_P)) and w=eta(k+1)/(Lk^2-1).
Tile the plane by rectangles of sides 4wr and 4r. Both lengths tend to
zero with r. The union of cells whose closures lie inside U has area
tending to |U|: every point of the open set has positive distance to its
complement, and boundedness permits dominated convergence. Finitely many
such cells cover at least |U|/2 in area. In each place the central diamond
of half-height r and half-width wr. Its area is 2wr^2, one eighth of the
cell's area. Their closures are disjoint and cover at least |U|/16.
Remove these finitely many closed diamonds and repeat in the open
remainder. The leftover area decays geometrically. Arbitrary additional
upper bounds on r are permitted. Apply this independently in each affine
parent region.

## HBP3. Expected variation of one correction

Refine HTC so that every future support diamond lies in an OPEN affine
cell of every earlier map; split outer annuli at their midlines when
forming cells. All earlier polygonal piece boundaries are then permanently
fixed. This removes only countably many line segments from packing domains
and does not alter area fractions.

For a horizontal depth-k diamond D of half-height r and half-width wr,
let A=((a,b),(c,d)) be its original stage-parent matrix. After k-1 inner
compressions and the outer exit, the updated active row is

    d_k(a,b)+epsilon_D(c,d), |epsilon_D|=eta_D, d_k>=L/2.

Comparing the old and new ratios (a-b)/(a+b), using the fixed cone bound,
gives

    |Delta velocity_0|<=C_P eta_D,                    (HBP3.1)

for a finite parent-dependent C_P, enlarged to at least one. Inner
compression changes no direction, and the inactive row is unchanged.
The correction is constant on each of finitely many polygonal pieces of
the pulled-back diamond, and zero outside it.

Let R be the uncut active coordinate level, with the bounded density
eta_0(R) from HTC5. On the diamond boundary the final active component is
the current image coordinate. The final homeomorphism maps the pulled-back
diamond onto that same image diamond, because all subsequent changes fix
its boundary and preserve its inside. Thus a final active-color level
curve can meet D only if R is in an interval of length 2wr, and

    P(level R meets D)<=2||eta_0||_infinity wr.         (HBP3.2)

On each piece edge the final active component is affine. Apart from at
most one exceptional rank per edge, a level intersects that line segment
in at most one point. The exceptional ranks from countably many edges
form a null set for R. For every other rank, its final continuous quantile
path meets the finite piece boundaries at only finitely many times. The
correction along it is therefore a finite step function, up to its values
at those times, with a right-continuous version and total variation at
most C C_P eta_D if the path meets D. Here C is absolute, because the
number of polygonal pieces is fixed.

Combining this with (HBP3.2) and |D|=2wr^2 gives

    E TV(Delta velocity along final path)
      <=C C_P eta_D w r
      <=C (C_P eta_D/r)|D|
      <=C epsilon |D|.                               (HBP3.3)

The w cancellation pays the increased number of thin diamonds. The
vertical-stage calculation is identical for color 1.

## HBP4. Summation and velocity identification

Choose positive epsilon_(j,k) summable over stage and inner depth. Apply
HBP2 with that epsilon in each parent, also retaining HTC's cone cap
eta_D<=delta_j min(a/d,d/a). At fixed j,k, image diamonds are disjoint
inside the unit square, so their total image area is at most one. Hence

    sum_D E TV(Delta velocity along final path)
       <=C sum_(j,k) epsilon_(j,k)<infinity.           (HBP4.1)

After global tiling, a compact physical time interval and the cutoff
laws' compact spatial support visit only finitely many unit tiles, so the
same bound holds with a finite factor. Almost every rank therefore has
finite summed correction variation. A correction is zero if its level
misses the diamond. Its sup norm along a path is bounded directly by
C C_P eta_D times that intersection indicator, so the same expectation
estimate also gives summable sup norms. The correction series converges
uniformly along almost every path to a bounded-variation cadlag function.

Independently, summable stage cone caps give uniform convergence of the
completed-stage velocity direction fields. At a point where an active
row becomes zero, retain its previous direction as a definition of this
auxiliary field. At a fixed point, one stage contains only inner
rescalings followed by at most one outer exit, hence a direction change
at most C delta_j. On each final frozen set the surviving nonzero row
has exactly the direction of this limiting field. The union of frozen
sets has full area, so it agrees with j_i/rho_i wherever rho_i>0, up to
a spacetime-null set.

The quantile-path current equals HTC's current. At each deterministic
time the CDF is continuous, so the probability rank of an actual
quantile sample is determined by its position, outside a rank-null set.
Consequently the quantile path's a.e. velocity, after disintegration at
(t,x), has no extra rank randomness. Equality of currents identifies it
with j_i/rho_i for dt times probability-almost every point. The cadlag
version just constructed is therefore a genuine velocity V satisfying

    X_t-X_s=integral_s^t V_r dr,
    E TV(V;[-T_0,T_0])<infinity.                     (HBP4.2)

The values at the finite edge-crossing times of each correction were
chosen by right continuity. They do not alter this integral identity.
Countable exceptional ranks parallel to an affine edge were excluded
at the outset and have probability zero.

## HBP5. Scope and independent-audit obligations

The area and Lp estimates in HTC use only inner area fractions and
|eta_D|<=1, so this further thinning preserves them. The refined affine
partition ensures that earlier boundary values remain fixed. Since the
limiting map is a homeomorphism and agrees there with the earlier map,
it preserves the inside of each support diamond; this pays the rank
projection bound used above.

Subject to independent checking of these construction details, HTC can
therefore be realized with bounded cadlag velocities of finite expected
total variation. This removes its path-regularity caveat, but no
martingale property, diffuse-time jump compensator, full tagged phase
support, or stable production is asserted. The paths are deterministic
once their initial color rank is revealed, so they cannot mimic the
unpredictable infinite stable activity needed by the target law.
