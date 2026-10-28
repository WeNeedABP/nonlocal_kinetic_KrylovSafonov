# A Hencl diagnostic with logarithmic separation, Dini blur, and BV velocities

Date: 2026-10-28. Author: /root/l1_countertest.
Status: complete strengthened construction; independent audit requested.
This modifies the INNER schedule and the packing geometry of HTC/HBP.
The earlier frozen sources are unchanged. No velocity martingale or
stable jump compensator is claimed.

## HLG1. Conclusion

For every prescribed 1<=p<2 there are two initially tagged path laws on
any compact physical time interval with all the following properties:

* X'=V, V is bounded and cadlag, and E TV(V)<infinity;
* both spatial occupations have ordinary Lp densities and Lp currents;
* those densities are segregated, so the tag is a Borel function of (t,X);
* both spatial marginals are nonatomic and have full support at EVERY t;
* all spatial moments are finite if Gaussian ranks are used;
* color-zero speeds are uniformly positive and color-one speeds uniformly
  negative; their cross-CDF ranks change strictly on every time interval;
* EVERY same-time opposite-tag subcoupling gamma satisfies

      integral log_+(1/|x-y|) dgamma(t,x,y)<infinity,  (HLG1.1)

  with one finite bound independent of gamma. Domination or bounded
  velocity weighting preserves this bound.

Consequently the LDB/LDN/DDD Dini label-blur conclusions also hold for
this example, in their precise fixed-prior scopes. The countertest now
retains the logarithmic information premise in addition to both ordinary
density/current and cadlag-path facts. Its velocities remain deterministic
from the initial color rank. It is not an actual stable law and does not
resolve or refute the authoritative classical Holder problem.

For the proof choose an internal exponent p_bar strictly between
max(1,p) and 2. Construct in W^{1,p_bar}; the desired Lp assertions
follow from the cellwise weighted estimates below.

## HLG2. A faster inner schedule with the same outer matrix bounds

Choose 0<alpha<1/2, to be fixed after the universal packing estimate,
and L>=4, to be increased last. Set

    s_k=1-(1-alpha)alpha^(k-1)/L,
    s'_k=alpha s_k.                                  (HLG2.1)

