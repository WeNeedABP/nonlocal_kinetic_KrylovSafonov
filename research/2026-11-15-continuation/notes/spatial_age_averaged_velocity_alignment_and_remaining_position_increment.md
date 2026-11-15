# Age-averaged velocity alignment leaves one actual spatial increment

Date: 2026-11-15 UTC. Author: `/root/spatial_trace`.
Abbreviation: **BSA**, version 1.
Status: proved auxiliary current-to-ballistic comparison; independent
audit requested. The native spatial increment in BSA10 remains unpaid.
No communication theorem or target resolution is claimed.

The actual post-refresh velocity need not be independent of its sampled
initial value. An exact stable velocity average, taken at an age comparable
to the physical age, nevertheless removes this velocity mismatch at a
constant multiplicative cost. Averaging physical ages in `[h,2h]` pays
the smoothing's receiving-curvature cost from the already known conditional
future work, without an inverse-age loss. The remaining comparison is a
position increment of this SAME averaged field, at the SAME final velocity.

This also supplies a previously missing interface in QBT12: for velocity
averages of nonnegative spatially semiconcave own deficits, the spatial
noise power `h^(2+2/sigma)` is legitimate. QBT only stated that exponent
for a random velocity-aligned test and left removal of its random velocity
open. Its further power-versus-log obstruction is not removed here.

## 1. Actual source, paths, and conditional budgets

Write `sigma=2s in (0,2)`. Work on a fixed buffered physical strip.
Let S be a genuine bounded source stopping time and retain the actual
post-jump state `Z_S=(x,v)` and all original history, including the immutable
bit i. All subsequent physical jumps remain. In particular this is not
a comparison obtained by freezing the row or replacing a residual path.

Suppose `|x|,|v|<=R_0`, and write the actual future as

    V_(S+u)=v+M_u,
    X_(S+u)=x+uv+R_u,       R_u=int_0^u M_r dr.       (BSA1)

Here M is notation for the velocity increment; no independence is assumed.
The required upper estimate, conditional on the complete post-source
history, is

    P(sup_(r<=u)|M_r|>A u^(1/sigma) | F_S)<=C A^(-sigma).
                                                        (BSA2)

For the unchanged original even stable row, BSA2 is the usual large-mark
split and small-mark martingale estimate, with its original symmetric
drift. On compact starting velocities it also holds for NLA's natural
ground transform: its finite-horizon prefix density relative to that
original continuation is bounded by a fixed constant by NLA7. No
coefficient derivative is involved in either statement.

Choose A once so the right side is at most 1/2. Take h_0 small enough
that, for `h<=h_0` and `h<=u<=2h`, the event

    E_u={sup_(r<=u)|M_r|<=A u^(1/sigma)}              (BSA3)

keeps the whole path in a prescribed compact validity region. This can
be imposed inside an expanding native validity box before its index
limit. If zeta denotes the true validity exit, `E_u` implies `S+u<zeta`.
On E_u,

    |V_(S+u)-v|<=A(2h)^(1/sigma),
    |X_(S+u)-x-uv|<=A(2h)^(1+1/sigma).              (BSA4)

Let H(t,x,v)>=0 be the field being compared. A bounded nonnegative field
is enough; the polynomial-growth own deficits below are also permitted
when their displayed full receiving integrals are finite. For a positive
velocity ground g define the complete centered curvature

    A_g H(t,x,v)=g(v)^(-1) int
      | g(v+w)(H(t,x,v+w)-H(t,x,v))
       +g(v-w)(H(t,x,v-w)-H(t,x,v)) | nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                         (BSA5)

Take g to be the native Student ground, or g=1 for the OEG own deficits.
The conditional input is the actual value and full future-work bound

    (1/h) int_h^(2h) E[1_(S+u<zeta) H(S+u,Z_(S+u))|F_S]du
      +E[int_S^((S+2h) wedge zeta) A_g H(t,Z_t)dt|F_S]
        <=K_S.                                     (BSA6)

K_S is F_S-measurable. The result below does not infer BSA6 for a new
law or a new field. For the current native Bellman field F, `H=F` for
bit zero and `H=1-F` for bit one have BSA6 with
`K_S<=C H_i(S,Z_S)`: the excessive envelopes are
`H_0=F`, `H_1=1-F^-`, and EGR1,5,7 give respectively the value
domination and conditional full `A_g F` potential. In particular one
COMMON F is used for both bits; it is not replaced by two unrelated
fields. The analogous OEG input is established in QOC9 below.

## 2. A fixed receiving ball and exact stable averaging

Choose one fixed velocity ball Omega containing `B_(R_0+2)`. Let p_a be
the exact constant isotropic stable density of SVS, and put

    Z_h(v)=int_Omega p_h(v-y)g(y)dy,
    Hbar_h(t,x,v)=Z_h(v)^(-1)
                    int_Omega p_h(v-y)g(y)H(t,x,y)dy.    (BSA7)

