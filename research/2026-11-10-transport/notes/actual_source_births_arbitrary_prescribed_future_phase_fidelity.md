# Actual source births retain phase fidelity at arbitrary prescribed future ages

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **DAF**.
Status: auxiliary actual-law theorem; independent audit requested.

This strengthens DCF's exponential-age phase average to an arbitrary
deterministic postbirth readout age. The proof uses the pointwise CPB
folded comparison and the true postbirth overshoot estimate. It does
not replace an actual future by a free flight, or pay a spatial field
at an independently sampled receiving velocity.

## 1. Exact native record and source Campbell measure

Fix a physical horizon T with the original strict future buffer.
Use one original CPB classical prelimit W_j, its exact common FPR
even row q_j, and its true first exit tau_j from the original growing
box. Keep the original immutable bit I, observed original birth
coordinates, actual jump marks, and the actual receiving value at exit.

Write

    f_j=clip_[0,1] W_j,
    F_t=f_j(t cap tau_j,Z_(t cap tau_j)),
    G_t=|F_t-I|,
    H_t=min(W_j(t cap tau_j,Z_(t cap tau_j)),
            1-W_j(t cap tau_j,Z_(t cap tau_j))).

The field and its native clocks freeze after the old exit. The
conservative phase process may continue, as in CPB/CWF.

Reserve the genuine product part

    J(v,dy)=g(v)r(y)dy

of the even channel g(v)[r(y)+r(2v-y)]dy. Here r is the fixed natural
Student receiver, while g is the natural weight or one fixed faster
Student allowed by DCF. The amplitude, exponent, and horizon are fixed.
The old product intensity is g(V)<=g_max; it is not constant.

Let S range over the ACTUAL selected source events with
0<S<=T cap tau_j, including an event causing the exit. For a
nonnegative functional U of a source and its actual future, define

    C_old(U)=E_old sum_(selected S<=T cap tau_j) U(S).

A future functional is first replaced by its conditional expectation
given the actual postsource state and retained record. Only then is
the incoming marked compensator used. In particular,

    C_old(G_S)
      =E_old int_0^(T cap tau_j)
          int J(V_s,dy)|f_j(s,X_s,y)-I|ds
      <=C_T alpha+epsilon_j(alpha),                         (DAF1)

where epsilon_j(alpha)->0 with alpha fixed. This is the genuine
CFL/CWF receiving error, with the same tag and all receiver tails.

Choose any deterministic Borel map e:[0,T]->[0,T] satisfying

    s<=e(s)<=T.

The readout associated with S is e(S). It is a stopping time: e(S)
is known at S and never precedes S. No monotonicity or derivative
bound on e is needed. In particular e(s)=s+u(s) may prescribe any
available nonnegative age, including zero.

We prove, uniformly over all these maps e,

    C_old(G_(e(S))) <= C_T alpha+epsilon_j(alpha),           (DAF2)

    C_old(|F_(e(S))-F_S|)
                  <= C_T alpha+epsilon_j(alpha).            (DAF3)

The same holds for the squared increment, since F is bounded by one.
The constants do not contain inf u(s), its reciprocal, or a classical
derivative norm.

## 2. Conditional true postbirth overshoot

Fix beta in (0,min(1,sigma)) and alpha<=beta/8. At a postsource
state (s,x,y), put

    B(x,y)=1+|x|^beta+|y|^beta.

The original stable upper row, with its genuine kinetic transport,
gives the all-birth conditional maximal moment

    E_(s,x,y) sup_(s<=t<=T)
         [1+|X_t|^beta+|V_t|^beta] <= C_T B(x,y).             (DAF4)

This is on the actual continuation; later selected and unselected
jumps are all retained. It is not conditioned on a no-jump event.

