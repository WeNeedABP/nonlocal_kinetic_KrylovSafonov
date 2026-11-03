# Independent audit of the balanced orthogonal velocity-source average

Date: 3 November 2026. Auditor: `/root/counterexample`.
Source: `root_balanced_velocity_symmetry_holder.md`, exact frozen Git blob
`39db3185418fc75846af293c9901400f910e18fa`.
Verdict: **NO_GAP_FOUND** in its stated proper-class scope.

I read the complete source and independently reconstructed the new
source average. I also used my complete RCG audit at
`3e12c2318a1e74c047fdc9463223a1cf5e53f158`, which includes the current
RCG source `b8c41cd05eab40f9d0088b3f62fd8ec48707d37d` and its quantitative
constant. This is not an unrestricted-target resolution.

## 1. Actual gradients and both cancellations

Write `G(t,x,w)=f(t,x,b(t,x)+w)`, `A=D_x b`, and `a=b_t+A b`.
The ordinary chain rule gives

    Tf(t,x,b+w)=G_t+(b+w).D_x G-(a+A w).D_w G.

For a FIXED orthogonal R and the asserted identity `G(Rw)=G(w)`,
the velocity chain rule is

    R^T D_w G(Rw)=D_w G(w),

and therefore `D_w G(Rw)=R D_w G(w)`. The time and spatial
derivatives agree at w and Rw because R is independent of t and x.
Substitution at the actual source b+Rw gives the two terms

    (Rw).D_x G,       -a.(R D_w G),

whose weighted averages vanish when `sum p_j R_j=0`.
The remaining linear velocity drift is exactly

    -(sum p_j R_j^T A R_j w).D_w G.

There is no missing transpose, no missing center acceleration, and no
term involving a derivative of R. The latter fact is why the scope
must retain fixed matrices. The bound on the averaged matrix follows
from the operator norm and nonnegative weights summing to one:

    ||sum p_j R_j^T A R_j|| <= sum p_j ||A|| <= L.

No estimate for b_t has entered.

## 2. Source localization and the exact extremal interval

The radial cutoff commutes with every orthogonal R. The resulting
globally defined bounded function remains R-invariant because the
asserted source identity holds throughout the cutoff support.
At |w|<3/4, the physical source satisfies |b+w|<7/8. Marks smaller
than 1/16 stay in the original classical velocity region; hence the
TRUE outer tail can first be discarded with cost C Lambda M.
The inner extremals and material derivative are continuous on this
local patch. Thus an essential source bound transfers to the actual
symmetry sources before the auxiliary cutoff tail is restored.
No continuity of the arbitrary bounded original exterior is used.

For each R, make the change of mark z=R z'. Its determinant has
absolute value one, its Euclidean length is preserved, and

    Ghat(Rw+Rz')-Ghat(Rw)=Ghat(w+z')-Ghat(w).

Even stable rows are carried bijectively to even stable rows with
the same bounds. Therefore each extremal value at Rw equals its
value at w. Averaging the upper inequalities and, separately, the
lower inequalities proves BVS8. The proof does not identify two
actual original coefficient rows.

## 3. Characteristic, matrix and quantitative inheritance

Along x'=b, use P'=-Abar P with final value Id. The derivative of
`Ghat(s,x_s,P_s y)` is the middle expression in BVS8, with the
correct minus sign. Gronwall bounds P and P inverse by 51/50 on
the same H0 strip as RCG. This only needs ||Abar||<=L, not matrix
commutation. The transformed full jump density has the same factor

    |det P| k(s,x_s,P y,P z) |P z|^(-d-sigma)

when k denotes the normalized amplitude. Its stable bounds and
increment evenness are exactly those audited in RCG.

All source and output radii are unchanged. In particular the RCG
ordinary source ball 47/64 stays below physical relative radius
3/4 because `(51/50)(47/64)=2397/3200<3/4`; physical velocities in
B_(9/16) have relative distance at most 11/16 from b and lie inside
the output ball 23/32. The small-radius ordinary parabolic rescaling
at `r=min(1/512,(H0/2)^(1/sigma))` consequently remains available.
It gives `C[(1+L)^(beta/sigma)M+H]` for the velocity seminorm.
The inherited VM25/VSI interpolation is applied to the ORIGINAL
kinetic equation, so it does not differentiate the moving center or
compose a transformed time modulus with b. This proves the stated
Euclidean beta/(1+sigma) exponent with the claimed quantitative
constant.

Every estimate above uses the symmetry collection only through the
zero weighted mean, orthogonality, and weights summing to one.
Consequently no dependence on its size, smallest positive weight,
or particular matrices is introduced.

## 4. Group example and exact scope

For a finite orthogonal group, its average is self-adjoint because
inversion permutes the group. Left multiplication also permutes it,
so its image is contained in the common fixed subspace. It is the
identity on that subspace, hence is its orthogonal projection.
The claimed zero-average criterion follows. In dimension two the
three rotations by 0, 120 and 240 degrees sum to zero and exclude
minus the identity, as claimed.

This establishes a broader proper symmetry class. It leaves arbitrary
solutions, approximate symmetries, and variable symmetry matrices
outside the theorem. The source states these limitations correctly.
