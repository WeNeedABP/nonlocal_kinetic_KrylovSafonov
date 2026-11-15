# Product-source time averaging forces a native spatial debit

Date: 2026-11-15 UTC. Author: `/root/spatial_trace`.
Abbreviation: **BPO**, version 1.
Status: proved one-dimensional ballistic-source overlap and an exact
native finite ledger; independent audit requested. No overlap of the
actual future populations is inferred.

There are two separate operations. First compensate the genuine product
reset sources, and use the actual parent trajectories only up to their
birth times. The deterministic flights from those births have an explicit
COMMON PHASE minorant after averaging source times. Second apply BSA's
actual, curvature-paid comparison to these flights. The conclusion is a
fixed positive obligation for ONE explicit spatial-increment remainder
of the current native common field. The future residual paths retain all
their original state dependence throughout the second operation.

## 1. One actual source clock and two parent colors

This note is in dimension d=1. Let P_0 and P_1 be finite colored path
measures on conservative actual kinetic trajectories with `X'=V`.
Their immutable labels are zero and one. They may have different
initial distributions; the application uses the same natural baseline
and common native field on both. All parents considered here are already
born before a fixed deterministic time a.

Keep a genuine marked product reset channel with compensator

    kappa eta(v)dv ds,      kappa>0,                  (BPO1)

where eta is a positive continuous probability density. NLA's natural
law has exactly this channel, with `kappa=a_*` and `eta=r g/a_*`.
This is its existing physical reset, not an extra sampling operation.
The same argument permits a predictable intensity bounded below by
kappa on the retained parent gate, but BPO1 is enough here.

Fix a source strip `[a,b]`, length `ell=b-a`, and a physical age h with

    0<ell<h,       [a,b+2h] inside the prereward strip.     (BPO2)

Choose finite parent bounds R_x,R>0, and let tau_c be the first actual
exit after a from `|X|<=R_x`, `|V|<=R`. Use the predictable pre-jump
gate `chi_s=1_(s<=tau_c)`. A reset which itself causes this exit is
included. Suppose that

    P_i(G_i)>=gamma_i>0,
    G_i={|X_s|<=R_x, |V_s|<=R for every a<=s<=b}.
                                                        (BPO3)

For technical boundary conventions one may take strict inner bounds
in G_i and slightly larger bounds for tau_c. The same estimates below
then use the larger R_x,R. There is no conditioning of a physical
generator on G_i.

The native compact-mass hypothesis needed for BPO3 is elementary and
explicit: if at time a each parent color has mass at least m in a fixed
compact phase set, NLA7 bounds each subsequent compact-start natural
prefix by a fixed constant times the original even-row prefix. The
original stable maximal tail makes the probability of a velocity exit
from a sufficiently large R less than 1/2. Exact transport then bounds
position by its initial compact radius plus `(b-a)R`. Thus BPO3 holds
with gamma_i>=m/2, after increasing fixed compacts. This uses the actual
unstopped parent law and pays any discarded parent mass; it is not a
claim that every parent remains compact.

Choose an interval of positive receiver velocities

    J=[M,M+1],     M>R,     ell M>2R_x.              (BPO4)

Its possibly large but FIXED velocities are genuine product receivers.
Their complete future physical continuation will be retained in BSA.

## 2. The ballistic-source measure and compensation order

Define a finite measure beta_i on `(t,y,v)` by

    int Phi d beta_i
      =E_i sum_(S in (a,b), product reset)
          chi_S 1_(V_S in J) (1/h) int_h^(2h)
            Phi(S+u, X_S+u V_S, V_S)du.             (BPO5)

Position is continuous at the source, so X_S is the actual pre- and
post-jump position. V_S is the true receiving velocity. The source
weights are causal. Only the deterministic test flight in BPO5 is an
auxiliary construction; it is not represented as a new actual law.