The product of the first k inner compression factors is alpha^k.
The raw active-coordinate outer stretch is

    R_k=(1-s'_k)/(1-s_k)=L alpha^(-(k-1))+alpha.

After the preceding k-1 inner compressions its active entry is

    d_k=R_k alpha^(k-1)=L+alpha^k.                   (HLG2.2)

For an elementary diamond choose width

    w_D=eta_D/(R_k-1).                              (HLG2.3)

Its raw off-diagonal entry has magnitude eta_D. Thus the stage-parent
relative outer matrices are still

    M^h_k=((d_k,+/-eta_D),(0,1)),
    M^v_k=((1,0),(+/-eta_D,d_k)),                    (HLG2.4)

and the limiting inner matrices kill exactly the active row. The outer
escape fractions and total escape fraction satisfy

    q_k=(product_{l<k}s_l)(1-s_k)
          <=(1-alpha)alpha^(k-1)/L,
    theta=product_k s_k,
    epsilon=1-theta,
    (1-alpha)/L<=epsilon<=1/L.                      (HLG2.5)

All fractions are measured relative to the affine parent in the original
domain as well as its image. Width and diameter do not enter them.
The paired outer-matrix bound remains ||M^v M^h||<=C L, uniformly in
all depths and eta_D<=1. Therefore HTC's Sobolev construction and its
conditional future estimates hold with exactly the same large-L
criterion C^{p_bar}L^{p_bar-2}<1.

## HLG3. Uniform cone and BV-compatible width choices

At the start of stage j, every active affine matrix A is a product of
j-1 outer matrices. Crude bounds, sufficient here, are

    ||A||<=(4L)^(j-1),
    det A>=L^(j-1),
    ||A^(-1)||<=C 4^(j-1).                          (HLG3.1)

With the maintained row cones, its two positive diagonal entries have
ratio, in either direction, bounded by C(16L)^(j+1). Enlarge an absolute
constant once and put

    M_j=2^20(16L)^(j+3),
    gamma_(j,k)=2^(-j-k-30)/M_j,
    eta_D=gamma_(j,k) r_D,                           (HLG3.2)

where r_D<=1 is the image diamond's half-height. These choices are
uniform over the affine parents at fixed j,k. The row-cone calculation
in HTC3 gives a stage direction change at most C2^(-j-20), so the final
cones can still be kept inside kappa<1/8. The physical velocity change
of one outer correction is at most C M_j eta_D. Hence

    (C M_j eta_D)/r_D<=C2^(-j-k-30),                (HLG3.3)

which is HBP's summable expected-variation condition.

Write

    Gamma_(j,k)=gamma_(j,k)/(R_k-1).

The actual half-width is w_D r_D=Gamma_(j,k) r_D^2. In particular
these are parabolic-aspect rhombi, but Gamma is fixed throughout each
stage and inner depth. Uniformly,

    log_+(1/Gamma_(j,k))
       <=C_alpha (j+k+1) log(2L).                  (HLG3.4)

Impose also the common half-height cap

    r_D<=r_max(j,k)=2^(-3j-k-30)alpha^(k-1).         (HLG3.5)

The current inner affine inverse has norm at most
C alpha^(-(k-1))4^(j-1). Thus both image and preimage diameters tend
uniformly to zero at the required inner depths, and the completed
stage changes of maps and inverses are summable in j. These are the
homeomorphism convergence requirements of HTC4. The logarithm of this
cap is bounded by the same right side as (HLG3.4).

## HLG4. A logarithmic-entropy packing lemma

Let U be a bounded convex polygon with at most a fixed finite number
of sides, diameter bounded by an absolute constant, and inradius r_U.
Fix 0<Gamma<=1 and 0<r_max<=1. Then U can be covered up to a null set
by disjoint closed rhombi D, with interiors inside U, half-height
r_D<=r_max and half-width Gamma r_D^2, such that

    sum_D |D| log_+(1/r_D)
       <=C |U| [1+log_+(1/r_U)+log(1/r_max)
                                      +log(1/Gamma)].        (HLG4.1)

The constant is universal for the fixed side-count bound. The closures
may share edges; these null edges are retained as frozen boundaries.

Here is a direct proof, avoiding any differentiation basis assumption.
Such rhombi TILE the plane by the lattice generated by
(Gamma r^2,r) and (Gamma r^2,-r). For a bounded finite-polygon open set
of area A, total boundary length P and N edges, choose

    r=min(r_max,1,A/(K P),sqrt(A/(K N))),            (HLG4.2)

where K is one fixed sufficiently large absolute number. Keep every
tile whose closure is inside the open set. Only finitely many tiles
are kept. A missed point lies within distance 3r of the boundary.
The area of that boundary neighborhood is at most C P r+C N r^2,
by covering each edge with a rectangle and its endpoint disks. Thus
the remaining area A' is at most delta A, where delta=1/16 can be
ensured by K. Remove the kept closed tiles and repeat.

Let P',N' be the perimeter and edge count of the new open remainder.
A kept tile has area 2Gamma r^3, perimeter at most C r and four edges.
Consequently

    P'<=P+C A/(Gamma r^2),
    N'<=N+C A/(Gamma r^3).                           (HLG4.3)

For successive rounds write A_n,r_n and ell_n=log(1/r_n)>=0. The
definition of r_n gives P_n<=A_n/(K r_n) and
N_n<=A_n/(K r_n^2). Equations (HLG4.2)--(HLG4.3) imply, whenever the
next remainder is nonempty,

    ell_(n+1)<=2ell_n+log(A_n/A_(n+1))
                                      +C+log(1/Gamma).      (HLG4.4)

The cap term cannot be larger than ell_n. The square-root edge-count
term gives only (3/2)ell_n and half the area-ratio logarithm, which is
dominated by the displayed bound.

Since A_(n+1)<=delta A_n and delta<1/2, multiply (HLG4.4) by A_(n+1)
and sum. The term with 2ell_n is at most 2delta sum A_n ell_n. Also

    A_(n+1) log(A_n/A_(n+1))
       <=delta log(1/delta) A_n,

because r log(1/r) is increasing on [0,delta]. It follows that

    sum_n A_n ell_n
       <=C A_0 [ell_0+1+log(1/Gamma)].              (HLG4.5)

The chosen tiles at round n have total area at most A_n. For the
initial convex polygon, A_0/P_0>=r_U/2, and its bounded side count
also gives sqrt(A_0/N_0)>=c r_U. Thus
ell_0<=C+log_+(1/r_U)+log(1/r_max). This proves (HLG4.1).
The remainder areas tend geometrically to zero, so this is an actual
almost-everywhere covering. Every retained tile boundary is frozen
when subsequent affine cells are formed, as required by HBP.

## HLG5. Logarithmic size through one inner construction

Use HLG4 independently in every affine parent image, with the uniform
Gamma_(j,k),r_max(j,k) from HLG3. All initial parent images and all
pieces subsequently used as affine parents are convex polygons with
a uniformly bounded number of sides. Outer annuli are split into their
four triangular pieces. Inner survivors are diamonds.

The inner IMAGE diamond of D has half-height r_D and half-width
s'_k Gamma_(j,k)r_D^2. Since alpha/2<=s'_k<=alpha and Gamma r_D<=1,
its inradius is bounded below by c alpha Gamma_(j,k)r_D^2. An outer
IMAGE triangular cell has inradius at least c Gamma_(j,k)r_D^2,
because 1-s'_k>=1/2. Therefore the logarithm of either inradius is at
most

    C_alpha+log(1/Gamma_(j,k))+2log(1/r_D).           (HLG5.1)

Area averages can be computed in the parent image or original domain:
the current parent map is affine and has constant Jacobian. Moreover
the inner-survival and outer-exit area fractions are the same for
every packed diamond at that depth. Thus conditioning on either event
does not bias the area-weighted average over the packed diamonds.

Combining (HLG4.1), (HLG5.1), and (HLG3.4)--(HLG3.5), there is a
UNIVERSAL finite K_0>1 such that the conditional mean logarithmic
inradius after k-1 inner survivals, and the mean logarithmic inradius
of a depth-k outer image cell, are bounded by

    K_0^k [ell_parent+C_alpha(j+1)log(2L)].          (HLG5.2)

Here ell_parent=1+log_+(1/r_parent). To see the dependence of constants,
each step multiplies the previous mean by at most twice the universal
packing constant and adds C_alpha(j+k+1)log(2L). Increase K_0 once to
sum that affine-in-k forcing. Its multiplicative value does not depend
on alpha or L; alpha occurs only in the additive coefficient C_alpha.

NOW fix alpha so small that alpha K_0<1/4. The normalized outer-depth
distribution q_k/epsilon is at most C alpha^(k-1), by (HLG2.5).
Summing (HLG5.2) against it gives a one-stage estimate

    mean ell_new_escape_image
       <=K_1 ell_parent+C_alpha(j+1)log(2L),         (HLG5.3)

with a finite K_1 independent of L. The faster schedule is what pays
the possible multiplicative growth of logarithmic packing scales.

## HLG6. Summation over alternating stages

Let E_j be the affine outer-escape cells after completed stage j,
partitioned into their convex pieces. Their total ORIGINAL-domain
area is epsilon^j. Let A_E be the affine derivative of F_j on E.
The paired-matrix estimate gives the uniform bound

    |A_E|<=C(CL)^{ceil(j/2)}=:Z_j.                  (HLG6.1)

Let T_j be the mean of 1+log_+(1/r_in(F_j(E))) over these cells,
weighted by their original areas and normalized by epsilon^j.
Exact parentwise area fractions make (HLG5.3) applicable with these
weights, so

    T_j<=K_1 T_(j-1)+C_alpha(j+1)log(2L).

Thus T_j<=C_alpha log(2L) K_2^j after increasing K_2>max(K_1,1).
Crucially K_2 is independent of L. Since E=A_E^(-1)(F_j(E)), its
original inradius is at least r_in(F_j(E))/||A_E||. Consequently

    sum_{E in E_j}|A_E||E|[1+log_+(1/r_in(E))]
       <=C Z_j epsilon^j [T_j+j log(2CL)+1].        (HLG6.2)

Choose L last, large enough for the W^{1,p_bar} estimate and for
sqrt(C) K_2/sqrt(L)<1/2. Because epsilon<=1/L, the sum of the right
side over j is finite. We have therefore proved the previously
unpaid HLC geometric budget

    sum_j sum_{E in E_j}|A_E||E|
                           [1+log_+(1/r_in(E))]<infinity.    (HLG6.3)

All choices of alpha,L, widths and diameter caps were made in a
noncircular order: universal packing constant, alpha, then sufficiently
large L, then the explicit stage/depth caps and the actual packings.

## HLG7. The conditional future Lp estimate and logarithmic potentials

Fix an escape cell E after stage j. Future modifications stay inside
its affine parent partition and preserve its boundary. Conditional on
original-area sampling in E, another outer escape has probability
epsilon at each completed stage. A point frozen after n further stages
has derivative norm at most

    C(CL)^{ceil((n-1)/2)} |A_E|.

Summing its p_bar-th power with the weights theta epsilon^(n-1)
shows, by the same large-L condition, that

    ||DH||_{L^{p_bar}(E)}<=C_* |A_E||E|^(1/p_bar),  (HLG7.1)

uniformly in E,j and all packing choices. This is the conditional
estimate required in HLC2, not an inference from a global Sobolev norm.

For a convex cell with inradius r_E, contraction about an inball center
shows that its boundary strip of width delta<=r_E has relative area
at most C delta/r_E. Hence for q=p_bar/(p_bar-1),

    ||log_+(1/dist(.,partial E))||_{Lq(E)}
       <=C_q |E|^(1/q)[1+log_+(1/r_E)].             (HLG7.2)

Holder, (HLG6.3), and (HLG7.1)--(HLG7.2) give

    sum_j sum_{E in E_j}
       integral_E |DH(z)| log_+(1/dist(z,partial E))dz
                                                        <infinity. (HLG7.3)

At a point frozen at stage n, define Phi as the sum of the displayed
cell-boundary logarithms for its earlier stages j<n. If opposite-color
points freeze at stages n<m, the later point lies in an escape cell
of stage n and the earlier point lies outside it. Their distance is
therefore at least the later point's distance to that cell boundary.
Thus log_+(1/|z-z'|)<=Phi(z)+Phi(z'). Equation (HLG7.3) makes these
potentials integrable against either bounded-profile occupation.
This proves the ALL-subcouplings logarithmic estimate, exactly as in
HLC1. Equal-time physical spatial distance differs from |z-z'| under
(u,v)=(x-t,x+t) only by the fixed factor sqrt(2).

## HLG8. Compatibility with BV velocities and full spatial support

The packing used above has eta_D/r_D=gamma_(j,k), so (HLG3.3) pays
HBP's expected variation and expected sup norms. Future supports lie
inside open affine cells and all piece edges remain fixed. The finite
edge-intersection argument and the uniform correction series of HBP
therefore give bounded cadlag velocities with finite expected total
variation. The new inner factors do not alter any of those arguments:
inner compression changes no row direction, and every outer correction
has the same finite polygonal-piece structure.

Tile the unit-square construction over the plane as in HTC5, and use
the positive Gaussian rank profile from the separate Gaussian note.
HFS's strict-monotonicity argument gives full support and no atoms at
every time. Gaussian unit-interval suprema are summable. On a compact
time strip only uniformly finitely many second tile indices correspond
to each first index. Therefore the logarithmic integral (HLG7.3),
the expected BV budget, and the ordinary Lp density bounds all sum
over the tiles with those Gaussian weights. All spatial moments follow
from the bounded displacement of H from the identity.

The logarithmic potential bound remains valid for points in different
tiles: the earlier frozen point is still outside the later point's
escape cell. Add the harmless fixed distance/coordinate constants and
integrate the finite total occupation mass. This proves (HLG1.1) on
each compact physical time interval, uniformly over all subcouplings.

## HLG9. What is and is not removed

The original HTC/HBP existence proof did not control logarithmic packing
cost, and HLC correctly left that premise unresolved there. This new
schedule and entropy-controlled packing supply a DIFFERENT realization
for which the premise is paid. The old sources need no retrospective
change of their claims.

The combined deterministic countertest now includes both Lp currents
below two, full nonatomic spatial support, bounded BV/cadlag velocities,
and the entire all-subcouplings logarithmic/Dini package. Its cross-rank
still changes. A proof of stable-law rigidity cannot use only these
displayed marginal, information and path properties.

The remaining omitted hypothesis is substantive: these velocities are
known from the initial color rank and need not be martingales. They
have neither the target's unpredictable stable jump source nor full
tagged phase support. No martingale realization, sharp classical
failure sequence, or target counterexample follows from this note.
