# Every genuine product-source renewal carries one paid spatial bit

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: ASR.
Status: **written actual renewal and conductance estimate; independent audit requested**.

The fixed source already present in the original law can be used again
after its first event. These are actual renewals, not additional resets.
At every successful event the receiving velocity has the same product
law. Consequently the embedded source chain is a common Markov chain on
physical time and position, with the true terminal phase retained at
absorption. OPRT supplies one deterministic spatial bit whose TOTAL
error over all these source events is `O(D)`, without multiplying a
stopping error by the random event count. Its entire spatial source
graph therefore has native conductance `O(D)`.

This gives an exact native measure on which a communication estimate
can be sought. A lower conductance bound for that actual random-flight
kernel is not proved here. Full support or coarse-ball accessibility
alone would not provide the required estimate for its Borel bit.

## 1. One unchanged common law and a fixed actual source

Work on a strict prefix `[0,T]` of the common Hunt family used by
OPRT/OPS, with immutable original bit `I`. Write

    mu_t=Law(Z_t,I),       rho(t)=E Var(I|Z_t),
    b(t,z)=E[I|Z_t=z].

The ordinary canonical receiving trace is `b^tr`. Assume the proved
full-row energy and native risk bounds

    E_phys:=int_0^T int mu_t(dz) int q(t,z,w)
          |b^tr(t,z+(0,w))-b(t,z)|^2 nu(dw)dt
       <=rho(T)-rho(0),
    rho(T)<=D.                                         (ASR1)

The trace is common to ordinary occupation and to every finite actual
receiving measure. The full lower stable row is retained.