Let O_j^[s] be the maximum raw overshoot on the part of the future
starting at this postbirth state, stopped at the SAME original box.
This maximum does not remember the path before s. The sharp AHB
range envelope, local W_j approximation, and actual exit bound give

    E_(s,x,y) O_j^[s]
       <= C_T[(alpha+R_j^(alpha-beta))B(x,y)+delta_j].        (DAF5)

Here delta_j is the local approximation error. To verify this
directly, before exit the pointwise range envelope is bounded by
C_T alpha[1+|X|^beta+|V|^beta] after absorbing its logarithm into
the spare beta power. Apply DAF4. At a true exit the globally cut
off classical field has bound C_T(1+R_j)^alpha, while the conditional
exit probability is at most C_T R_j^(-beta)B(x,y). Their product
is the displayed R_j^(alpha-beta) term. The same estimate covers
a receiving state already outside the box: its exit is immediate
and B(x,y)>=c R_j^beta.

Thus DAF5 retains the true overshooting receiver. It does not bound
the exit value by a boundary trace or silently restart the field.

## 3. Conditional folded and clipped estimates after a source

The CPB pointwise comparison supplies, on each actual continuation,

    dH=dM^H-dK+a_j(t)dt,
    dK>=c A_(W_j)dt,
    d|B^W|<=C dK+h_j dt,                                  (DAF6)

before the original exit, with a_j=h_j+O(alpha^2) nonnegative.
The equation comparison and this folded identity hold at every
interior base, so no density assertion is needed for the postbirth
law.

Apply DAF6 from the true postbirth state to any bounded future
stopping time theta in [s,T], with the same original stop. Localize
the martingale and clocks first. Since H_s<=G_s and -H_theta
is at most O_j^[s],

    E_(s,x,y)[K_theta-K_s]
       <= G_s + E_(s,x,y)O_j^[s]
                         +T h_j+C_T alpha^2.                (DAF7)

The future tag is its actual inherited value. All terms on the
right are nonnegative after the replacement H_s<=G_s.

For p_0(W)=W^- and p_1(W)=(W-1)^+, the convex Tanaka formulas
give, conditionally,

    E(C_(k,theta)-C_(k,s))
       <= E p_k(W_theta)+E int_s^theta d|B^W|
       <= E O_j^[s]+C E(K_theta-K_s)+T h_j.                 (DAF8)

The initial p_k(W_s) is subtracted and nonnegative, so dropping it
has the favorable sign. CBRF's paired remainders then pay the
clipped absolute curvature A_(f_j). The old clipped variation
satisfies

    dB^F=clip'(W_j)dB^W+dC_0-dC_1.

Consequently, with

    E_j(s,x,y,I)
       =C_T G_s
         +C_T[(alpha+R_j^(alpha-beta))B(x,y)+delta_j
                                      +T h_j+alpha^2],

the conditional expectation of

    int_s^(theta cap tau_j)
       [A_(W_j)+A_(f_j)+|T W_j|+|L_(q_j)W_j|]dt
       +TV(B^F;[s,theta])

is at most E_j(s,x,y,I). The two transport/collision terms use
CPB's pointwise bounds by raw curvature, on the same actual path.

Because G is affine in the bounded F,

    E G_theta <= G_s+E TV(B^F;[s,theta])
               <= E_j(s,x,y,I)                             (DAF9)

after increasing the fixed constant. This proves a conditional
future estimate from the actual receiving state, rather than
placing an unconditioned future observable inside the incoming
compensator.

The bounded-square formula also gives

    E sum_(s<t<=theta)|Delta F_t|^2
       <= E G_theta+2E TV(B^F;[s,theta])
       <= C E_j(s,x,y,I).                                  (DAF10)

It includes any later actual exit jump. No full first absolute
moment of the infinite small-jump activity is used.

All formulas are first proved under bounded count/native-clock
localizations. DAF5 bounds the unfavorable terminal pieces;
nonnegative clock and square terms pass by Fatou. This removes
the localizations without a uniform derivative estimate.

## 4. Integrating the genuine source births

