# Author check of the annular moment argument

CANDIDATE_VERSION: APO39 v1, Git blob
`8e8a091118a0442d773ab1943eecae14e7172d03`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Self-review by the author,
11 December 2026. Written reconstruction, not an independent report
or formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The annular transfer, one-copy energy,
high-frequency averaging, constants as the moment exponent tends
to one, and modifications to the BFO39 v1 classical transfer. The
ambient exact problem at general order is outside the theorem.

VERDICT: NO_GAP_FOUND in the stated restricted class.

ISSUES: No blocking issue found. In §3 the averaging operator bound
is used for smooth cutoff factors in position frequency. The displayed
frequency regions in §5 mean smooth localizations supported in the
specified annuli, with fixed-scale symbol derivatives. There is no
sharp ball multiplier assumption at an exponent different from two.

MOST_FRAGILE_STEP_RECONSTRUCTED: Write $u$ for the input Fourier
frequency dual to velocity. Free flight of length $s$ gives
$u=\eta+s\xi$. The Gaussian compensator on the high-frequency
branch has exponent
$$
 [-a^2|\xi|^2-b^2|\eta|^2+c^2a^2|\xi|^2+c^2 r^2|u|^2]/2.
$$
Since $r s\le a$ and $r\le b$, this is bounded above by
$-(a^2|\xi|^2+b^2|\eta|^2)/4$ at fixed small $c$. The same
bound on the velocity component, up to a constant in the exponent,
holds on the low branch at widths $a',r'$, since there
$a'|\xi|\le2$ and $r's\le a'$. The dimensionless derivatives
of the high multiplier before applying the high cutoff are uniformly
integrable, giving its convolution $L^1$ bound by integration by parts.
The cutoff is the difference of the identity and a uniformly bounded
$L^1$ convolution, even if $a'/a$ is large. At exponent two, time
averaging for fixed $u$ over the velocity Gaussian of width $1/b$
costs at most $C/(hb|\xi|)$. Thus the norm is at most
$C_d 2^{-j/4}$ on $|\xi|\ge2^{-j/2}/a$. The interpolation parameter
between one and two is $2\gamma$, producing $2^{-j\gamma/2}$.
The gain, arrival, and absorption constants that multiply the unknowns
are bounded independently of $p$, except for the indicated sums with
cost $O(1/\gamma)$ or $O(1/\gamma^2)$. Combined substitution gives
a feedback coefficient $C_d(L/\gamma+(L/\gamma)^2)$.

SOURCE_AND_HYPOTHESIS_CHECKS: At scale $R$, the arriving cube bound
uses the actual $p$th annular integral at each fixed sender, costing
$R^{-d-\sigma} R^{d/p}=R^{-\sigma-d\gamma}$. The source bound is
applied before averaging over the potentially singular sending law.
Receiver convolution costs no additional inverse small width. For
$R\ge r'$ the index $k-\lceil j/(2P)\rceil$ has smaller or equal
width and larger or equal dyadic weight. For smaller $R$ it suffices
to count $j+1$ terms. The polynomial weight at the initial end is
integrable even after differentiating, by the stated choice of $N$.
For bounded-away-from-zero radii $r^\delta F(r)$ is bounded, since
the trivial Gaussian exponent at infinity is
$\delta-d(P+1)\gamma<0$.

BFO39 v1 uses strong $L^1$ compactness and positive-age local density
bounds on bounded velocities. The smooth weights in APO39 dominate
every such compact. The cube sum for the genuine launch is bounded
because $\sum m_j^p\le (\max m_j)^{p-1}$, and $p>1$ is fixed before
the flight test approximation. In the equation realization the
finite-annulus constraints are imposed on the row extended by the
floor; selecting the unconstrained paired extremum instead would
lose (1). The supplied dense-list construction avoids that loss.
