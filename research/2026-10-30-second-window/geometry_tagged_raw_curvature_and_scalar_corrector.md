# Tagged raw curvature and the even-jump scalar corrector

Date: 2026-10-30. Author: `/root/matrix_source_trace`, developing the
tagged-row and even-jump proposals from `/root`.
Status: proved tagged raw-curvature construction and exact corrector
accounting, subject to independent audit. Corrected after the MRP input
check: the sharp profile is CONTINUOUS, and all row changes below use
its supplied original-law martingale, not a classical field equation.
The marked-count example at
the end is an auxiliary diagnostic, not a kinetic counterexample.

Sources: NCF, `../2026-10-30-window/current_common_state_narrow_cap_field.md`,
blob `4590b4f1ea7698d90135d2d112aff62c77958577`, read in full;
and OLU, blob
`dff516979027fa63cb85d0d789f7e5fd17514f06`.

## TRC1. Exact inherited initial and overshoot hypotheses

Use MRP's ORIGINAL continuous ancient sharp profile U_alpha in the
reflected forward convention, with the actual original-law realization
U_alpha(t,Z_t) a true square-integrable martingale. Its predictable
even multiplier k_t lies in [lambda,Lambda]. MRP source is
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, read in full.
No differentiability of U_alpha, state dependence of k_t, or classical
equation on arbitrary laws is assumed. The prescribed initial tagged law
satisfies

    E|U_alpha(0,Z0)-I|<=C alpha,  e_I=1-2I,

and both tag masses are bounded below. NCF2/AHB's deterministic ancient
range and structural maximal moment estimate give, on each fixed T,

    ||sup_(t<=T)dist(U_alpha(t,Z_t),[0,1])||_2<=C_T alpha   (TRC1)

under EVERY actual row in the enlarged structural interval used below.
This
is the new law's own moment estimate, not a likelihood transfer.

For Y=I+e_I U_alpha its negative part is bounded by that same range
overshoot. Thus EY_0<=C alpha and E Y_theta^-<=C_T alpha at every
bounded stopping time. These are precisely the one-sided premises
needed below.

## TRC2. A tag-dependent extremal row pays RAW centered curvature

Put m=(lambda+Lambda)/2, a=Lambda/2, b=(Lambda-lambda)/2,
eta(t)=(1+t)^(-1), m0(w)=min(1,|w|^2), and

    d_alpha(t,w)=alpha^2 eta(t)m0(w),
    q_i(t,z,w)=m-a H_clip(e_i D_w U_alpha(t,z)/d_alpha(t,w)). (TRC2)

The row is even, continuous in phase at each nonzero mark for each
fixed tag, and lies in [lambda/2,Lambda+lambda/2]. It observes the
initial tag; no prelimit uncolored state-row assertion is made.

For x=e_i D_w U_alpha and any original multiplier k in
[lambda,Lambda], the exact scalar clipping estimate gives

    e_i(q_i-k)D_w U_alpha
      <=b|x|-a|x|min(|x|/d_alpha,1)
      <=-(lambda/2)|D_w U_alpha|+(a/4)d_alpha.            (TRC3)

After changing the original row only on an even finite annulus E,
the finite positive Girsanov density changes the field martingale's
drift by (1/2)int_E(q_i-k_t)D_w U_alpha nu. Its possible continuous
martingale part has zero covariation with this purely discontinuous
likelihood. Thus the tagged field's ACTUAL changed-law drift has

    drift(Y) <= s_alpha'(t)
                        -(lambda/4)int_E|D_w U_alpha|nu(dw),
    s_alpha(t)=(a/8)alpha^2 log(1+t) int m0(w)nu(dw).     (TRC4)

Unlike NCF's common-state cap argument, TRC3 is global in U: there
is no central plateau and no vanishing cap slope.

Construct actual laws by NCF's finite-annulus row change and passage,
retaining the discrete initial tag. The exact original-law field
martingale and TRC3 give

    Y_t=Y_0+M_t+s_alpha(t)-A_t,
    dA_t >=(lambda/4)int_(annulus)|D_w U_alpha|nu(dw)dt,  (TRC5)

with A continuous predictable increasing. From its endpoint identity,
TRC1 and the initial deficit,

    EA_T=EY_0-EY_T+s_alpha(T)<=C_T alpha.                 (TRC6)

Localization is removed using the same field growth and moment
envelopes as NCF. The exact selected row passes by continuity of
its generator ON SMOOTH PHASE TESTS on the tagged state space.
This uses continuity of U_alpha at each nonzero mark, not its
derivatives. Each fixed-annulus raw
curvature integrand is continuous in the field values, so the
supermartingale passage retains its domination; increase annuli.
Consequently one obtains an actual full-law family with

    E int_0^T int |D_w U_alpha(t,Z_t)|nu(dw)dt<=C_T alpha,
    E TV(S^U;[0,T])<=C_T alpha.                          (TRC7)