Omega belongs only to this auxiliary positive average. No physical
receiving mark, native curvature tail, or actual path is truncated.
It is useful because spatial regularity of H, when invoked, then needs
to hold only on one fixed receiving compact, inside the native region.
The same Omega and kernel must be used for the two colors.

For all v in `B_(R_0+1)` and `0<h<=h_0<=1`,

    c g(v)<=Z_h(v)<=P_h g(v)<=C g(v),
    Hbar_h(t,x,v)<=C[H(t,x,v)+h A_g H(t,x,v)].        (BSA8)

The lower bound follows by retaining a fixed unit neighborhood of v:
g is comparable there, and the stable probability of that neighborhood
has a positive lower bound for h<=h_0. The upper ground estimate is the
Student potential bound SVS16, or is immediate when g=1. For the second
line, positivity first bounds the numerator by the FULL `P_h(gH)`.
Even pairing and `p_h(w)<=C h |w|^(-d-sigma)` then give

    |P_h(gH)-H(v)P_hg|<=C h g(v) A_g H(v).

This proof explicitly retains all marks in BSA5. It uses only a
nonnegative numerator; it does not require a bound for an instantaneous
receiving curvature of the dynamic resolvent G.

SVS9 supplies `|grad p_h|<=C h^(-1/sigma)p_h`. Applying this to both
positive integrals in BSA7 gives

    Hbar_h(t,x,v)<=exp[C |v-v'|/h^(1/sigma)]
                                      Hbar_h(t,x,v')       (BSA9)

for v,v' in the indicated compact. This remains valid if the numerator
vanishes, by the positive-kernel ratio itself; a logarithm of zero is
not needed. On E_u, BSA4 makes the multiplier in BSA9 a fixed constant.

## 3. Exact comparison with one nonnegative spatial remainder

At the source define the age-averaged deterministic ballistic test

    B_h H(S,x,v)=(1/h) int_h^(2h)
                         Hbar_h(S+u,x+uv,v)du.

The following remainder is evaluated on the ACTUAL future, with its
original dependence on v and all state-dependent residual increments:

    X_h H(S,x,v)=(1/h) int_h^(2h) E[1_(E_u)
      { sqrt(Hbar_h(S+u,x+uv,V_(S+u)))
        -sqrt(Hbar_h(S+u,X_(S+u),V_(S+u))) }^2
                                         | F_S]du.        (BSA10)

Then

    B_h H(S,x,v)<=C K_S+C X_h H(S,x,v),             (BSA11)

with a constant independent of h and of individual coefficient or field
derivatives. This is a time-integrated source assertion, not an exact-time
minorization or an assertion of a spatial density.

Proof. At each u in `[h,2h]`, the left ballistic value is fixed given
the source history. Multiply it by `P(E_u|F_S)>=1/2`. On E_u first use
BSA9 to replace its velocity v by the actual final velocity. For the
remaining position difference use the elementary inequality

    a<=2b+2(sqrt(a)-sqrt(b))^2,          a,b>=0.

The resulting actual value is bounded by BSA8. All resulting integrands
are nonnegative; hence the good-event restriction can be dropped from
the actual H and A terms, retaining the genuine alive restriction.
Integrating du/h makes the `h A_g H` contribution exactly an ordinary
future curvature integral. BSA6 proves BSA11. This step is the reason
there is no inverse-age charge. The good event is never treated as
independent of the native observable or of its sampled source velocity.

For a positive actual source measure S_i, apply the conditional formula
after each genuine source and integrate its causal source weights.
If `sum_i int K_S dS_i<=d`, then

    sum_i int B_h |F-i| dS_i
      <=C d+C sum_i int X_h |F-i| dS_i.             (BSA12)

For the common native F, its averages satisfy
`Hbar_(h,0)=Fbar_h` and `Hbar_(h,1)=1-Fbar_h` EXACTLY. Thus BSA12 is
a comparison for one common field. No spatial derivative substitution,
Markov projection, or equality of ordinary and crossing traces occurs.

The unpaid obligation is now explicit: control the rightmost spatial
root increments BSA10, or a suitable average of them, on this actual
same-field/source family. Mere smallness of the displacement in BSA4
does not bound this quantity uniformly for the native fields. In
particular the native spatial modulus is not assigned to the Bellman F.

## 4. A proved quantitative case: spatial semiconcavity

Suppose on the needed compact and a sufficient spatial buffer that,
uniformly in the receiving velocity y in Omega,

    |sqrt(Hbar_h(t,x,y))-sqrt(Hbar_h(t,x',y))|^2
                                      <=L |x-x'|^2.       (BSA13)

It is enough instead to assume that H(t,.,y) is nonnegative and
semiconcave with constant C L on that buffer, bounded there by M, and
that the buffer contains the radius `sqrt(2M/(C L))` required in QBT1.
The normalized positive average BSA7 preserves this spatial
semiconcavity constant and bound. QBT2--3, applied ONLY in x at fixed
v, then proves BSA13 with a fixed factor. No spatial regularity beyond
that receiving ball is imported from the cutoff exterior.

Equations BSA4 and BSA10 yield

    X_h H<=C L h^(2+2/sigma),
    B_h H<=C K_S+C L h^(2+2/sigma).                 (BSA14)

This is an actual deterministic ballistic-phase test. Its final velocity
is the sampled source velocity v, not the random actual final velocity.
The additional velocity regularization and the averaged curvature
payment are exactly what make that statement stronger than QBT12.

## 5. Application to the already constructed OEG laws

For QOC's two actual own laws use its nonnegative corrected deficits

    U_i=(1-2i)F_i+i+K_T alpha q+epsilon_n,
    F_0=H_n, F_1=G_n,
    q=(1+|x|^2+|v|^2)^(beta/4),   beta<min(1,sigma).

Take g=1 in BSA5--8. Full centered curvature satisfies

    A_1 U_i<=W_i+C alpha q.

The conditional Lyapunov estimate QOC6 and value/work inequality QOC9
give BSA6 with

    K_S<=C[U_i(S,Z_S)
       +alpha h{q(Z_S)+b r^(2-sigma)}+eta_n h].       (BSA15)

Here r is OEG's existing constant-core radius, not a newly removed
physical noise scale. Both fields, their full tails, and their own
actual row laws remain as in QOC.

On the fixed receiving and spatial compacts, with the QBT buffer chosen
before the native index, U_i is spatially semiconcave with constant
`L=C_T alpha b`. Indeed `H_n` and `-G_n` have that upper spatial
curvature in Galilean coordinates; the fixed-time x coordinate does
not change it, and the corrector adds only O(alpha). The auxiliary
cutoff is one throughout this receiving/buffer region. Therefore

    (1/h) int_h^(2h) Ubar_(i,h)(S+u,X_S+uV_S,V_S)du
      <=C U_i(S,Z_S)
        +C alpha h{q(Z_S)+b r^(2-sigma)}+C eta_n h
        +C alpha b h^(2+2/sigma).                  (BSA16)

All future-dependent events used to prove BSA16 have already disappeared
from its deterministic left side. Averaging actual source births uses
QOC14--15 and introduces no additional age factor. The spatial noise
term is proportional to actual source mass, just as in QBT's original
unregularized estimate.

This does not close the old macroscopic matching argument. For a
source annulus of radius `R~1/h`, the known normalized birth payment
is still O(alpha h^(-sigma)). The newly justified sufficient cost is

    C alpha[h^(-sigma)+b h^(2+2/sigma)].             (BSA17)

Its minimum is a positive constant times
`alpha b^(sigma^2/(sigma^2+2sigma+2))`, with
`h~b^(-sigma/(sigma^2+2sigma+2))`. The available same-time ordered
envelope separation remains O(alpha log b). QBT20 had correctly
identified this rate obstruction conditionally; BSA16 now proves the
velocity-alignment interface behind that exponent. These are sufficient
upper costs, not lower bounds on the true native error.

For the current common Bellman field, BSA11--12 hold directly from its
conditional future work, but the spatial assumption BSA13 is NOT known.
In particular the OEG semiconcavity statement is not transferred to the
different NGB common field. A useful next executable test is to estimate
the exact actual remainder BSA10 using its source-time/velocity average
and native curvature, rather than assigning an unproved spatial modulus
or independence to its residual paths.

## Exact sources read

- QBT, `../../2026-11-05-native-overlap/notes/krylov_actual_ballistic_own_field_transfer.md`,
  `1101a0e34f1aec3e404473161c344fb617a7ed24`, complete.
- QOC, same directory, `krylov_actual_own_field_source_cohort_budget.md`,
  `617affca3c5a2a761eb3aa143c6b5f3201bb4f9b`, complete.
- OEG, `../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md`,
  `071c35ad2341df54ff0f8a12f5eabbf892149953`, complete.
- SVS, `../../2026-11-14-continuation/notes/exact_stable_velocity_smoothing_and_native_age_derivative.md`,
  `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, full kernel proofs and
  grounded receiving estimates SVS8--17.
- EGR, same directory, `native_exponential_average_has_literal_source_generator_trace.md`,
  `56ddb7ee761b624b06bf5d1f059e15b685faab4e`, complete.
- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, source convention,
  natural prefix density, and conditional reward/future-work interfaces.

The project window remains the fixed window beginning 2026-11-15
14:37:22 UTC and ending 2026-11-16 00:37:22 UTC.
