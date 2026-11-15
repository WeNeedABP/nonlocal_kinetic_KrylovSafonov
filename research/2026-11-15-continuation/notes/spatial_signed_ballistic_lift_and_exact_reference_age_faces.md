# A signed ballistic lift retains one exact native current

Date: 2026-11-15 UTC. Author: `/root/spatial_trace`.
Abbreviation: **SBL**, version 2.
Status: exact finite-stage identity and canonical signed trace;
independent audit requested. Its one-sided current estimate is OPEN.
Revision: the finite current is constructed with globally bounded
smooth mollifications, so its full unstopped generator integral has
explicit domination. No Bellman property of those approximations is used.

BSL compares a positive ballistic source test with the actual native
future through a spatial square-root increment. This note gives a
different exact comparison, using a backward free-transport lift.
It keeps the complete joint physical jump and has no good-event
conditioning. The result is a single signed current tested on the
same native field. It is not a proof that this current has the needed
sign. Pure velocity-age differentiation retains an explicit coarse
face, as recorded in Section 5.

## 1. Same field, actual first births, and full smoothing

Use NLA/NCG's one complete natural law Q, with original even multiplier
q(r,x,v,w) and Student ground g. Its physical jump row is

                   Q(r,x,v,w)=q(r,x,v,w)g(v+w)/g(v).

Its canonical drift is retained. Let F be the common upper Bellman
field before the reward strip. Put

    h_0=F,                 h_1=1-F,
    H_0=F,                 H_1=1-F^-.

Thus `0<=h_i<=H_i<=1`, `h_0+h_1=1`, and the exact native conditional
value and future-curvature estimates have the following scope:

    E[H_i(t,Z_t)|F_S] <= H_i(S,Z_S),
    E[int_S^t A_gF(r,Z_r)dr |F_S] <= C H_i(S,Z_S).       (SBL1)

These are the BSA/NCG same-field inputs, on the complete continuation.
The errors below use genuine original FIRST product births, with
observed S retained:

             B_i(ds,dx,dv)=m_i(ds,dx)eta(v)dv.

Retain the same fixed compact source positions and the same bounded
postbirth velocity set as in BSL, denoting the resulting positive
submeasure by `B_i^ret`. The source velocity restriction selects a
subpopulation; no subsequent physical mark is removed. Original
source/exits conventions are the already paid native ones.

Take a common observation interval `J=[t_0,t_1]`, of length L>0,
after the full retained birth strip and before the reward support.
All source ages on this interval are bounded away from zero. Write

                  d_B=sum_i int H_i(S,x,v) B_i^ret.       (SBL2)

The inherited complete first-source potential budget gives `d_B<=C d_j`.

For `0<a<=A` use the FULL positive velocity regularization

    g_a=P_a g,
    F_a(t,y,v)=P_a[g F(t,y,.)](v)/g_a(v),
    h_(i,a)=i+(1-2i)F_a.                                (SBL3)

No auxiliary receiving ball is needed in this note. The same stable
and Student estimates give `g_a~g`, with constants depending on fixed A.

## 2. Actual face paid; ballistic face has a positive floor

Define the two complete nonnegative losses

    E_a=(1/L) sum_i int_(B_i^ret) int_J
              E_[S,x,v] h_(i,a)(t,X_t,V_t) dt,

    B_a=(1/L) sum_i int_(B_i^ret) int_J
              h_(i,a)(t,x+(t-S)v,v) dt.                       (SBL4)

The first expectation always follows the unchanged actual Q future,
including every later jump. SVS17 gives, pointwise at its actual sender,

                  h_(i,a)<=C_A[h_i+a A_gF].

Integrate the value term using SBL1 and integrate the curvature in
physical time BEFORE applying its conditional potential bound. This
proves

                         E_a<=C_A(1+a/L)d_B.                 (SBL5)

The second expression has an explicit source density. At fixed original
birth `(S,x)` and terminal time t, changing `y=x+(t-S)v` gives

    K_(a,t-S)(x;y,z)
      =(t-S)^(-d) eta((y-x)/(t-S))
         p_a((y-x)/(t-S)-z)g(z)/g_a((y-x)/(t-S)),              (SBL6)

with the retained source-velocity indicator included. Choose common
compact output sets in y and z and a source-velocity ball large enough
to contain all inverse velocities on them. Every factor of SBL6 then
has a uniform positive lower bound. The original positive per-color
source masses give one common measure dominated by both lifted sources.
Since `h_0+h_1=1`, exactly the BSL positive-kernel argument yields

                            B_a>=c_a>0.                      (SBL7)