For each fixed nonnegative Borel Phi, compensation is legitimate BEFORE
any future parent event is used. Its integrand after integrating u
depends only on s, X_s, the proposed mark v, and the predictable gate.
Changing variables `t=s+u` gives exactly

    int Phi d beta_i
      =(kappa/h) E_i int_a^b chi_s int_J eta(v)
          int_(s+h)^(s+2h) Phi(t,X_s+(t-s)v,v)dt dv ds.
                                                        (BPO6)

In particular no future event, future native value, or future child
trajectory is inserted into this compensator. Only after BPO6 has been
proved may its nonnegative path integral be bounded below by its
restriction to G_i. This order is essential: G_i is generally not
predictable at s.

## 3. A common full-phase minorant at common physical time

Put

    Tcal=[b+h,a+2h],
    I_t(v)=[R_x+(t-b)v, -R_x+(t-a)v],
    D={(t,y,v):t in Tcal, v in J, y in I_t(v)}.       (BPO7)

The time interval has length `h-ell>0`, and the spatial interval has
length `ell v-2R_x>0`. These are common to all retained parent paths
and to both colors.

For a path in G_i and fixed t,v in Tcal times J, consider

    f_(t,v)(s)=X_s+(t-s)v,       a<=s<=b.

This is absolutely continuous, with derivative `V_s-v` almost
everywhere. BPO3--4 imply

    -(v+R)<=f'(s)<=-(v-R)<0.                        (BPO8)

Thus it is strictly decreasing and bi-Lipschitz. Its image is
`[X_b+(t-b)v, X_a+(t-a)v]`, which contains I_t(v). The one-dimensional
change-of-variables formula consequently gives, as measures in y,

    (f_(t,v))_#(1_[a,b] ds)
           >=1_(I_t(v))(y)dy/(v+R).                (BPO9)

No derivative of the coefficient row, future response, or source-state
map occurs here. The only derivative is the actual parent identity
`dX_s/ds=V_s`. For t in Tcal every s in `[a,b]` has `h<=t-s<=2h`.
Applying BPO9 inside the post-compensation restriction to G_i yields

    beta_i(dt,dy,dv)
      >=(kappa gamma_i/h)
          eta(v)/(v+R) 1_D(t,y,v) dt dy dv.          (BPO10)

This is an explicit density lower bound for the BALLISTIC BIRTH measure.
It is not a density assertion for the actual future `(X_t,V_t)`.

The use of one source-time parameter is specifically one-dimensional:
it fills the spatial coordinate while the product mark supplies the
velocity coordinate. No assertion of a full 2d-dimensional phase
minorant from these parameters is made when d>1.

## 4. Every common field has a positive ballistic obligation

Let gamma=min(gamma_0,gamma_1), and let Fbar(t,y,v) be any common
measurable [0,1]-valued field. Define

    c_bal=(kappa gamma/h)(h-ell)
        int_M^(M+1) eta(v) (ell v-2R_x)/(v+R)dv>0.  (BPO11)

From BPO10 and the exact identity `Fbar+(1-Fbar)=1`,

    int Fbar d beta_0 +int (1-Fbar)d beta_1
                              >=c_bal.             (BPO12)

The corresponding sum of squared errors is at least c_bal/2, using
`Fbar^2+(1-Fbar)^2>=1/2`. These statements do not require the field
to be spatial only, or to have any derivative. They use the same
physical t and the same receiving v on D; no independent-time
coupling has replaced the equal-time comparison.

The constant can be small when the receiver interval is far away.
Its full dependence on eta, the source interval and both compact parent
masses is retained in BPO11. It is fixed before the native small-error
limit. No source-rate cost is divided out or declared free.

## 5. Combining with the actual native curvature ledger

Use BSA version 1, exact blob
`de6a219ccfe3f6e143b45888a8a9f766393c4534`, with the SAME fixed h and
one receiving ball Omega large enough for every selected source in J
and its stated good residual-oscillation event. If needed the compact
and the constant in that event are enlarged before fixing the native
index; only fixed constants are used. Equivalently choose the h_0 and
source compacts in BSA so the displayed h is admitted.