Here S^U=e_I(s_alpha-A), so the second assertion follows directly
from TRC6. The resulting martingale is a true finite-horizon
integrable martingale by the same localization and envelope argument.
No estimate on the original unrelated row law has been transferred.
The limiting source need not have a density in time. It is continuous:
the field process has no predictable jumps, and its predictable
Doob--Meyer compensator therefore has none. Its martingale may have
a continuous part, exactly as MRP permits.

The same compensator has a useful second moment. Let Z=Y-s_alpha,
so Z=Y_0+M-A, and write O_T for TRC1's maximal range overshoot.
Then -O_T-s_alpha(T)<=Z_t<=1+O_T. Integration by parts in A Z,
first at bounded localizations, gives

    EA_T^2/2 <=EA_T+E[A_T(2O_T+s_alpha(T))].

Cauchy--Schwarz/Young, TRC6 and EO_T^2<=C_T alpha^2 absorb a
fixed fraction of EA_T^2. Fatou removes the localization and yields

    EA_T^2<=C_T(alpha+alpha^2).

For K_T=int_0^T int|D_w U_alpha|nu dt, domination in TRC5 therefore
also gives E(K_T+K_T^2)<=C_T alpha on a fixed horizon. The source
has E TV(S^U)^2<=C_T(alpha+alpha^2). This justifies the corresponding
square-integrable martingale promotion directly, if needed.

## TRC3. Original-field optional deficits and receiver classification

For every stopping time theta<=T, optional sampling in TRC5 gives

    E|clip U_alpha(theta,Z_theta)-I|
       =E clip_[0,1](Y_theta)
       <=EY_0+s_alpha(T)+E Y_theta^-
       <=C_T alpha.                                    (TRC8)

Mark OLU's fixed finite receiving channel. For its jth arrival time
tau_j, apply TRC8 to tau_j wedge T and discard the nonnegative
contribution of tau_j>T. Summing j=1,...,L gives

    E sum_(j<=L,tau_j<=T)
                     |clip U_alpha(tau_j,Z_(tau_j))-I|
                                                    <=C_T L alpha.

Compensation is exactly the first-L receiver bound. OLU2--4 therefore
retain the ORIGINAL sharp spatial classifier and a limiting physical
label I=chi(t,X_t), with unchanged positive initial tag masses.
Tag dependence of the prelimit row is permitted by the actual-law
compactness. After readability, the two tagged one-time forward
marginals share the same uncolored state-averaged coefficient, as
in OLU5. No common Markov semigroup is asserted.

No small-mark truncation of the continuous profile equation is used.
The approximation changes the row on finite annuli and leaves the
original actual compensator outside; the full-law passage keeps the
exact original sharp profile itself.

## TRC4. Exact even-jump cancellation, with its new-law compensator

First work with a finite-annulus approximation from TRC2. On its
annulus E, the reference row q_ref equals the displayed tagged q_i;
outside E it remains the original actual k_t. Define on these paths

    g_t=(1/(2alpha)) int_0^t int_E D_w U_alpha(r,Z_(r-))
                                [N(dr,dw)-q_ref nu(dw)dr]. (TRC9)

Its annular integrand xi(w)=D_w U_alpha/(2alpha) is even. Thus the corrected
PROCESS H=U_alpha-alpha g has paired hypothetical increments

    D^H(w)=D_w U_alpha-alpha[xi(w)+xi(-w)]=0, w in E.     (TRC10)

On the reference law, TRC7 indeed supplies

    E_ref TV(g;[0,T])
       <=alpha^(-1)E_ref int_0^T int_E q_ref |D_w U_alpha|nu dt
       <=C_T.                                          (TRC11)

This statement concerns reference-law total variation, not a
law-uniform bound. Under a new row q differing from q_ref only on E,
the finite-annulus likelihood is equivalent and the drift of H is

    drift_new(H)=drift_ref(U_alpha)
                   +(1/2)int_E(q-q_ref)D^H(w)nu(dw)
             =drift_ref(U_alpha).                       (TRC12)

This is a semimartingale drift identity; no original classical
generator applied to U_alpha is being assumed.

In particular choosing q=m on E until a stopping time tau scalarizes
that annular part of the physical row on the interval. Set

    h_alpha(t,z,w)=min(|D_w U_alpha|/d_alpha(t,w),1).

Since m-q_ref=a H_clip(e_I D_w U_alpha/d_alpha), compensation
under this NEW scalar-before-tau law gives the exact mean identity

    alpha E_new[e_I g_tau]
       =(a/2)E_new int_0^tau int_E |D_w U_alpha| h_alpha nu dt. (TRC13)

In contrast, the favorable tagged drift inherited in H is

    e_I drift_ref(U_alpha)
      =(1/2)int_E(m-k_t)e_I D_w U_alpha nu
                       -(a/2)int_E|D_w U_alpha|h_alpha nu. (TRC14)

The second term in TRC14 is EXACTLY the mean correction in TRC13.
Returning from H to U adds it back. In particular the lower range
bound

    I+e_I H_tau >=-O_T-alpha e_I g_tau