At the source event itself, predictable compensation gives

    C_old(B(X_S,V_S))
      =E int_0^(T cap tau_j) g(V_s)
             int r(y)[1+|X_s|^beta+|y|^beta]dy ds
      <= C_T.                                               (DAF11)

The original incoming maximal beta moment, bounded g, and the
receiver's beta moment prove the last inequality.

Condition at S, apply DAF9 with theta=e(S), and only then use
DAF1 and DAF11. This proves DAF2. Binary affinity gives

    |F_(e(S))-F_S|<=G_(e(S))+G_S,

which proves DAF3. Applying the same integration to the conditional
work and square bounds gives

    C_old( int_S^(e(S) cap tau_j)
              [A_(W_j)+A_(f_j)+|T W_j|+|L_(q_j)W_j|]dt
             +TV(B^F;[S,e(S)])
             +sum_(S<t<=e(S))|Delta F_t|^2 )
       <= C_T alpha+epsilon_j(alpha).                       (DAF12)

The lower endpoint S is postjump; the source jump itself is not
counted twice in the subsequent square sum. Its receiving value
already appears in DAF1 and in F_S.

The argument in fact permits a measurable family of bounded
postbirth stopping rules, because DAF5 controls the future maximum.
For example, for any fixed r>0, stop at the first future time
G>r/2, or at T if there is none. On {sup_(S<=t<=T)G_t>=r}
this stopping time has a receiving value at least r/2. This avoids
assuming that a cadlag path attains its supremum. DAF9 therefore gives

    E sum_(selected S<=T cap tau_j)
         1_{sup_(S<=t<=T)G_t>=r}
       <= C_T r^(-1)[alpha+epsilon_j(alpha)].                (DAF13)

This optional extension concerns the actual live field only. It
does not identify an ordinary posterior at a new receiving prior.
It is unnecessary for the deterministic-age statement DAF2.

## 5. The actual ground-state source population

Apply the same fixed product-start g-transform used in GSR/FGT.
Its whole-path density relative to the old law on [0,T] is bounded
by a structural C_(T,g). The designated channel becomes a constant
reset of rate

    a=int r g>0,    eta=rg/a.

Every nonnegative source-future functional above is a functional
on the same marked path. Bounded whole-path density therefore
transfers DAF2--3 and DAF12 linearly. This step does not identify
old and new compensators: the raw/clipped curvature and old
variation terms are first transferred as their old path functions.

For the optional square in DAF12, compensating the SAME transferred
square sum under the actual g-law pays its actual full jump
bracket. The additional ground-state drift is handled separately:
the source-sum future variation is bounded by the total pre-exit
count weight, and NMS's count-weighted endpoint cancellation gives

    E^g sum_(selected S<=T cap tau_j)
       int_S^(e(S) cap tau_j)
          |Gamma_q(g,f_j)/g(V_t)|dt
          <= C_(T,g) alpha Phi_sigma(alpha)+o_j(1),          (DAF14)

with exactly NMS's order-dependent Phi_sigma. Thus the complete
changed-field drift is also paid, with that explicitly retained
logarithmic factor. No pointwise upper bound for a fast-weight
transformed tail rate is asserted.

To state full phase fidelity for all actual resets, include the
continued count after the original exit and replace stopped F at
the readout by the phase estimator f_j(e(S),Z_(e(S))). The total
bounded error is at most a fixed multiple of

    E^g[N_T 1_(tau_j<=T)] <= C_T P_old(tau_j<=T)^(1/2).

The bounded product-start density and the old fixed count second
moment justify this bound. It tends to zero with alpha fixed,
uniformly in e. No linear rate for the old exit probability is
asserted.