For a in any fixed compact subinterval of `(0,A]`, the constant can be
chosen uniformly. This is a source-test floor. It asserts no density
for the actual future population in SBL4.

## 3. Exact full natural generator of a backward ballistic lift

Fix one original classical stage and its bounded continuous common
Bellman limit F. Extend F constantly beyond the buffered time-strip
endpoints and convolve with nonnegative compactly supported smooth
space-time mollifiers. This gives `0<=F_n<=1`, local uniform convergence
to F on the needed strip, and GLOBAL bounds on every first and second
space/velocity derivative for each n. These bounds may diverge with n.
The F_n need not solve a Bellman equation. Only their smoothness,
boundedness and convergence are used in the current identity. Fix the
terminal physical time t and the reference age a. Define

    Phi_(t,a,n)(r,xi,nu)
          =(F_n)_a(t,xi+(t-r)nu,nu),       S<=r<=t.

The terminal time t is held fixed in this expression. Directly,

                    (partial_r+nu.grad_xi)Phi=0.             (SBL8)

At the actual state `(X_r,V_r)` put `tau=t-r` and
`Y_r^t=X_r+tau V_r`. A physical mark w changes the lifted arguments by

                       (Y_r^t,V_r)->(Y_r^t+tau w,V_r+w).

Define the EXACT ground-centered joint increment

    D_g^tau G(y,v;w)
       ={g(v+w)[G(y+tau w,v+w)-G(y,v)]
          +g(v-w)[G(y-tau w,v-w)-G(y,v)]}/g(v).               (SBL9)

Then the lifted full generator is

    D_Q Phi_(t,a,n)(r,X_r,V_r)
       =(1/2) int q(r,X_r,V_r,w)
          D_g^(t-r)[(F_n)_a(t,.,.)](Y_r^t,V_r;w) nu(dw),

                       nu(dw)=|w|^(-d-sigma)dw.              (SBL10)

The row in SBL10 is evaluated at the ORIGINAL physical state and time
`(r,X_r,V_r)`. Neither it nor the field is relabeled as a receiver row.

For clarity, the equivalent compensated expression contains the drift

    b_g(r,X_r,V_r).[(t-r)grad_y+grad_v](F_n)_a

and the usual subtraction
`1_(|w|<=1)w.[(t-r)grad_y+grad_v](F_n)_a` in the integral against Q.
Original increment evenness, together with the canonical b_g, pairs
this expression into SBL10. Both the spatial and velocity first-order
terms cancel in the paired small-mark increment. Every large mark
remains present. Thus SBL10 is not a replacement of Q by an even row.

At each fixed n and positive a, the regularized field has globally
bounded first and second joint (y,v) derivatives. Positivity, the
relative derivative bounds of p_a, and bounded logarithmic derivatives
of g_a justify this assertion directly from the convolution quotient.
The free-transport cancellation is performed before estimating its two
linear terms. On the fixed horizon, the paired small integrand in
SBL10 is bounded by `C_(n,a)|w|^2`, uniformly in the actual state;
the bounded field and the uniformly bounded full natural large-mark
rate give an integrable bound for all remaining marks. Thus the full
generator is uniformly bounded by `C_(n,a)` on the needed strip.
Localization followed by dominated convergence proves the ordinary
unstopped time integral in SBL11. Bounded terminal values alone are
not used as a substitute for this generator domination. No unweighted
original first velocity moment is inserted.

## 4. One signed current and its exact one-sided gate

Define the finite-stage current

    J_(a,n)=(1/L) sum_i int_(B_i^ret) int_J
       E_[S,x,v] int_S^t (1-2i)/2
          int q(r,X_r,V_r,w)
             D_g^(t-r)[(F_n)_a(t)](Y_r^t,V_r;w)nu(dw) dr dt.
                                                               (SBL11)

Dynkin applied separately to every actual birth fiber gives EXACTLY

                            J_(a,n)=E_(a,n)-B_(a,n).          (SBL12)

There is no parent-source differentiation in this calculation: each
fixed birth is propagated along its own true future and then integrated.
Its literal initial value is the ballistic term in SBL12. Therefore no
unwritten parent-birth face is being suppressed.

Now let n tend to infinity in these locally uniform smooth approximations
of the common Bellman field F. Boundedness and the full positive kernel
pass both endpoints in SBL12 by dominated
convergence, including the actual path and source integrations. This
defines the canonical combined signed trace

                  J_a=lim_n J_(a,n)=E_a-B_a.                  (SBL13)

No uniform absolute integrability of the OFF-PATH joint curvature in
SBL11 is claimed. In particular one must not replace this canonical
trace by a separately convergent positive/negative decomposition without
proving that decomposition's integrability.