does not yield a new raw-curvature estimate: after expectation the
entire a-weighted curvature credit cancels. Replacing e_I g by |g|
only weakens that inequality. The cruder margin (a-b)/2 cannot
absorb a debit of a/2; equality of these two coefficients when b=0
is still critical, not a strict absorption.

For the full limiting TRC law, the same finite-annulus correction
retains its ACTUAL source S^U under the row change, but that source
can contain an additional limiting BV defect. TRC13 and the need for
a new-law stopping estimate remain valid; TRC14 is asserted here for
the finite-annulus approximations where its exact original-martingale
derivation applies. No density formula for the limiting source is
inserted.

Stopping or clipping g at a level M therefore needs a NEW-LAW
estimate of its exit probability and any overshoot. TRC11 alone
cannot give P_new(tau_M<=T)<=C/M. Widening a deterministic range
bound from O(alpha) to O(M alpha) generally pays curvature only
at O(M alpha), which in turn permits a correction variation O(M),
not the O(1) needed for that Markov bound. The next example makes
this failure of inference concrete.

## TRC5. A stopped-corrector diagnostic with fixed rates

This is a finite marked-count model, NOT the kinetic mark geometry.
Both signs of a mark increment the retained counter n by one; hence
their two hypothetical increments agree. It is used solely to test
the proposed implication from reference budgets to new-law stopping.

Fix T=1, original multiplier k=1, scalar m=2 and extremal reference
q_ref=1/2, corresponding to lambda=1,Lambda=3. Let the base total
arrival rate be R tending to infinity. Set K_R=ceil(3R/2) and

    u_R(t,n)=P(Poisson(R(1-t))>=K_R-n),
    epsilon_R=u_R(0,0),
    alpha_R=epsilon_R/(1-epsilon_R),
    U_R(t,n)=(u_R(t,n)-epsilon_R)/(1-epsilon_R).

At t=1 use u_R(1,n)=1_(n>=K_R). This bounded space-time function
solves the original rate-R backward equation and makes U_R(t,N_t)
a bounded original-law martingale. It is increasing in n. Its range
is [-alpha_R,1] under EVERY path law, and alpha_R tends to zero by
the elementary Poisson Chernoff bound.

Take both initial tags with probability one half. For I=0 start at
n=0; for I=1 start at n=K_R. The respective initial U values are
exactly zero and one, and the second branch remains identically one.
On the first branch write Delta U(t,n)=U(t,n+1)-U(t,n)>=0.
Under the low reference rate q_ref R,

    E_ref U_R(1,N_1)
       =-(k-q_ref)R E_ref int_0^1 Delta U(t,N_t)dt
       >=-alpha_R.

Thus the reference raw paired-curvature cost and signed source are
O(alpha_R), exactly as in the proposed tagged budget argument.
Define the paired-cancelling correction

    g_t=alpha_R^(-1) int_0^t Delta U(r,N_(r-))
                                      [dN_r-q_ref R dr].

Its reference expected total variation is at most

    (2q_ref R/alpha_R)E_ref int Delta U dt
                                   <=2q_ref/(k-q_ref)=2. (TRC15)

For EVERY low-branch canonical counter path starting at n=0, the original backward equation
also gives the identity

    g_t=U_R(t,N_t)/alpha_R
              +((k-q_ref)R/alpha_R)int_0^t Delta U dr
          >=U_R(t,N_t)/alpha_R.                          (TRC16)

Under the scalar rate mR=2R law,

    P_m(U_R(1,N_1)=1)=P(Poisson(2R)>=ceil(3R/2)) ->1.

Therefore for every fixed M,

    P_m(sup_(t<=1)g_t>=M)->1.                            (TRC17)

The law that runs with row m up to this first exit and q_ref after
it has the SAME exit-event probability: couple the finite-rate laws
to agree until that stopping time. Freezing the corrector afterward
does not change the exit event. On the mixed tagged law the exit
probability is bounded below asymptotically by one half, so it still
cannot obey C/M uniformly in M.

The model has exact initial endpoints, a pathwise O(alpha) overshoot
bound, a bounded original martingale, and an O(1) reference correction
variation, while new-law exits are typical. It does not have the
physical kinetic increment geometry or the sharp spatial modulus,
so it neither refutes the target nor rules out a repair using those
additional inputs. It does rule out the claimed stopping inference
from the listed budget identities alone.

## Exact gain and next obligation

The positive gain is TRC2--8: allowing the initial tag in the row
gives full RAW original-field curvature and signed source at O(alpha),
without NCF's repaired central plateau. This permits a genuine global
raw-curvature cost, developed separately. The even-jump corrector
has exact scalarizing algebra, but its reference variation bound
does not control its scalar-law stopping. A successful use of that
corrector must add a genuinely new new-law estimate or another
mechanism paying its mean/overshoot, not transfer TRC11 unchanged.
