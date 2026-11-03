# The age-weighted receiving classifier: uniform bad flags and the remaining POST cost

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: auxiliary actual-clock bounds and a sharp clock-algebra diagnostic;
independent audit requested. The final diagnostic is not a classical
state-profile counterexample. It identifies what the clock argument alone
can and cannot pay.

## WRC1. Disjoint actual birth and receiving marks

Let one conservative actual kinetic law satisfy X'=V and the full even
stable bounds, with pure-jump velocity, zero symmetric drift, no continuous
velocity martingale, and bounded initial velocity. Fix a genuine finite
EVEN birth channel lambda_B Gamma_B with

    lambda_B Gamma_B(z)<=lambda |z|^(-d-sigma)/2.

Its count N_B is Poisson with deterministic rate lambda_B. Every source
mark remains an original physical jump. Write K_res=K-lambda_B Gamma_B
for the compensator of the other, separately marked jumps; it still has
stable lower floor lambda/2. This is a marking decomposition, not a change
of the physical law or deletion of marks.

Use the seeded age

    T_eta(t)=lambda_B e^(-t/eta)
                +eta^(-1)sum_(B-source s<=t)e^(-(t-s)/eta).

For R>=1 define

    c_R=(lambda/2)(2R)^(-d-sigma),
    a_R=c_R |B_R|=c_(d,sigma)lambda R^(-sigma),
    omega_R(t,z)=c_R 1_(|V_(t-)|<=R,|V_(t-)+z|<=R)/K_res,t(z).

Apply omega_R only to the RESIDUAL marks and let A_R be their actual
weighted counting clock. Its jumps lie in [0,1], and

    predictable rate(A_R)=a_R 1_(|V_(t-)|<=R)<=a_R.     (WRC1)

At a B birth, A_R has no jump. This disjoint marking is convenient for
the exact chronology below. It preserves the same original receiving
field U and the same uniform receiving ball as PST.

## WRC2. The age-weighted velocity tail is uniform in eta

For all R above a fixed structural/source/initial threshold,

    sup_(0<=t<=T) E[T_eta(t)1_(|V_t|>R)]
                                         <=C lambda_B R^(-sigma). (WRC2)

The source need not be bounded for this statement. Its genuine domination
by the original stable upper measure gives
`Gamma_B{|z|>R}<=C R^(-sigma)` for R>=1. The original ordinary velocity
has the same weak-critical maximal tail from bounded initial velocity.

Disintegrate each true source by its PREhistory, time s and mark. Its
PREvelocity has the original deterministic-time law. For lag u=t-s,

    |V_t|<=|V_(s-)|+|source mark|+sup_(s<=r<=t)|V_r-V_s|.

The first two tails have the stated order; the conditional last tail is
at most C u R^(-sigma) by the original upper-row maximal estimate from
the true POSThistory. Exponential lag averaging has total source mass
lambda_B and bounded u moments. The seed is an ordinary-law term. This
proves WRC2 without applying Holder to E T_eta^2 and losing a power of
eta. In particular the time-integrated age-weighted velocity bad set is
O(lambda_B R^(-sigma)) uniformly in eta<=T.

## WRC3. The saturated receiving cap also has uniform age-weighted TIME mass

For every eta>0,

    E int_0^T T_eta(t)1_(A_R(t-)>=1)dt
                    <=lambda_B a_R(T^2+2eta T+eta^2).         (WRC3)

The seed costs at most

    lambda_B int_0^T e^(-t/eta) P(A_R(t-)>=1)dt
          <=lambda_B a_R int_0^infinity t e^(-t/eta)dt
          =lambda_B a_R eta^2.

For a genuine birth time s, split according to A_R(s)>=1/2. Since the
channels are disjoint, A_R(s)=A_R(s-), so this is a predictable source
test. Each birth's future exponential TIME kernel has mass at most one.
Source compensation bounds this first contribution by

    lambda_B int_0^T P(A_R(s-)>=1/2)ds
        <=2lambda_B int_0^T E A_R(s-)ds
        <=lambda_B a_R T^2.

On the remaining histories, reaching A_R(s+u-)>=1 requires a future
increment of at least 1/2. The conditional expected increment after the
TRUE source POSThistory is at most a_R u by WRC1. Conditional Markov
therefore bounds its probability by 2a_R u. Integrating against
eta^(-1)e^(-u/eta)du costs at most 2a_R eta PER birth. Summing the true
births costs 2lambda_B a_R eta T. This proves WRC3.

There is no future event inside a compensator. The future cap event was
estimated after conditioning at the actual birth stop. No source-Palm
future, independence of A_R and N_B, or ordinary-time replacement of a
receiving trace is used.

