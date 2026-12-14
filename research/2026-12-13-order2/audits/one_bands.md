# Independent audit of the one-dimensional decision rule

**NO_GAP_FOUND in scope.** I checked the integer cutoffs, tracking and
simultaneous-loss argument in
§§2–7 of research/2026-12-13-order2/proof/one.tex against the target in
audit_packet.md. The source bytes give blob
84d233454ab7867a29c2374a1e93131495df89e8. I took the small-disturbance
event of lines 264–271 as input. This verdict does not certify its
martingale probability estimate or the subsequent PDE transfer.

## Which times can matter

For a test at level $j$, the observed part of its block has length at
most $H\tau_j$. A pulse in the previous cell of $i<j$ has age at least
$(1-\zeta)\tau_i>H\tau_j$. For the latest cell,
$0\le d_i-e_i\le\zeta\tau_i$ because the start itself is included.
This works if the latest potential is fake, is in a stopped pulse, or
lies in an unused slot. Every actual pulse jump already made in the
latest cell is at least as old as $e_i$. A nonerased test has
$d_j\ge e_j>4\tau_{j+M+1}>\zeta\tau_j$. The cap $n>M+1$ on the
length still gives this for $j$ close to $n$.

Under independent shifts any one type of potential time has expected
count $u/\tau_i$ in a window of length $u$. This follows by averaging
the translated cell lattice, including for unused windows. For a
positive length $p$ use $u=4\tau_{i+p}$, and for $E_i=1$ use
$u=2H\tau_{i+p+1}$ even when $p=0$. The case $(0,0)$ requires only
probability at most one, while the capped value $p=n$ has $E_i=0$.
Summation over the $2m+1$ types gives the claimed age bound.
An independent uniform shift over a block makes the cell index
independent of the age within that cell and of the identically
distributed potential times there. This argument precedes
conditioning on separation.

* Beyond $i+m_i$, a jump in the block can only reach $i+m_i+1$,
  with $E_i=1$. There it is older than $4\tau_j$, leaving the final
  two cells in weak mode. If $m_i=n$ there is no level beyond this
  interval.
* At a short endpoint $j=i+m_i$ with $m_j>0$,
  $d_j-d_i<\zeta\tau_j$. Separation forces
  $u_i\le u_j-b^{-3}\tau_j$. The source slot has width at most
  $b^{-100}\tau_j$. A jump in the block is therefore known before
  the latest cell starts. It may spoil the previous weak forecast.
  The single forward test is the appropriate guarantee.
* For a long source, put $A=A_0$, $g_1=\lfloor m_i/A\rfloor$ and
  $g_2=\lfloor m_i/A^3\rfloor$. We have $g_2\ge10^5 A$ and
  $A^2g_2\le g_1<A^2(g_2+1)$. The two forbidden intervals are
  disjoint, and their entire span has endpoint ratio at most
  $5A^3(1+1/g_2)<A^5$. A gap is available even at equality with
  a window exponent.
* If a potential time is latest, all strictly earlier windows below
  the gap have age at least $b^{-G_p}\tau_i/4>H\tau_j$ for every
  $j=i+l$ in the band. The latest time itself is always included in
  the recent collection when used, even if its own exponent lies
  below the gap. All earlier windows above the gap are within
  $b^{-Ag/2}\tau_i$ of it. Since $m_i\ge Ag$, the whole recent
  collection has age at most $5b^{-Ag/2}\tau_i$. A cell start as
  latest time leaves this collection empty.
* If $l>M$, then $g>M$ and $Ag/2>l+M+2$, so this age is shorter
  than $d_j-\zeta\tau_j$. For $l\le M$, separation puts the entire
  source slot away from $u_j$ by at least $b^{-3}\tau_j/2$.
  A recent jump cannot be on the earlier side since $Ag/2>l+5$.
  Thus a single net correction is valid across the surviving band,
  including when the latest potential was unused. A skipped test
  inside the band does not affect another one.

## Tracking under overlapping defects

A weak pulse can start with arbitrary state. Nearest rounding at each
ring gives a request at most $b^{-8}r_j/[2(1-\zeta)]$ for the right
endpoint. Once a plus occurs, the remaining small disturbances change
that forecast by $O(b^{-q})$ in position units. If the previous cell
also completed its weak pulse without a further uncorrected impulse,
the left forecast incurs only the analogous disturbance and
$O(m\zeta)$ from all current-slot marks, including recovery marks.

In clean recovery the first request is bounded by
$K r_j/[2(K-\zeta)]$ even after negatives. At the later dyadic steps
the normalized upper bound for requests is
$O(b^4 f(b^{-q}+m b^{-8}))=O(m b^{-7/2})$ since $f\le K$.
Here $2^p\le b^4$ on unflagged sign arrays and $m>4\log_2 b$.
The final step has no subsequent weak pulse. In the velocity reset,
the pre-plus velocities can differ from the final lattice velocity by
$O(m r_j)$, which costs $O(m\zeta)$ in position. In a line cell the
successful velocity error is controlled by the position error in that
slot divided by the remaining time, plus jitter. The next boundary
position has a fresh error from the post-plus disturbances alone.
This avoids growth over $H$ cells. The request bound fits both caps
by $b^{a-q}=b^{-0.01}$ and $b^{4-q}=o(1)$.