The actual-face bound SBL5 is applied to the limiting field using its
established full native curvature. It is not deduced from a full-curvature
estimate for the smooth mollifications, and none is claimed for them.
Combining the two faces gives the finite native ledger

                      c_a<=C_A(1+a/L)d_B-J_a.                (SBL14)

Thus a sufficient remaining estimate is the ONE-SIDED same-law bound

                J_a>=-epsilon_j,       epsilon_j->0          (SBL15)

at one fixed positive a and the fixed native source geometry. A bound
`J_a>=-C d_j` would suffice. Conversely, any native failure sequence
with `d_j->0` must satisfy `limsup J_a<=-c_a`.

This is a signed alternative to paying BSL10. It keeps the same common
field and first-source weights and requires no new decoder, Markov
projection, independent residual path, or deterministic-time minorant.
The sign in SBL15 is not proved here.

## 5. Pure reference-age differentiation retains the coarse face

SVS22--23 give, at the ORIGINAL physical sender,

                 |partial_a F_a(t,X_t,V_t)|<=C_A A_gF(t,X_t,V_t).

Using SBL1 and the same source integration therefore gives

    |partial_a E_a|<=C_A d_B/L       for a.e. a in (0,A],
    Var_(0,A)(E_a)<=C_A d_B/L,                             (SBL16)

where the fixed A factor in the second line is included in C_A.
The complementary bit only changes the sign of the derivative.

On every interval `0<a_0<=a<=a_1<=A`, B_a is differentiable by its
explicit kernel representation: differentiate p_a/g_a in SBL6, holding
the SAME F and original birth measure fixed. No spatial derivative of F
is involved in that finite parameter differentiation. SBL13 then gives

             partial_a J_a=partial_a E_a-partial_a B_a.       (SBL17)

Equivalently, between any two positive reference ages,

    J_(a_1)-J_(a_0)+B_(a_1)-B_(a_0)
                         =E_(a_1)-E_(a_0),
    |right side|<=C_A |a_1-a_0| d_B/L.                     (SBL18)

Only the actual face on the right is paid by SVS. The coarse source
face on the left must be retained. Declaring the age variation of J
itself small would discard precisely this explicit ballistic term.
PAM's positive-mixture calibration is consistent with SBL18; it does
not assign a sign to the remaining current.

## 6. What a further estimate must control

The paid native curvature is `A_gF(r,X_r,V_r)`. SBL11 instead tests a
future-time field at the outgoing coordinate `X_r+(t-r)V_r`, and each
physical mark moves BOTH displayed arguments. Even at a fixed reference
age this is not the native centered increment at fixed spatial position.
Dropping its spatial mark component, replacing the row by one frozen at
the future field point, or treating reference-age variation as transport
variation would change the identity.

The next executable question is whether this COMPLETE signed current
has a lower bound using the actual conditional Bellman work and the
unchanged first-source experiment. Its linear form may permit a signed
cancellation unavailable to the positive square-root comparison. No such
cancellation is established by SBL14 or by the age-face identity alone.

## Exact sources

- BSL corrected v1, `spatial_all_dimensional_ballistic_source_floor_for_the_same_smoothed_field.md`,
  `bcd35c4f6fb5c09314a1252887a9dc293855616a`; independent audit
  `../audits/alternate_audit_all_dimensional_smoothed_ballistic_source_floor.md`,
  `6cf999ee0368e71f8fe330b76bd2d2e7eb2d69da`.
- BSA, `spatial_age_averaged_velocity_alignment_and_remaining_position_increment.md`,
  `de6a219ccfe3f6e143b45888a8a9f766393c4534`.
- SVS, `../../2026-11-14-continuation/notes/exact_stable_velocity_smoothing_and_native_age_derivative.md`,
  `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, reopened in full;
  particularly SVS15--18 and SVS21--23.
- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- NGB v2, same directory, `natural_bellman_envelope_and_linear_recent_fidelity.md`,
  `2c07b3240b5265ba83bfe59e03f373e114d57ef8`.
- NCG, `../../2026-11-14-continuation/notes/conditional_two_sided_gap_pays_normalized_final_counts.md`,
  `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`.
- RTC v2, same directory, `recent_kinetic_test_trace_and_parent_receiver_commutator.md`,
  `ec6712b02bd0f94f0a9b5f770a103e21e443eff4`, reopened in full to
  distinguish its genuine source/recent-population identities from this
  fixed-birth, frozen-terminal-time lift.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.

Version 1 is preserved in
`../versions/spatial_signed_ballistic_lift_and_exact_reference_age_faces_v1.md`,
Git blob `5d4c606cae19be564ff4ff79365949dab4c6f6fe`.
