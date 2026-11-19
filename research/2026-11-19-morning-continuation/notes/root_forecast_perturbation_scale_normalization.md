# The forecast perturbation size need not change the Holder exponent

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **FPN32**, version 1.
Status: scaling corollary of the exact FHP32 proper-class theorem;
independent review requested. It does not enlarge the unrestricted class.

## 1. Sharpened parameter dependence

Use precisely FHP32's original target and extra hypothesis, frozen in
`native_forecast_relative_square_perturbation_holder.md`, blob
`46fd1b7e58b7241903ba4a6913965de91fb85826`. Its reference has at most
N deterministic temporal switches between scalar affine forecast rows,
and the original multiplier obeys the full relative-square bound

    sup_(original equation base) int |k-a|^2/a nu <= M.

Fix d,s,lambda,Lambda and N, and write sigma=2s. Apply FHP32 only to
the normalized class with perturbation parameter at most one. It gives
some beta in (0,1) and C0 depending only on these FIXED data. Then,
for arbitrary finite M, the same beta works, with the more precise bound

    ||f||_(C^beta((1/2,1) x B_(1/2) x B_(1/2)))
       <= C (1+M)^((1+sigma)beta/sigma)
                      [||f||_(L-infinity(D))+||h||_(L-infinity(Q))].
                                                               (FPN1)

Here C and beta are independent of M, the switching times, all scalar
forecast parameters and their focuses. This does not remove dependence
on the fixed complexity N. The exponent beta is qualitative; no numeric
value is claimed.

## 2. Normalize the full mark cost on an interior kinetic patch

Choose once and for all a structural radius r_*<=1/16 so small that
r_*^sigma<=1/16. Put

    r=r_* (1+M)^(-1/sigma).

The exact relative-square scaling of FHP4 gives normalized cost
r^sigma M<=1. A Galilean kinetic change of radius r preserves all
original stable bounds, increment evenness and the at-most-N-switch
reference class. In particular it does not approximate a measurable
coefficient by a frozen one. The transformed source is r^sigma h.

Here is an explicit local-domain check. For an original point
z0=(t0,x0,v0) in the target region, take

    t_end=min(1,t0+r^sigma/4),       t_start=t_end-r^sigma,
    t=t_start+r^sigma t',
    x=x0+v0(t-t0)+r^(1+sigma)x',
    v=v0+r v'.

The whole standard rescaled strip [0,1]xB_1xR^d maps into the original
D: its spatial points lie in B_1 because |x0|<1/2, |v0|<1/2 and
r^sigma,r are at most 1/16. Its equation velocity ball maps inside
the original B_1. Its initial time is positive, since t0>1/2 and the
elapsed strip is at most 1/16. At the point z0 the normalized time is
at least 3/4 and strictly below one, while x'=v'=0. If the end equals
one, no original future value beyond t=1 has been introduced.

Full receiving velocities are retained exactly: at each fixed original
time and position, varying v' over all R^d varies the original v over
all R^d. The transformed bounded function therefore has no invented
exterior values. The original coefficient/source hypotheses are only
used at the mapped equation departures, which remain inside Q.

## 3. Convert the local estimate into the required Euclidean norm

There is a structural c>0 such that whenever two target points z,z'
have Euclidean distance at most c r^(1+sigma), the patch centered at z
places BOTH inside its rescaled target region. Indeed

    |Delta t'|<=r^(-sigma)|Delta t|,
    |Delta v'|<=r^(-1)|Delta v|,
    |Delta x'|<=r^(-1-sigma)(|Delta x|+|v0||Delta t|).

The last coefficient dominates the first two because 0<r<1. The
normalized spatial and velocity coordinates stay inside B_(1/2),
and the normalized times stay above 1/2 and below one. In the case
t_end=1 the latter upper bound follows from the original t'<1,
rather than from a nonexistent uniform margin to the final edge.

The M<=1 theorem on that patch consequently gives

    |f(z)-f(z')|
       <=C0 (||f||_infinity+r^sigma||h||_infinity)
                    r^(-(1+sigma)beta)|z-z'|^beta.       (FPN2)

For pairs separated by at least c r^(1+sigma), the trivial bound
2||f||_infinity gives the same inequality with a structural constant.
The supremum term of the Holder norm is already bounded by ||f||_infinity.
Finally substitute the chosen r in FPN2 and absorb the fixed r_* into C.
This proves FPN1 without a covering multiplicity loss.

## 4. Scope

The finite full relative-square norm is still essential. An arbitrary
elliptic row can be replaced by a reference below a cutoff only at a
cost whose M generally diverges as that cutoff tends to zero. FPN1
then has a diverging constant and cannot be passed to the unrestricted
target. The new statement clarifies parameter dependence within the
already specified proper class; it supplies no bound for FCF18.