The relevant classification is by actual jumps **within the current
block**. Charges for possible but unrealized jumps only lower the
claimed score. The following cases cover all surviving levels after
subtracting recent impulses.

| Actual earlier jumps | Guaranteed test | Sufficient charge |
| --- | --- | --- |
| A short endpoint jump, with any other earlier jumps | Current weak right endpoint | $T-T_1$ |
| Only $E_i$ jumps, at least one | Both weak endpoints | $T-T_w$ |
| None | Normal schedule through the latest slot | $I_h$ |

The first row takes precedence even if the short jump lands after
the previous slot in the preceding cell. In the second row there is
no uncorrected large jump in the last two cells. Forced weak mode also overrides the
normal last recovery cell or reset cell. In the third row $h=0$ uses
the right weak forecast, $1\le h<K-1$ uses both, $h=K-1$ uses the
recovery lattice, and $h\ge K$ uses the line test.

After the current slot the level makes no further jumps before $t$.
Deleting an actual later impulse $w$ of age $u$ from the observed
pair subtracts exactly $(uw,w)$ while retaining the realized finer
increments. Future finer decisions need not be replayed. All required
estimates on those increments hold pathwise on the event being used.

## Rounding, background and prices

For a long pulse source, $Ag/2>(P+2)g+a+6$ more than absorbs the
factor $30m$ in the ignored position contribution. In level units
the sum of the velocity and position errors over sources is at most
$2b^{-a-4}\sum_{l\ge1} b^{-l}$ since $g\ge j-i$. This covers arbitrarily
many overlapping retained bands. The strong test first recovers the
exact lattice velocity, so no factor $H$ multiplies a velocity
rounding error in the position test.

For a background mark indexed by $i$, it is small for $j<i$ and
covered by the age interval for every $j\ge\max(1,i)$ in whose
current block it lies. The convention $i=0$ overcounts the length
by one, harmlessly. A long correction used at $j$ has $e-j\ge M+6$,
giving $u\le2H b^{-5}\tau_{j+M+1}<d_j-\zeta\tau_j$. The charge
for the last $M+6$ levels therefore suffices. Summing $r_e/r_j$
over levels for each entry costs at most $(1-b^{-P})^{-1}<2$.
This proves the extra erasure count even if all background entries
share one terminal index. At a remaining level the joint normalized
errors are at most $(2+2H)b^{-a-4}=o(\theta)$ from the background.
They add to the pulse error and the $O(b^{-q})$ tracking error.

The two background mesh cardinalities have product at most
$C H b^{2P(e-i)+2a+8}$, within the stated allowance. The long pulse
mesh has at most $12m b^{Pg+a+g+4}+2$ points. The weights hence sum
as claimed even for ordered sequences of repeated background entries.
If the witness list exceeds the budget $nT$, the proposed lower
bound is already nonpositive since these prices are included in the
charges. Skipping everything then suffices.

For the Poisson counts the size annulus has mass bounded by
$C b^{i+1}$ before the factor $\lambda$. Multiplying by the time
cutoff $2H\tau_e$ gives the exponent $2-r$, including $i=0$.
Disjoint size and terminal-level classes of marks give independent
counts. For $r\le B$ one has $2-r+kD_r=2+zr\le 2+zB$. For $r>B$
the exponent is at most $2-\epsilon r$ after choosing $B$ because
$k(2P+0.02)<1$ uniformly. The factor $\lambda H$ therefore controls
both pieces even when many marks use the same list.

The long loss bound charges the source itself and counts fictitious
indices beyond $n$ at nonnegative cost. Its excess after multiplication
by $k$ and subtraction of $m_i$ is at most $z m_i+2-0.15g$.
Using $g\ge m_i/A^3-1$ yields the specified negative margin.
For full short intervals a source inside their union lies strictly
before its covering endpoint, since that endpoint has length zero.
Its successor is thus multiply counted. Distinct sources have
distinct successors, proving the overlap inequality also for nested
intervals. Full-interval erasures are charged once per union index.
All other duplicate losses have the favorable sign.

## Finite stress checks

I ran the following supplemental checks with integer and rational
arithmetic. The arguments above handle unbounded lengths and counts.

* At $P=P_+=100$ and $10^6$, with $A=1000(P+1)+1$ and
  $z=1/(100M)$ as a worst-case endpoint, I tested 4,663 lengths per
  parameter. Starting with $M+1$, I added values above $M$ of
  $(c+\delta)A^d+\delta'$ for $d=1,3$, both perturbations in
  $\{-1,0,1\}$, and $c=\lfloor2x/A\rfloor,10x,x,4x$ for $x=M$
  or one of the first 64 window exponents. The two branches were
  selected 2,719 and 1,944 times. All age separation, band size,
  position exponent and long loss inequalities passed.
* With $K=8,H=96$ as representative cell classes, I checked 4,448
  local score configurations per parameter over seven cell indices,
  zero to three charges of each coarse type, all possible actual
  counts among the short and $E_i$ charges compatible with the
  available earlier cells, and optional erasure. No attainable
  score fell below the claimed bound.
* For a reduced combinatorial cutoff $M=3$, I exhausted 488,275
  arrays of lengths in $\{0,1,2,3,4\}$ for $2\le n\le8$.
  Both union inequalities and $kT U_f-S_f\le z'n$ passed, including
  intervals truncated by the last index.