Take the ONE current native Bellman field F and its velocity average
Fbar_h from BSA7. For source color zero use `H=F`; for source color one
use `H=1-F`. Their source controlling potentials are respectively the
excessive envelopes `H_0=F` and `H_1=1-F^-`. The averaging is affine,
so their BSA7 averages are exactly Fbar_h and 1-Fbar_h.

Let

    d_src=sum_i E_i sum_(S in (a,b), product reset)
              chi_S 1_(V_S in J) H_i(S,X_S,V_S).    (BPO13)

When the established native marked-source value bound is used, this
is at most `C d_j`, with its own fixed compact/source constants. This
is the literal source input; ordinary-time fidelity alone is not
substituted for it. EGR14 explicitly lists the authorized bounded-scale
marked product reset sources. The source causing an exit is kept with
its true receiving value.

Define X_src by summing BSA10 with exactly these source weights and
the corresponding H=|F-i|. Every term in X_src is an expectation on
the actual post-source full-row continuation. It compares positions
`X_S+uV_S` and `X_(S+u)` at the SAME actual final velocity `V_(S+u)`;
on its good event their distance is at most `C h^(1+1/sigma)`.
The reference age of the velocity average is h in every term.

BSA11, its conditional future value/curvature input, and Tonelli give

    int Fbar_h d beta_0 +int (1-Fbar_h)d beta_1
                          <=C d_src+C X_src.       (BPO14)

Together BPO12--14 prove the finite native ledger

    c_bal<=C d_src+C X_src.                        (BPO15)

In particular, on a native sequence with fixed geometric/source data
and `d_src<=C d_j ->0`,

    liminf X_src>=c_bal/C>0.                       (BPO16)

This is a genuine time-integrated, same-field, same-law obligation.
It keeps the original source chronology and every future residual
increment. It supplies no independent-initial-velocity path
representation and uses no Markov projection. The only reference
measure whose overlap is asserted is the explicitly defined beta_i.

## 6. What remains to be proved

The new reduction pays all velocity alignment and its averaged
receiving curvature through BSA. Product-source time averaging pays
the ballistic overlap through BPO10. The remaining quantity is the
nonnegative ACTUAL spatial root-increment X_src, not an unspecified
coarse overlap floor or an instantaneous generator trace.

An upper bound `X_src=o(1)` from the native common-field curvature and
source hypotheses would contradict BPO15 in d=1. Such an estimate is
not established here. BSA's spatial semiconcavity corollary applies
to the older OEG own deficits, with its explicit positive
`alpha b h^(2+2/sigma)` cost and their much smaller envelope gap; it
does not assign that spatial regularity to the different common F.

Small residual oscillation by itself does not justify replacing the
two positions in X_src. Its good event remains correlated with the
field and with the sampled source velocity. A next concrete test is
to use the compensated product-source integral BPO6 and the exact
kinematic identity BPO8 to estimate this SAME remainder, or to prove
a signed substitute that retains its full current. Passing a varying
native decoder through weak convergence of these paths would not do so.

## Dependencies and provenance

- BSA, `spatial_age_averaged_velocity_alignment_and_remaining_position_increment.md`,
  version 1, blob `de6a219ccfe3f6e143b45888a8a9f766393c4534`.
- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: the actual constant
  product reset, conditional prefix comparison, common future reward,
  and complete unstopped-law conventions.
- EGR, `../../2026-11-14-continuation/notes/native_exponential_average_has_literal_source_generator_trace.md`,
  blob `56ddb7ee761b624b06bf5d1f059e15b685faab4e`: excessive error
  envelopes, conditional curvature potential, and literal source scopes.

The source-time coarea computation is proved directly here. Its use
does not import the actual-future minorization excluded by FTS/TFO or
the independent-initial-velocity representation used by OPF/QPF.
The research window remains 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