Mark a fixed finite product source inside this same actual jump law:

    J_(t,x,v)(dv')=c(t,x,v) r_b(v')dv',
    0<=c(t,x,v)<=kappa 1_(|v|<=R0),
    int r_b(v')dv'=1.                                  (ASR2)

The compact receiver density in SAD/HSA is an example. The source
is dominated by the actual physical jump measure. It is marked, not
subtracted to create another law; no residual increment-evenness
claim is made. The marks are assigned with independent uniforms to
actual jumps, so their future law is common and Markov once the
current physical state is fixed. Their count has intensity at most
`kappa` and is finite almost surely on `[0,T]`.

At each such event the receiving velocity has conditional density
`r_b`, independently of the entire incoming history, the tag, and
the event time/position. This is precisely the product compensator
in ASR2. Position is continuous at the event. Conditional on its
true receiving state, the subsequent continuation remains `Q`.

Choose a first source `S_0 in [a,b]`, `b<T`, and an event `E` of
positive mass determined by its prebirth record (or by a fixed
receiver submark already absorbed into `r_b` and `c`). Keep all
first-source survival and permitted prebirth restrictions. In
particular, selection does not inspect a receiving velocity outside
the fixed source definition. Its spatial birth measure is `F`, and
its full birth is exactly

    B(ds,dx,dv,di)=F(ds,dx,di) r_b(v)dv.               (ASR3)

After this selected first birth, keep the conservative original law
and all future events of ASR2 up to `T`. A prebirth native-alive flag
may be included in `E`; there is no new killing or suppression after
birth. The native risk `D` already contains the true-exit error when
it is supplied by CPB.

## 2. One fixed spatial decoder pays ALL source events

Fix a structural `R>=max(1,2R0)` and set

    g_R(t,x)=|B_R|^(-1) int_(|v'|<=R)b^tr(t,x,v')dv',
    chi_R(t,x)=1_(g_R(t,x)>=1/2).                      (ASR4)

Use the jointly Borel receiving version supplied by OPRT. On the
ordinary spatial null sections where the average is unspecified,
extend it Borel in `[0,1]`; the compensated source record sees only
the sections covered by the following estimate.

For an ordinary incoming state with `|v|<=R0`, Jensen and the full
lower row give

    |b(t,x,v)-g_R(t,x)|^2
       <=C R^sigma int q(t,x,v,w)
          |b^tr(t,x,v+w)-b(t,x,v)|^2 nu(dw).          (ASR5)

Indeed, for `v' in B_R`, `|v'-v|<=R+R0`, and division by `|B_R|`
cancels the dimension in the lower bound. The constant is structural
for the fixed `R0`. If `I` is binary, thresholding gives

    1_(I!=chi_R(t,x))
       <=4|I-g_R(t,x)|^2
       <=8|I-b(t,x,v)|^2+8|b(t,x,v)-g_R(t,x)|^2.

Let `S_n^all` denote ALL events of this fixed marked source in
`[0,T]`, without stopping or changing the process at a count cap.
Because the spatial value at a source is its predictable incoming
spatial value, compensation and ASR1--5 yield

    E sum_(S_n^all<=T)
         1_(I!=chi_R(S_n^all,X_(S_n^all)))
       =E int_0^T c(t,Z_(t-))
                         1_(I!=chi_R(t,X_t))dt
       <=C kappa [T rho(T)+R^sigma E_phys]
       =: epsilon_R <=C D.                           (ASR6)

The last constant includes the fixed source parameters and horizon.
No optional-sampling error was multiplied by an event count. The
source incoming velocity restriction is essential to ASR5--6.
Since only source records are compared here, `R` is FIXED; the
expanding radius used to control ordinary high-velocity arrivals in
SAD is unnecessary.

The same upper bound holds after retaining only the selected first
birth and all of its later source events: their nonnegative pathwise
sum is bounded by the all-event sum in ASR6. This also handles any
prebirth history in `E` without reweighting a posterior by the future
event count.

## 3. The genuine spatial renewal kernel and its complete cap

Let `A=[0,T) x R^d` denote successful source records. A state
`y=(t,x)` in `A` has the freshly sampled physical velocity `r_b`.
From it, use this true receiving velocity, run the same common family,
and wait for the NEXT event of ASR2. Define

    K(y,dy')=law of its (time,position), if it occurs before T,
    H(y,dz)=law of Z_T, if no further source occurs before T.
                                                        (ASR7)

Both laws are averaged over the independent receiving `r_b` at `y`.
Thus `K1+H1=1`. They are common kernels: no tag, event index, earlier
birth time, or discarded incoming history changes the postbirth
velocity law or continuation. This statement would fail for a
receiver-dependent selection not included in the fixed source.

On the disjoint union

    S=A disjoint_union ({T} x full_phase),

define the probability kernel `P` to send `y in A` through `K` or
`H`, and to leave a terminal state `(T,z)` fixed. The terminal
record keeps BOTH actual position and actual velocity. The cap is
not replaced by one common cemetery symbol.

Starting from the finite selected law `F`, let `Y_n` be the actual
successive source records, followed by its true cap record and then
that same frozen record. This is a common Markov chain with kernel
`P`. Omitting velocity at a successful source loses no information
about `I`: ASR3 and its subsequent-event analogues make it exactly
independent there. At a terminal record velocity is retained.

Every realization has only finitely many successful sources. There
is also a uniform no-further-event probability at least
`exp(-kappa(T-t))` from a source at time `t`. To see this without a
conditional-Cox formula, the survival function satisfies
`-F'(u)=E[1_(no source before u)c_u]<=kappa F(u)` almost everywhere.
Thus `K1<=1-exp(-kappa T)` on `A`; the common cap occurs almost surely.

## 4. Exact first-source, potential, and last-source faces

Let `L_i` be the finite measure of all successful source records in
this selected chain, including its first one:

    L_i=E[1_E 1_(I=i) sum_(successful n) delta_(Y_n)].

It has mass at most `p[1+kappa(T-a)]`, after summing in `i`, where
`p=P(E)`. The first term is the selected birth and the rest follows
by the bounded source compensator after that birth. The exact
renewal and terminal equations are

    L_i=F_i+L_i K,
    L_i H=(B_T)_i,                                    (ASR8)

where `B_T` is the selected true-terminal tagged law. These are
identities of finite measures. The first is the index shift through
all noninitial source events; the second records the UNIQUE last
source on each selected path and its ensuing true terminal state.
In particular both complete terminal tag masses equal the first-birth
tag masses. Neither last-source survival nor a terminal flux is lost.

The full phase source potential still has exact product factor
`L_i(dt,dx)r_b(v)dv`. Consequently its ordinary posterior is a
spatial function of `(t,x)` even when the event index is hidden.
Its quadratic Bayes risk and that of the first birth are at most
`epsilon_R`, by the single classifier in ASR6. This is a statement
about these actual finite source measures, not ordinary occupation
between sources.

## 5. A complete native posterior energy for arbitrary actual iterations

Let `m_n=F P^n` on `S`, retaining the tag in the finite measure, and
write `b_n=dm_(n,1)/dm_n` and `r_n=Risk(m_n)`. The current source
state is spatial, while the cap is full phase. For the common chain,
conditional Pythagoras gives the EXACT identity

    r_(n+1)-r_n
      =int m_n(dy)P(y,dy')
                    |b_n(y)-b_(n+1)(y')|^2.         (ASR9)

The index-dependent posterior on the next record is essential.
It is not replaced by an ordinary source-Palm posterior without a
proved refit.

The coupling by the same path gives `m_n -> B_T` in total variation:
the two records already coincide unless there are still at least
`n` further source events. The probability of that event tends to
zero. Therefore

    sum_(n>=0) int m_n(dy)P(y,dy')
                 |b_n(y)-b_(n+1)(y')|^2
       =Risk(B_T)-Risk(F)
       <=rho(T)<=D.                                 (ASR10)

The last inequality uses the original ordinary terminal posterior as
an estimator on the selected terminal record. It is valid for the
same reason as RSE21; it is not an event-count estimate. Thus any
number of genuine source iterations has a single native information
budget. It requires no independent copy and no extra physical reset.

## 6. The same Borel bit has a paid spatial conductance

The estimates above have a more direct same-field form. Let

    e_L=int sum_i 1_(i!=chi_R(y)) L_i(dy)
       <=epsilon_R.

For the successful source-to-source graph, the triangle inequality
for bits and ASR8 imply

    int L(dy)K(y,dy')|chi_R(y')-chi_R(y)|
       <=2e_L-int sum_i 1_(i!=chi_R(y))F_i(dy)
       <=2epsilon_R<=C D.                           (ASR11)

Indeed the incoming error is at most `e_L`, while the outgoing
source error is exactly that of `L-F`. This proof uses the SAME
immutable tag and SAME deterministic classifier on all actual edges.
It is not a separate decoder chosen for each cohort.

For the complete cap, set

    c_T(z)=1_(b(T,z)>=1/2),
    chi_complete(y)=chi_R(y) on A,
    chi_complete(T,z)=c_T(z).

The original terminal classification error is at most `2rho(T)`.
Using `L H=B_T` and counting each source endpoint at most twice gives

    int L(dy)P(y,dy')
             |chi_complete(y')-chi_R(y)|
       <=2epsilon_R+2rho(T)<=C D.                    (ASR12)

There is no repeated error from the absorbing terminal self-loops.
This formula exposes the last-source/true-cap face explicitly; its
terminal classifier is full phase and is not called spatial.

If both first-source tag masses are at least `p_*>0`, then

    F(chi_R=i)>=p_*-epsilon_R,       i=0,1.             (ASR13)

Thus an actual time-retaining source chain from a nontrivial two-tag
birth has a nontrivial Borel spatial partition with conductance
`O(D)`. A uniform lower bound for the LEFT side of ASR11, for this
actual source potential and these native birth hypotheses, would
contradict ASR11--13 when `D` is small. Such a bound would need to
handle arbitrary Borel spatial partitions and the exact common
random-flight kernel. It is not inferred from stable comparability,
from positive support, or from a probability of reaching coarse balls.

## 7. A paid comparison between two complete age scales

RSE supplies a separate useful comparison with no source renewal.
Keep its birth `B`, capped physical resolvent, and birth label fixed.
For `0<r<h`, its positive scale transition is

    K_(r,h)=(r/h)Id+(1-r/h)R_h,
    mu_h=mu_r K_(r,h).

Conditional Pythagoras, now between these two scale records, gives

    rho(h)-rho(r)
       =int mu_r(dy)K_(r,h)(y,dy')
                    |b_r(y)-b_h(y')|^2.              (ASR14)

The identity branch proves both `mu_r<=(h/r)mu_h` and

    int mu_r|b_r-b_h|^2
       <=(h/r)[rho(h)-rho(r)].                        (ASR15)

The nonidentity branch separately gives

    int mu_r(dy)R_h(y,dy')|b_r(y)-b_h(y')|^2
       <=[1-r/h]^(-1)[rho(h)-rho(r)].                (ASR16)

Thus the SAME later posterior has an actual receiving square on the
earlier prior bounded by

    int mu_r(dy)R_h(y,dy')|b_h(y)-b_h(y')|^2
       <=2{h/r+[1-r/h]^(-1)}[rho(h)-rho(r)].          (ASR17)

At doubling scales the constants in ASR15 and ASR17 are respectively
`2` and `8`. Summing over any consecutive dyadic scales telescopes:
the totals are at most `2D_*` and `8D_*`, where `D_*` is RSE's
appropriate native terminal budget. There is no logarithmic count
loss in these squared comparisons.

This comparison uses the uncopied complete space-time prior. It does
not compare conditional means after an arbitrary independent spatial
copy. The factor `h/r` also explains why the identity-branch estimate
cannot be passed to a singular zero-age birth by setting `r=0`;
EBT supplies that separate canonical birth trace.

## 8. Entropy endpoint justification for the frozen RSE note

RSE23's finite-scale entropy identity extends to both endpoints even
when the birth posterior is not pure. Here is a direct justification
that does not infer entropy convergence merely from quadratic-risk
convergence.

For a finite binary measure of mass `p`, clip an optimal log-loss
estimator into `[epsilon,1-epsilon]`. The resulting excess log loss
is at most

    p[-log(1-epsilon)],                               (ASR18)

because `KL(Bern(b)||Bern(clip(b)))` has that upper bound on either
clipped endpoint interval. The clipped log losses are bounded by
`log(1/epsilon)` and Lipschitz in the estimator on that interval.

At the zero-age endpoint approximate the clipped birth estimator by
a bounded continuous estimator with values in that interval. Its
loss converges along the right-continuous true postbirth path. Then
send the approximation error and `epsilon` to zero. The reverse
inequality is data processing, so conditional entropy converges to
the birth entropy.

At the infinite-age endpoint, the infimum of these clipped bounded
losses is Lipschitz in the tagwise total variation norm. RSE's complete
arrival measures converge in that norm to the true terminal record.
Use the uniform error ASR18 and then send `epsilon` to zero. This
proves the terminal entropy limit and justifies both endpoints in
RSE23 without assuming pure birth labels.

## Sources and provenance

- OPRT v2, `ordinary_posterior_cadlag_receiving_trace.md`, blob
  `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`: the common ordinary
  full-row receiving trace and physical information budget.
- FPC, `first_product_source_cohort_native_ledger.md`, blob
  `df7c59b45683c4dee3b570780eceb1469e283adc`: genuine source marking,
  exact product birth, and structural first-source tag masses.
- SAD v3, `selected_actual_age_binary_spatial_decoder.md`, blob
  `e4a51c7f736f7bc47cd2fd042d2a0b1da3b7f3a9`: the expanding receiver
  average and compensated birth estimate; ASR uses its fixed-radius
  bounded-incoming specialization at all actual source events.
- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`, blob
  `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`: positive scale channel,
  complete true cap, and native scale budget.
- OLU, `../../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
  blob `dff516979027fa63cb85d0d789f7e5fd17514f06`: earlier original-law
  spatial tags obtained with a capped selected-event count. Its limit
  need not have a common Markov continuation. ASR instead uses the
  present common Hunt law and canonical posterior energy, and claims
  only the stated finite-native-law actual renewal/conductance result.

Earlier research already contains receiver renewal domination and
spatial-label reductions. The new assertion here is the exact common
source-record chain with a fixed deterministic classifier whose total
ALL-event error and source-graph conductance are paid directly by
OPRT, including its complete first and last faces. It is not a claim
to have first introduced renewal as a research approach.