For eta<=T, WRC2--3 show that BOTH usual PST bad flags have
age-weighted time mass O(lambda_B R^(-sigma)). Thus an inverse-age loss
in this classifier does not come from those discarded flags.

## WRC4. The actual weighted POSTvalue identity

Let M be the original square-integrable martingale and I its immutable
initial binary label. Set Y=M-I and delta=E|Y_T|. First consider the
homogeneous profile case M_t=U(t,X_t,V_t), with the original continuous
U, and put

    q_R(t,x)=|B_R|^(-1)int_(B_R)clip_[0,1]U(t,x,u)du.

Define the receiving clock capped after its threshold-one crossing,

    A_R^cap(t)=int_(0,t]1_(A_R(s-)<1)dA_R(s),
    A_R^cap(T)<=2.

Its age-weighted version is

    C_(eta,R)(t)=int_(0,t] T_eta(s-)1_(A_R(s-)<1)dA_R(s).

This is an actual positive optional jump clock. The weight is the TRUE
PREage; a receiving mark is not a B birth. Exact uniform-ball cancellation
of K_res, followed by linearity of binary absolute error under clipping,
gives

 E int_0^T T_eta(t-)1_(A_R(t-)<1)
                         |clip M_t-I|dA_R(t)
   =a_R int_0^T E[T_eta(t)1_(|V_t|<=R,A_R(t-)<1)
                                      |q_R(t,X_t)-I|]dt.      (WRC4)

M_t here is the actual POSTvalue at the receiving event. Replacing it by
M_(t-) would destroy this equality.

The optional postvalue identity of SCT, or conditional Jensen at the
true receiving stops followed by positive truncation, gives

    E int |Y_t|dC_(eta,R)(t)
                           <=E[|Y_T| C_(eta,R)(T)].           (WRC5)

Pathwise,

    C_(eta,R)(T)<=2 sup_(t<=T)T_eta(t)
                         <=2lambda_B+2eta^(-1)N_B(T).

Consequently the receiving predictor error in WRC4 is at most

    a_R^(-1)[2lambda_B delta
                        +2eta^(-1)E(N_B(T)|Y_T|)].           (WRC6)

There is no independence assumption between N_B(T) and Y_T. The full
terminal count correlation is retained. LAF pays a TIME-integrated age
fidelity without eta^(-1); it does not remove the factor in WRC6.

If U differs from M by a bounded accumulated forcing, its additional
receiving error is paid directly using
E C_(eta,R)(T)<=a_R lambda_B T. A deterministic discrepancy D_0 therefore
adds at most lambda_B T D_0 AFTER division by a_R. No count-correlation
or inverse-age factor is necessary for that separate deterministic term.

## WRC5. A birth-count cap gives an explicit direct classifier gate

For an integer n>=1 add the predictable flag N_B(t-)<=n to C_(eta,R).
Its terminal value is then at most 2(lambda_B+n/eta). Exact cancellation
still holds with that same flag. Thus the capped predictor error is at
most

    2a_R^(-1)(lambda_B+n/eta)delta.                    (WRC7)

The discarded birth-count flag has an eta-uniform time payment:

 E int_0^T T_eta(t)1_(N_B(t)>n)dt
   <=E[(lambda_B min(eta,T)+N_B(T))1_(N_B(T)>n)].       (WRC8)

This follows pathwise by integrating each actual birth's exponential
kernel, whose mass is at most one. For eta<=T the right side has a
Poisson bound C exp[-c n log(e+n)], with fixed source/time constants.
It is discarded BEFORE dividing by a classifier threshold.

Now retain PST's actual same-time sharp modulus for this SAME U:

    |q_R(t,x)-q_R(t,y)|
                   <=e^(C_0 alpha)|x-y|^(alpha/(1+sigma)),
    delta<=C alpha.

Observe only X_t through the exact independent spatial stable copy of
horizon h=e^(-S). Let R_(eta,X)(t,h) be the UNNORMALIZED Bayes quadratic
risk of I under the positive population E[T_eta delta_(I,X_t+G_h^x)].
The nearest-near-zero/near-one-set classifier of PST applies to this
positive population with no posterior relabeling. Set
epsilon=alpha S/(16sigma), in the same permitted range as PST.

Use WRC7 for its good-set threshold error, WRC2--3 for velocity and
receiving-cap flags, WRC8 for the birth-count flag, and E T_eta=lambda_B
for the independent copy tail. The result is

 lambda_B^(-1)int_0^T R_(eta,X)(t,e^(-S))dt
   <=C [R^sigma(1+n/eta)/S
          +R^(-sigma)+exp(-c n log(e+n))+exp(-cS)],     (WRC9)

