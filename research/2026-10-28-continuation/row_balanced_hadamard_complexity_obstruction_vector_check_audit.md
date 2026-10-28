# Independent matrix and fixed-kernel audit of the balanced Hadamard obstruction

Date: 2026-10-28. Reviewer: `/root/audit_row/vector_entropy_check`.

**CANDIDATE_VERSION:** `row_balanced_hadamard_complexity_obstruction.md`,
blob `78ad0825dc8fa7073de79c2deb43c4d2aee95dba`.
The original reviewed version was `5bb5cace920c33d4158558928d0362cbf5683d0e`;
the final version explicitly adds the measurable-factor convention used
in the proof.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Independent separate-agent written
reconstruction of the complete HCO note. The block-matrix identities,
averaging constants, arbitrary-dimensional factor estimate, repeated-period
argument and single-kernel quantifiers were checked directly. No numerical
experiment or formal proof assistant was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** HCO1--HCO4's coefficient approximation
obstruction and the limited inference in HCO5. The final HCO1 statement
explicitly requires the measurable-factor convention of AWH: Hilbert
factors are strongly measurable and the scalar fields/remainder are jointly
measurable. No
classical solution is constructed; no failure of the original Holder
estimate or of an unspecified finite AWH threshold is established.

**VERDICT: NO_GAP_FOUND** in this stated scope.

## Matrix normalization and coefficient admissibility

Put `m=2N`, where `N` is a power of two. The Sylvester recursion gives
`H_N H_N^T=N Id`. For

    S = [[1,-1],[-1,1]] tensor H_N,

the first factor has eigenvalues zero and two. Therefore
`||S||_op=2 sqrt(N)`. Every entry is a sign, so `||S||_F=m`. The two
block rows and columns cancel entrywise, giving zero sum in every row
and every column. These facts hold also at `N=1`.

The log-polar change of variables is exact:

    |w|^(-d)dw = dq dtheta,  q=log|w|.

Thus a window of length `L` has logarithmic measure `W=omega L`.
The phase partition and radial-cell construction are finite for the
one-window example, hence Borel. Dependence only on `|w|` gives increment
evenness. Since `a0±c` equal `Lambda` and `lambda`, respectively, every
assigned value satisfies the original ellipticity interval. Assigning
either adjacent value at endpoints preserves these facts. The multiplier
is extended by `a0` elsewhere, so it defines an admissible coefficient
on the entire required phase/increment domain.

The nontrivial construction assumes `lambda<Lambda`, as indicated by
`c>0`. When `lambda=Lambda`, this particular obstruction has zero amplitude
and asserts nothing beyond the trivial inequality.

## Averaging, free references and the error constant

Let `mu_P=dz/|P|`. Each phase group has mass `1/m`, and each radial cell
times the full sphere has increment measure `W/m`. The product cell
therefore has mass `W/m^2` under `mu_P times dmu_log`.

The normalized average of `A(z,theta)` on a product cell is independent
of its radial-column index: angular measure is the same full normalized
sphere for every cell, and `A` has no radial variable. It yields a row
constant `a_i`, even when angular and phase dependence are arbitrarily
coupled. Likewise, the normalized average of the common increment field
`d(w)` yields a column constant `d_j`.

The Hilbert term factors under product averaging as

    Q_ij=<b_i,C_j>,
    b_i=average_(P_i) b,  C_j=average_(J_j times sphere) C.

Bochner integration and the triangle inequality preserve the individual
norm bounds `M_b,M_C`. No spatial, angular or radial regularity is needed.
For the cell-averaged error, Jensen gives

    |E_ij|^2 <= (m^2/W) integral_(cell ij) |e|^2
                                      dmu_P dmu_log.

Summing over the partition proves exactly
`||E||_F^2<=m^2 B/W`. The use of average row error, rather than pointwise
row error, is explicit; the latter would only strengthen the hypothesis.

Pair the averaged identity with `S`. Zero row and column sums annihilate
the constant `a0` and both uncharged reference fields. Hence

    c m^2 = <S,Q> + <S,E>.

The cancellation does not charge a bound for `A` or `d`, and therefore
cannot be defeated by choosing those bounds very large.

## The factor estimate in an arbitrary separable Hilbert space

