# Future mark history: the exact risk chronology and an activity diagnostic

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.

Status: **exact auxiliary identities, an exact finite-channel certificate, and
a conditional-to-the-stated-law activity lemma; independent review requested.**
No unrestricted PDE estimate or counterexample is claimed. The calculation
tests a proposed causal potential, rather than replacing the native problem
by a finite model.

## 1. Candidate and the term that actually appears

The proposed potential is the Bayes risk of the immutable tag after observing
both the native noisy phase and the residual physical mark history up to the
fixed future endpoint. A fixed lower-floor channel is left hidden. This risk
is nonnegative and at most the unaugmented risk. The suggested mechanism was
that opening the future-history window supplies minus the incoming mark
information gain, which could absorb the positive coefficient current.

The one-step calculation below shows that the gain and the receiving hiding
deficit must be distinguished. Opening the window contributes the latter.
The argument is exact and does not differentiate a coefficient.

Fix a binary tag `I`, an incoming observation `O`, and one actual additive mark
`E`, coupled with the same observation noise before and after the jump. Thus

    O'=O+E.

Extra already observed future data may be included in a sigma-field `H`.
Define

    R_in=E Var(I|O,H),
    R_out=E Var(I|O',H),
    R_rev=E Var(I|O,E,H)=E Var(I|O',E,H),
    G=R_in-R_rev>=0,
    J=R_out-R_rev>=0.                                (MHC1)

The equality of the two revealed risks follows because `(O,E)` and `(O',E)`
generate the same sigma-field. It is valid with arbitrary dependence between
the mark, latent phase and tag. The physical backward risk change is

    T=R_in-R_out=G-J.                                (MHC2)

If this event is now included in the newly opened history window, the
augmented risk changes from `R_out` at the old face to `R_rev` at the new face.
Consequently

    Delta Q=R_rev-R_out=-J,                           (MHC3)

not `-G`. Adding the unaugmented risk gives

    Delta(R+Q)=G-2J.                                 (MHC4)

This is only the event component. Copy evolution, hidden physical channels,
changing observation scales and the old future-data conditioning retain
their own terms. Formula (MHC3) does not give a complete native derivative
identity by itself.

For a finite-rate process, include the no-event outcome in `E` and pass to the
first-order small-time expansion. This gives the same formulas for the
incoming revelation rate and receiving hiding rate. When a previously
observed future history is nonempty, the corresponding posteriors and gains
are conditioned on that history. They cannot be replaced by their ordinary
unconditioned counterparts without another identity.

## 2. Exact continuous-time four-state diagnostic

The following calculation shows that `T<=J` does not follow merely from a
common phase Markov law, positive increment-even rows and independent additive
observation noise. It is a local finite-state diagnostic, not a target PDE
counterexample and not a claim about the native coarse/fine faces.

Let phase lie in the cyclic group `Z/4Z`, with states `0,1,2,3`. The two initial
colored masses are

    mu_0=(7/20,0,0,3/20),
    mu_1=(0,7/20,3/20,0).

The tag is initially a function of the physical phase. At source states `0,1`
the jump probabilities on marks `1,2,3` are `(1/10,4/5,1/10)`; at source
states `2,3` they are `(2/5,1/5,2/5)`. The total rate is one at every state.
Both rows are strictly positive, even under `e -> -e`, and their pointwise
ratio is at most four. This is one common pointwise physical generator;
the dynamics never use the tag as an extra input.

Add independent noise with probability

    C=(9/20,1/20,9/20,1/20).

It has full support. The incoming posterior on observed states is

    u=(17/50,33/50,17/50,33/50),
    R=561/2500.

Write the observed colored masses as `m_i=mu_i*C`, and the mark-weighted
incoming masses as

    m_i^e(o)=sum_z mu_i(z)q_z(e)C(o-z).

Their forward physical derivatives are

    dot m_i(o)=sum_e m_i^e(o-e)-m_i(o).

For `r(m)=sum_o m_0(o)m_1(o)/(m_0(o)+m_1(o))`, the backward current is

    T=-sum_o [u(o)^2 dot m_0(o)+(1-u(o))^2 dot m_1(o)]
      =16/625.                                      (MHC5)

The incoming event-revelation rate and receiving hiding rate are

    G=R-sum_e r(m^e)=15876/368125,
    J=G-T=6452/368125.                               (MHC6)

Thus

    T-J=2972/368125>0,
    T/G=2356/3969>1/2.                               (MHC7)

The augmented-history risk has local backward event derivative `-J`, so its
addition does not make this current nonpositive. All quantities were computed
with exact rational arithmetic, not floating point. The script
`experiments/future_history_one_step_exact.py` reproduces the data, derivatives
and assertions; the actual output is
`outputs/future_history_one_step_exact.json`.

### A hidden additive floor remains compatible with the diagnostic

Split the fixed rate `A=1/20` on each nonzero mark from every row and reveal
only the residual marks. The residual total rate is `17/20`, independent of
the source state. The core's physical current is

    T_core=-32/3125.

A locally matched independent copy has the opposite copy-heat derivative.
At the specified positive observation, cancellation of that common core
therefore leaves residual current

    T_res=T-T_core=112/3125.

Recomputing the revelation using only residual marked masses gives

    G_res=3213/59375,
    J_res=G_res-T_res=217/11875,
    T_res-J_res=1043/59375>0.                         (MHC8)

At an empty history face with this matched local copy derivative, the
augmented risk has derivative `-J_res`; the sum leaves the last positive
number in (MHC8). Here the specified observation is an arbitrary full-support
positive-floor input for the local copy generator. It has not been identified
with the exact OSW kinetic-copy law emanating from a zero-age point mass.
Accordingly this certifies the failure of the proposed *algebraic cancellation*,
not failure of every possible full native estimate with its additional terms.

## 3. Infinite small-mark activity can reveal the entire incoming phase

There is a separate limiting issue when the full residual history is revealed.
Bounded ellipticity does not ensure that this history contains only a finite
or small amount of information about the incoming phase.

Here is an explicit row for the diagnostic. Work in scalar phase
`z=(x,v)` and take `0<sigma<1`. Let `A_1,A_2` partition `0<|w|<=1` into
alternating dyadic annuli, with both sets invariant under `w -> -w`:

    A_1=union over even n>=0 of {2^(-n-1)<|w|<=2^(-n)},
    A_2=union over odd  n>=0 of {2^(-n-1)<|w|<=2^(-n)}.

Choose bounded, positive, Lipschitz, injective functions `a_1,a_2` on the real
line; a positive affine transform of `arctan` is one example. Fix `lambda_0>0`
and use the full increment-even row

    q(x,v,w)=lambda_0
                 +a_1(x)1_(A_1)(w)+a_2(v)1_(A_2)(w). (MHC9)

It is bounded above and below by fixed positive constants. The additive
`lambda_0` channel is left hidden. Reveal only the two residual channels.

The following statement is for an actual cadlag common Markov kinetic law
with `X'=V` and this compensator. The counting proof itself needs only the
stated compensator and cadlag paths. Such laws can be constructed at
`sigma<1` by Poisson thinning: the small-mark first absolute moment is finite,
the coefficient functions are Lipschitz, and an L1 Picard argument gives
pathwise uniqueness between the finitely many large common-floor jumps.
The large jumps are then interlaced. This construction discussion is not used
as a substitute for a native sharp-family realization.

For `j=1,2`, set

    m_(j,n)=int_(A_j intersect {|w|>2^(-n)}) |w|^(-1-sigma)dw.

Then `m_(j,n)` tends to infinity at geometric rate, and
`sum_n m_(j,n)^(-1)<infinity` after omitting empty initial truncations. Let
`N_(j,n)(s)` count residual channel-j marks up to time `s` in that truncated
set. Its compensator is

    m_(1,n) int_0^s a_1(X_u)du,
    m_(2,n) int_0^s a_2(V_u)du,

respectively. If `M_(j,n)` denotes count minus compensator, then on a fixed
finite horizon `T`,

    E sup_(s<=T)|M_(j,n)(s)/m_(j,n)|^2
         <=4 T sup a_j/m_(j,n).                     (MHC10)

Doob's L2 inequality and Borel-Cantelli imply uniform convergence to zero
almost surely along these dyadic truncations. Consequently the residual
history on **any** positive window `(t,t+h]` determines

    int_t^(t+h) a_1(X_u)du,
    int_t^(t+h) a_2(V_u)du.                          (MHC11)

Take right difference quotients as `h` decreases to zero. Since `X,V` and
the coefficient functions are right continuous, the history in `(t,t+tau]`,
for any `tau>0`, determines `a_1(X_t)` and `a_2(V_t)`. Injectivity therefore
recovers the full incoming phase `Z_t`. The uniform counting convergence
provides one null set on each fixed finite horizon; this is not a separate
exceptional version chosen at every birth time.

For a common Markov phase family, the immutable initial tag is conditionally
independent of the future residual history given `Z_t`. If the observation
copy is independent as in OSW, this yields

    E[I|O_(t,tau), H_residual(t,t+tau)]=E[I|Z_t],
    Q(t,tau)=r_phys(t),                 tau>0.        (MHC12)

For a live deterministic phase field `F_t=F(t,Z_t)`, the corresponding
augmented risk is identically zero. No uniform coefficient continuity modulus
has been used.

Thus a full-history potential can reduce immediately to the ordinary physical
risk, regardless of the independent copy's positive-age uncertainty. At a
fixed positive copy scale, revealing a history of any positive length already
recovers the phase, whereas the empty history does not. Finite-cutoff reveal
calculations therefore need a separate limit check: information loss may
concentrate at the zero-history face as the mark cutoff is removed.

This example establishes an observation-law limitation. It is not a classical
near-bit counterexample to the target, and it does not show that every
carefully designed *partial* history observation fails.

## 4. Relation to the existing route and the next obligation

The older LCA/WHS sources already show that small physical work does not erase
the independent copy heat:

- `research/2026-11-03-window/root_large_copy_current_asymptotic.md`,
  blob `a65d9e5a73d3e7e3f0c0fa7614578907adf795ec`;
- `research/2026-11-03-window/root_weighted_copy_heat_survival.md`,
  blob `32fdc940d4f9d090039d753194ae55e89bd78d10`;
- its matching audit, blob `e0ebb0bae47b656c4ea3721108bfd92b7906ee24`.

Those complete source versions were read and preserved unchanged. The new
finite-event calculation identifies a separate chronology error: receiver
hiding `J` is what the future-window risk removes, while incoming revelation
`G` remains in the signed physical current. The activity calculation explains
why an infinite residual-history limit cannot be assumed benign.

A renewed history-potential argument must derive its complete conditional
current with the correct `G-J` and `-J` terms, retain copy heat and hidden-core
conditioning, and control the zero-history face uniformly in the mark cutoff.
The simple replacement of the current by minus the history-risk derivative
is not justified. The coefficient-risk/receiving-prior-refit problem remains
open.