for eta<=T and structural lower thresholds on R,S. Constants retain the
fixed positive lambda_B; no estimate uniform as lambda_B->0 is asserted.

When S/(1+n/eta) is large, choose
`R^sigma=sqrt[S/(1+n/eta)]`. The first two terms become
O(sqrt[(1+n/eta)/S]). For fixed eta, slowly increasing n therefore gives
a valid direct fine-copy classifier. Along eta->0 it requires, at a
minimum, eta S/n tending to infinity for this estimate to vanish.

That requirement is incompatible with CST's displayed small-age/current
diagonal eta=tau0^M when S=log(1/tau0): there eta S tends to zero. This
is a limitation of the PRESENT direct receiving/cap argument, not an
impossibility theorem for a different interface. CST's joint observed
variation already transfers the ordinary copied risk on its own legal
diagonal; WRC9 does not improve that fact into a favorable current bound.

## WRC6. The inverse-age POST cost is sharp for actual clock algebra

Here is a fixed-time, bounded-martingale diagnostic. It is deliberately
not claimed to be M=U(t,X_t,V_t) for a deterministic classical profile.
It tests only an attempted deduction from optional-clock identities and
small terminal error, which are the inputs used in WRC5--7.

Inside an actual constant full stable row, mark TWO disjoint fixed finite
even channels with independent Poisson counts N_B,N_C of positive rates.
Both can use the same bounded mark density with independent channel
colors; choose their rates small enough to fit below the stable floor.
All remaining original jumps remain present. Fix T>0 and eta<T/2, and
let

    J_1=[T-eta,T-eta/2],   J_2=(T-eta/2,T],
    E_eta={N_B(J_1)>=1 and N_C(J_2)>=1}.

Set I=0 and M_t=P(E_eta|F_t). This is a bounded [0,1] true martingale
in the original physical/marked filtration, with terminal value
1_(E_eta), no overshoot, and

    delta=E|M_T-I|=P(E_eta)
           =(1-e^(-lambda_B eta/2))(1-e^(-lambda_C eta/2))
                                      comparable to eta^2.    (WRC10)

Use the B-age T_eta, and the receiving clock consisting of only the
FIRST actual C event on [0,T], so its total mass is at most one. On the
event that there is a B birth in J_1, no C event before J_2, and a C
event in J_2, that first receiving event tau certifies E_eta. Therefore
M_tau=1 at its TRUE POSTvalue. Its PREage is at least e^(-1)/eta.
The event has probability comparable to eta^2, with a constant including
e^(-lambda_C T). It follows that

    E int_0^T T_eta(t-)M_t dN_C^first(t)>=c eta.       (WRC11)

The upper bound from WRC6 is also O(eta): independence of the two
designated Poisson counts and their increments gives
E[N_B(T)1_(E_eta)]<=C delta. Thus the weighted receiving error is of
order delta/eta, even with a receiving cap of ONE event.

By contrast, LAF's actual source-stop/time-integral argument gives

    E int_0^T T_eta(t) M_t^2 dt
      <=lambda_B min(eta,T)delta+E[N_B(T)1_(E_eta)]
      <=C delta.                                       (WRC12)

This is a concrete separation between age-uniform TIME fidelity and the
actual weighted POST receiving trace. The source clocks are genuine
channels of an admissible full stable kinetic law, but M uses their
retained event history rather than a deterministic current-state profile.
Accordingly WRC11 is not a refutation of a stronger theorem exploiting
the original classical U, receiving-energy geometry, or positive-age
spatial information. Those additional premises would need to enter at
a new explicit step; clock capping alone does not provide it.

## Source ledger and remaining obligation

- PST: `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
  `3bbea01809952f61915f6758eaa86d7ff5164f93`, read in full for the original
  receiving-ball cancellation and classifier.
- LAF: `alternative_linear_age_original_profile_fidelity.md`,
  `b97bed3a45f1e921baa195ee582024fc0d9a3177`, including its true PREage
  weighted-energy distinction.
- CST: `alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`, for actual source PREhistory
  disintegration and the current-transfer diagonal.
- SCT's exact optional postvalue identity is also reconstructed by
  conditioning at the true receiving stops in WRC4; no clipping of M is
  asserted to be a martingale.

The next positive obligation is a genuinely profile-sensitive improvement
of WRC6, or a signed estimate that bypasses its absolute receiving trace.
The uniform velocity and cap-flag estimates do not supply that missing
improvement. The exact repository target remains unresolved.