For clarity, if mu_s denotes the full actual incoming law with
its original tag and retained observed coordinates, let B_s be
its actual postreset law: retain its position, tag, and history,
and draw the receiving velocity from eta. Let Q^g_(s,e(s)) be
the full actual continuation. The constant-intensity Campbell
formula then reads

    a int_0^T int B_s(dz,dI)
          E^g_(s,z,I)[|f_j(e(s),Z_(e(s)))-I|] ds
        = E^g sum_(selected S<=T)
               |f_j(e(S),Z_(e(S)))-I|.

Consequently

    int_0^T int B_s Q^g_(s,e(s))
                  |f_j(e(s),Z)-I| ds
        <= C_(T,g) alpha+o_j(1),                            (DAF15)

uniformly over the prescribed available ages. The factor a is
fixed and has been absorbed into the constant. Every later reset
and every other physical jump remains in Q^g.

## 6. Native order and precise limitation

Fix alpha and the original finite buffered strip first. Apply
these statements to its classical sequence, retaining its actual
true exits. All delta_j, h_j, R_j powers, receiving errors and
old-exit errors are then removed as j tends to infinity. The
estimates are uniform over e, so e may depend on alpha or j while
remaining an available deterministic readout map. Only afterward
may alpha tend to zero.

DAF15 is fidelity of the actual phase field at an actual source
descendant. It is not the estimate

    int B_s Q^g_(s,e(s))
          |theta(e(s),X)-I| ds = O(alpha),

for the spatial average theta=int eta(v) f_j(t,x,v)dv.
The latter inserts another receiving velocity and needs its own
curvature/receiving estimate. DCF12--13 still retain their source-age
loss at that interface.

Likewise this theorem does not replace the actual endpoint by
(X_s+uV_s,V_s), compare coefficients at different times, or control
the heterogeneous sender in BRCI/CGD. The actual field values can
be shifted on the specified source Campbell measure. A copied
posterior fitted to a different prior cannot be shifted by merely
relabeling this estimate.

The new statement is the literal deterministic-age, and optional
live-field, source-future estimate with no reciprocal-age loss.
DCF supplies the conditional overshoot mechanism; CWF already
pays several time-integrated counted-work consequences. The
uniform source-future readout is the part made explicit here.

## Evidence

- CPB, classical_prelimit_common_folded_transport_bridge.md,
  9c264371414cff9e6206dfe9c9abb6c36147c00d:
  pointwise original equation comparison, folded coercivity,
  full raw transport/curvature, true exit and future buffer.
- DCF, decaying_count_overshoot_and_uniform_recent_phase_fidelity.md,
  8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002:
  all-birth conditional moments, true postbirth overshoot, and
  the exponential-age phase result.
- CWF, native_count_weighted_fold_and_uniform_mixture_fidelity.md,
  41e902b8db9f8a77f6255e2abbb16c97e4156c9e:
  the genuine receiving deficit and same marked-count convention.
- CBRF, 6f50d7b5b3974bedba713b407994f87787f7adf0:
  clipped paired-remainder identities.
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, and
  FGT, fae39520f1f63fe17a4e092914784ccfa9e8b9be:
  the fixed product-start change of law.
- NMS, native_mark_split_and_order_dependent_doob_drift.md,
  dd50b8948b8b2512961c1e24f83f2c74c042882b:
  counted actual full-drift payment.
- BWS, backward_window_label_shift_at_actual_jumps.md,
  34b3b24d6f800105b68a0a57d94480350fe613d0:
  the earlier backward-window result and its explicitly separate
  forward source-future obligation.

The unrestricted mathematical target remains unresolved.

Written and preserved through the functioning GitHub connector
during the local executor outage. No local numerical execution
is claimed.


Version record: v1, blob 0f04dab5c3ee4dbc3c9efcab7b5dcdea196acb22,
is preserved unchanged at
../versions/actual_source_births_arbitrary_prescribed_future_phase_fidelity_v1.md.
The present v2 only makes the optional-threshold argument in Section 4
use r/2, so that attainment of a cadlag supremum is not assumed.
The deterministic-age, work, and limit-order statements are unchanged.