Define operators `B_op,C_op:H->R^m` by their rows `b_i,C_j`. They are
Hilbert--Schmidt because there are only finitely many rows, with

    ||B_op||_HS^2=sum_i ||b_i||^2<=m M_b^2,
    ||C_op||_HS^2=sum_j ||C_j||^2<=m M_C^2.

Their product is the finite matrix `Q=B_op C_op*`. The nuclear norm bound
`||Q||_*<=||B_op||_HS ||C_op||_HS` gives `||Q||_*<=mR`. Equivalently,
take a singular-value decomposition of `S` and apply Cauchy--Schwarz to
the resulting Hilbert-vector pairings; the same bound follows without
any restriction on the dimension of `H`.

Consequently

    |<S,Q>| <= 2 sqrt(N) m R,
    |<S,E>| <= ||S||_F ||E||_F <= m^2 sqrt(B/W).

Divide by `m^2=4N^2`. The first normalized term is exactly `R/sqrt(N)`,
not `2R/sqrt(N)` or `R/sqrt(2N)`. This proves HCO1.3 with its stated
constants. If `B/W<c^2`, it forces

    R >= sqrt(N) [c-sqrt(B/W)],

so bounded factor norm cannot absorb arbitrarily large matrix complexity
at that fixed error fraction. Time-dependent or window-dependent choices
of factors and references obey the same estimate at every good time/window.

## Most fragile step reconstructed: one fixed multiplier for all later tests

The intervals

    I_n=[-n(n+1)/2,-n(n-1)/2)

are disjoint and tile the negative logarithmic axis. Their lengths are
`n`. Since `n/(1/n)=n^2` is an integer, each interval is tiled exactly by
periods of length `p_n=1/n`. Each period has `2N_n` cells, with
`N_n=2^n`. Choose the phase partition once for each index `n`, independently
of any later approximation parameters. The resulting countable piecewise
definition is one Borel, even, uniformly elliptic multiplier. It is chosen
before `L`, `R`, and the approximating references/factors.

Now fix arbitrary finite `L>0` and `R`. For all sufficiently large `n`
with `n>L`, a length-`L` window starting at the left endpoint of `I_n`
lies wholly inside `I_n` and below zero. Retain its first
`M_n=floor(L/p_n)` complete periods. Their total length is

    L_n'=floor(Ln)/n -> L,

and it is positive for all sufficiently large `n`.

For each column index, average over the union of that column's cells
in these `M_n` periods, always including the full sphere. These unions
have equal logarithmic measure `omega L_n'/m`; their coefficient value
on each phase group remains the same sign `S_ij`. Angular averages remain
row constants. The arbitrary common increment field and the increment
factor are averaged over the same column unions, preserving their column
structure and factor norm bounds. The total error on this subwindow is
at most the assumed error `B` on the original length-`L` window.

Thus the already verified matrix argument yields

    B >= omega L_n' (c-R/sqrt(N_n))_+^2.

If the same finite bounds `R,B` are available on every small-increment
window of length `L`, this holds for each of the selected windows even
when their Hilbert spaces and reference fields differ. Sending `n` to
infinity gives `B>=omega L c^2`. The coefficient itself has not changed
during this limit, and no nestedness of its phase partitions is needed.

The bound is attained by `A=a0`, `d=0`, and zero Hilbert term. On each
row inside `P`, the residual has magnitude `c` almost everywhere on
the entire negative log axis, including across block boundaries. Hence
every small-increment length-`L` window has exact averaged error
`omega L c^2`. This verifies the claimed sharp worst-window obstruction.

## Exact limitation and statement precision

The coefficient rules out fixed finite-norm approximations with error
strictly below `omega L c^2` on every length-`L` small-increment window.
It does not exclude membership at an unknown existential sufficient
length unless that length and the prescribed budget satisfy the displayed
strict inequality. Allowing approximation parameters to depend on that
unknown threshold does not license a further conclusion.

No assertion concerns the occupation weights of a particular actual law.
The phase-cube average used in the proof is Lebesgue measure, and the
argument constructs no classical solution. It therefore neither disproves
the original Holder estimate nor proves that sharp-failure-selected laws
must persistently visit the matrix complexity.

The only statement clarification requested during review was that the
Bochner averages require the measurable-factor convention already present
in AWH. The final frozen version now states it explicitly. No material
gap was found in the algebra, fixed-single-kernel construction or its
stated scope.
