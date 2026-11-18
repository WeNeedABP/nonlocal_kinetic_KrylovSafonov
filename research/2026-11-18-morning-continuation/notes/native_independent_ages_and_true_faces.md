# Independent kinetic ages and the true order-statistic face

**MTA29 v2.** 18 November 2026. This is a tensorization of the
stopped-law current with independently chosen physical ages. A terminal
comparison requires a mixed-face estimate, which this result isolates.

Let $i\in\{0,1\}$ be the immutable common color. Draw the original
conditional path and independent continuous threshold separately in
each of $k$ slots as in OTR29. Work with one fixed cap and the original
law on each slot. For each slot $j$ choose a separate deterministic
physical observation time $s_j$, terminal horizon $T_j>s_j$ and
age $h_j=T_j-s_j$. Let $g_i^j$ and $b_i^j$ be the observed (not
normalized) one-slot good and already-failed phase densities at that
individual time through TKH29. A tuple survives at the time vector if
at most $q-1$ of the $k$ individual failures have already occurred at
their individual cutoffs. Its exact color subdensity is
$$
  P_i(\mathbf s,\mathbf T;\mathbf y)=
    \pi_i\sum_{|S|\le q-1}\prod_{j\in S}b_i^j(y_j)
                         \prod_{j\notin S}g_i^j(y_j).                 \tag{1}
$$
This is a genuine fixed family of conditional independent records.
It does not evaluate a single stopping time against a vector-valued
time order. At each fixed set of the other cutoffs its $d$-direction
is an ordinary stopped/continued one-coordinate evolution. The same
latent color $i$ appears in every factor, and a terminal classifier
can evaluate the actual sharp field at its slot's own time.

Indeed write $P_i$ as $\pi_i(p_i^d U_i+g_i^d D_i)$, where
$p_i^d=g_i^d+b_i^d$, $U_i$ is the sum of products over the other
slots with at most $q-2$ failures, and $D_i$ is their sum over
exactly $q-1$ failures. For $q=1$ put $U_i=0$.
Keeping every other time and horizon fixed, the $p_i^d$ term has the
unrestricted physical row and the $g_i^d$ term additionally has the
one true single-slot sink. Hence the exact source in direction $d$ is
$$
                  -\pi_i D_i(\mathbf y_{-d})\,\xi_i^d(ds_d,dy_d).
\tag{2}
$$
It includes every marked or continuous individual receipt and uses the
correct other-slot statuses at their own times. The smoothed physical
terms combine into positive conditional effective row coefficients;
each source numerator is a genuine bounded even-row posterior. A
fixed mask of KBG29 may likewise be included in (1)--(2); the marked
coordinate then has its selected contemporaneous receiving phase.

Applying PBS29's paired inequality in the sole moving direction,
and writing $F=\int P_0^{1-\theta}P_1^\theta$, gives
$$
 d_{s_d}F\ \ge\ -{\gamma\over h_d}F\,ds_d-dD_d,\qquad
 \gamma=C R^2\theta(1-\theta)/\ell,                                 \tag{3}
$$
where $D_d$ is the true Euler debit of (2). The unbounded-gradient
version is applied only when that debit is justified by a finite
positive-floor comparison, such as the fixed positive kinetic background
mixtures of KBG29. The regular tilted harmonic Brier prior version has
bounded gradients at each fixed finite prior without such a comparison.
No factor $k$ occurs in $\gamma$: only slot $d$ has advanced.
Thus $W=\prod_j h_j^{-\gamma}$ has the integrating-factor sign in
each direction, with direction's sole debit $W\,dD_d$.

For a rectangular ordered sweep from the coarse to fine faces this
last statement sums over its coordinate segments. In an independent
Lebesgue horizon average, the one-coordinate time singularity
$h_d^{-\gamma}$ at the true slot receipt is integrable when
$\gamma<1$. In a full product of independent horizon integrals the
corresponding product kernel is integrable by Tonelli. This does
not bound an actual mixed-face measure or suppress factors at a fixed
fine endpoint of some *other* slot. In the sweep $1,\ldots,k$ with
a common fine cutoff $h_0$, advancing slot $d$ already incurs
$h_0^{-\gamma(d-1)}$ from the slots fixed on their fine faces.

An initial selection entirely inside each good status, normalized
separately under each original color if desired, ensures all untouched
slots are good almost surely when frozen at that very initial time. It is legal when this conditional
selection retains positive compact mass; its initial deficit and
conditional data must be checked for the selected law. Then (2) is
identically zero until $d\ge q$. At the first possible $q$-th
receipt all $q-1$ preceding coordinates may have failed. More
generally among $d-1$ previously advanced slots at most $q-1$ are
failed on each side of a source/opposite-pattern comparison.
Thus at least $\max(0,d-1-2(q-1))$ of those previously advanced slots
are good on both sides before any optional background masks are
subtracted. Genuine TKH separation on an unmasked such slot can
be used at its *own* fine endpoint while the new receipt advances at
an arbitrary age. There need not be any such slot in the first
$2q-1$ coordinate directions.

For $q=1$ and no masks, (1) is simply a product of the one-coordinate
good subdensities and $F$ is $\pi_0^{1-\theta}\pi_1^\theta$ times
the product of their conditional one-slot affinities. The single prior
factor cancels under coarse normalization. Thus a
favorable frozen guard factor can cancel from both sides on
normalizing the coarse comparison. Neither the separate integrability
gate nor the large number of later good slots settles the first
unprotected mixed faces. A full application needs a sweep, other
time-vector comparison, or a marked estimate that pays those true
faces with their displayed weights.

Sources: PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c; TKH29
v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49; OTR29 v1
28004b5d430372115f827be856dee0fe159d54aa; KBG29 v1
336340df57112d9f8a325ad88fac9104fffc021a.
