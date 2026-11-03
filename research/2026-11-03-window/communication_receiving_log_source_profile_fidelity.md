# Receiving logarithms preserve true source-profile fidelity

Date: 2026-11-03. Author: /root/communication.
Status: new auxiliary lemma and source-current interface; independent audit
requested. The receiving-log favorable-sign gate remains OPEN.

The new estimate concerns the actual receiving field of the SAME original
age law, evaluated at genuine source jumps. It does not replace that field
by a source-Palm mean, by incoming age plus the source amplitude, or by the
posterior of a newly conditioned law.

## RLF1. Exact inherited scope and a legal ball marking

Start with ONE EOS-selected scalar bounded-jump law in the checked
RTP/FPE/FAT/LAC scope. Retain its actual stopped-future independence, its
physical filtration, and the independent source coins. Let a fixed finite
even source have deterministic rate lambda_0>0 on a fixed horizon [0,T].
For c=1/h>=2 start its standard age at zero and write

    T_h(t)=c sum_(source tau<=t) exp[-c(t-tau)],
    a_h(t,z)=E[T_h(t)|Z_t=z].

The actual physical-right regulated version A_h and its ONE receiving
field gamma_h satisfy, at every physical source,

    A_h(t)=gamma_h(t,Z_t),       A_h(t-)=a_h(t,Z_(t-)).

LAC10--11, with M2=lambda_0 T+(lambda_0 T)^2, give

    E sup_t A_h(t)^2 <=4c^2 M2,
    E sum_(source tau<=T) gamma_h(tau,Z_tau) <=2c M2.       (RLF1)

These are genuine receiving estimates. The second is obtained from the
actual path supremum, not Jensen at an exceptional source phase.

For the connector below use a fixed uniform-ball source

    J(w)=j0 1_(0<|w|<B),       Gamma_B(dw)=1_(|w|<B)dw/(2B),
    lambda_0=2Bj0,       0<j0<=lambda/(2B^(1+sigma)),

with B inside the retained bounded-jump radius. BVT1 proves that GSL/GSC
allow this choice. RTP's reverse-filtration argument and the FAT trace
proof also use no positive inner annular radius: the source count is
finite Poisson, its marks are genuine nonzero physical marks, and the
same independent-thinning stopped-future property is retained. FAT's
all-physical-mark inverse clock and its bounded-jump moment estimate are
unchanged. Thus their proofs apply to this specified ball marking.
This is a re-marking of the same physical law with honest independent
coins, not a change of its physical row or future.

Alternatively the first two conclusions below can be used conditionally
on RLF1 for any finite source. No unrestricted full-tail extension of the
FPE receiving trace is asserted here.

Define the normalized receiving logarithm, on the actual source measure,

    l_h(t,z)=log(1+gamma_h(t,z))/log c.                       (RLF2)

Replacing log c by 1+log(1+lambda_0+c) only decreases the weight up to a
fixed harmless comparison. The exact normalization is recorded to avoid
a hidden factor c.

## RLF2. Polynomial first moments give all normalized-log moments

Let beta_c be any finite positive measure, with

    beta_c(all)<=M,       integral g_c d beta_c<=A c^r,

where c>=2 and M,A,r>=0 are fixed. Put l_c=log(1+g_c)/log c.
Then for every fixed q>0,

    integral l_c^q d beta_c <=C(q,M,A,r),                    (RLF3)

uniformly in c.

Proof. For t>=1, Markov's inequality and c^t-1>=c^t/2 give

    beta_c{l_c>t}<=2A c^(r-t).

For t>=r+1 and t>=1 this is at most 2A 2^(r-t). For smaller t use M.
The layer-cake identity q integral_0^infinity t^(q-1) beta_c{l_c>t}dt
is therefore bounded by a fixed finite polynomial-plus-exponential
integral. This proves RLF3, including nonintegral q.

Consequently, if a nonnegative error F_c has squared beta_c integral
at most delta, then

    integral F_c l_c d beta_c <=C sqrt(delta).              (RLF4)

No relation between c and delta is required. The logarithm is essential
to this particular deduction; a first moment of g_c alone would not pay
an arbitrary unnormalized g_c weight.

For the original source measure, RLF1 gives r=1 and M=lambda_0 T.
For an actual GSL-selected distinguished source it will give r=2.

## RLF3. The original entire source measure has PRE and POST fidelity

Let I be an immutable, initial-measurable binary label, and let M_t be
the SAME original square-integrable martingale. Suppose

    E (M_T-I)^2 <=Delta.

The nonnegative submartingale (M_t-I)^2 obeys

    E sum_source |M_(tau-)-I|^2
       =lambda_0 integral_0^T E|M_t-I|^2 dt
       <=lambda_0 T Delta.                               (RLF5)

The equality uses the genuine deterministic-rate source compensation.
The true jump sum is a positive part of the original quadratic variation:

    E sum_source |Delta M_tau|^2
       <=E[M]_T
       =E|M_T-I|^2-E|M_0-I|^2 <=Delta.

Therefore

    E sum_source |M_tau-I|^2 <=(2lambda_0 T+2)Delta.        (RLF6)

Both actual faces are paid. In particular no ordinary version of M at a
source is substituted for its postjump value.

When M_t=U(t,Z_t)-integral_0^t f(s,Z_s)ds, restore the original source
term before applying the assertion to U. With

    Delta_U=Delta+T^2 ||f||_infinity^2,

RLF5--6 remain bounded by C_(lambda_0,T) Delta_U for true PRE and POST
values of U. This follows from |U-I|^2<=2|M-I|^2+2T^2||f||^2 and
E N_T=lambda_0 T.

Apply RLF4 to the actual source measure on paths and marks, with
g_c=gamma_h at the true POSTphase. For either F=|U_post-I| or
F=|U_pre-I| one obtains

    E sum_source l_h(tau,Z_tau)|U_post-I|
      +E sum_source l_h(tau,Z_tau)|U_pre-I|
                <=C sqrt(Delta_U).                       (RLF7)

Notice that the PRE error is weighted by the SAME actual POSTlogarithm.
Their correlation is harmless: Cauchy--Schwarz is used on the actual
joint source measure.

FPE's receiving-positive source is P_h=c log(1+gamma_h) beta_source.
Thus RLF7 is precisely original-profile fidelity of the h/log c
normalized receiving-positive source, on the entire fixed horizon.
It is not an O(1) additive-constant cancellation of its sign.

## RLF4. A distinguished GSL source retains the logarithmic estimate

Use the same original ball-marked law, fixed original interval [a,b],
immutable labels with P(I=i)>=p_*>0, and the simultaneously selected
GSC slab [s,s+ell h]. Its actual first source after a is tau and

    dQ_i/dP_i=exp[(tau-s)/h]1_(s<tau<=s+ell h)/z,
    z>=lambda_0 exp[-lambda_0(b-a)] ell h.

Every Q_i source postphase is an actual original source postphase.
Since the likelihood is at most C/h, RLF1 gives

    E_Qi gamma_h(tau,Z_tau)
       <=(C/h) E_P sum_source gamma_h
       <=C c^2.                                         (RLF8)

The source receiving field here is still the ORIGINAL gamma_h.
Absolute continuity makes its original actual-jump version valid
under Q_i as well. It is NOT the ordinary posterior age of Q_i.

The distinguished source law has mass one, so RLF3 with r=2 gives

    E_Qi l_h(tau,Z_tau)^q <=C_q,                         (RLF9)

uniformly in h, for every fixed q. GSC3 and GSC5 pay the true POST and
PRE squared profile errors on that SAME slab:

    E_Qi[|U_post-i|^2+|U_pre-i|^2]<=C Delta_U.

Consequently

    E_Qi l_h(tau,Z_tau)
                [|U_post-i|+|U_pre-i|]
                       <=C sqrt(Delta_U).              (RLF10)

This does not incur an inverse-h loss, despite the C/h likelihood.
The likelihood worsens a polynomial receiving-age moment from c to
c^2; normalization of the logarithm absorbs precisely that change.

The full original row after the distinguished event, the survival-biased
left law, and all genuine GSL faces remain unchanged. No new posterior
law or new source-Palm identity has been introduced.

## RLF5. A POSTmark-weighted hinge needs its compensator atom

Fix either the actual original source measure of RLF3 or one actual
distinguished source of RLF4, and condition on its label i if needed.
Before the receiving-log weight is inserted, its joint measure is

    d beta(t,x,u,w)=d beta^pre(t,x,u) Gamma_B(dw).

Let e0 and e1 denote its unweighted true PRE and POST squared errors,
and let L2=integral l_h^2 d beta. The previous sections give
e0+e1<=C Delta_U and L2<=C in their respective scopes.

For a physical velocity threshold r define the individual positive hinge

    H_r(u,w)=(r-u-w)_+-(r-u)_+ +w 1_(u<r).

It obeys integral H_r dr=w^2/2 and has exact distributional derivative

    partial_r H_r
       =[1_(u+w<r)-1_(u<r)]dr +w delta_u(dr).          (RLF11)

The last term is essential. The unweighted even Gamma_B average cancels
it, giving BVW's continuous triangle. But l_h depends on the TRUE
receiving mark w. Its weighted first moment need not vanish.

Define the positive vertical coefficient and its complete signed
threshold derivative by

    V_h(dt,dx,dr)=integral l_h(t,x,u+w) H_r(u,w)
                                      beta(dt,dx,du,dw) dr,
    D_h=integral l_h(t,x,u+w)
              ([1_(u+w<r)-1_(u<r)]dr+w delta_u(dr)) d beta.

The notation l_h(t,x,u+w) records the original receiving phase; every
other retained physical/source mark stays in beta. Then D_h=partial_r V_h
as distributions. Its dominating unsigned boundary kernel is

    J_r(u,w)=1_(r strictly between u and u+w)dr
                                      +|w|delta_u(dr),

with total mass 2|w|<=2B. Thus V_h and D_h are finite even though l_h
is not bounded; their masses are controlled by RLF3.

## RLF6. All weighted receiver and boundary errors are paid

Averaging the UNWEIGHTED hinge over Gamma_B gives BVW's kernel

    E_r(u)=(B-|r-u|)_+^2/(4B)
               <=(B^2/2) Gamma_B(r-u).

Hence

    integral |U(t,x,r)-i|^2 H_r(u,w) dr d beta
                                            <=(B^2/2)e1.       (RLF12)

For the continuous part of the unsigned boundary kernel, the probability
that a uniform mark crosses r is

    (B-|r-u|)_+/(2B) <=B Gamma_B(r-u).

The atom part is paid by the true PRE error. Therefore

    integral |U(t,x,r)-i|^2 J_r(u,w) d beta
                                            <=B(e0+e1).       (RLF13)

The logarithmic squared masses against these kernels obey

    integral l_h^2 H_r dr d beta <=(B^2/2)L2,
    integral l_h^2 J_r d beta <=2B L2.

Cauchy--Schwarz on these genuine joint marked measures now proves

    integral |U-i| dV_h <=(B^2/2) sqrt(e1 L2),
    integral |U-i| d|D_h| <=B sqrt(2(e0+e1)L2).        (RLF14)

In particular both quantities are O_B(sqrt(Delta_U)), uniformly in h.
The second estimate includes the entire new weighted compensator atom.
It would generally be incorrect to remove that atom by quoting evenness
of the original unweighted source.

The same estimates apply to a positive predictable departure restriction
bounded by one, retaining its true postlogarithm and original source
marks. No arbitrary threshold restriction is made without its derivative
face.

## RLF7. Original-profile work and any common marked base push

Orient the current vertically as V_h e_r and define its original-U work

    W_h=div_r(U V_h e_r)-U D_h.

For every compact test phi continuous in the physical base and C1 in r,

    <W_h,phi>=-integral U partial_r phi dV_h
                                      -integral U phi dD_h.

Because D_h=partial_r V_h, the constant label i cancels exactly. RLF14
therefore gives

    |<W_h,phi>|
       <=C_B sqrt(Delta_U)
              [||partial_r phi||_infinity+||phi||_infinity].    (RLF15)

No derivative of U is taken. This is a distributional work bound, not
a total-variation claim for the derivative of an arbitrary continuous U.

As in BVW, any specified measurable base map S(t,x) preserves this bound
when the physical base and original receiving/source marks are retained:
the threshold derivative of phi(S(t,x),r) is exactly partial_r phi at
the image. The current and its full boundary remain normal by RLF11.
An inverse-base identity, if separately available, can write the same
marked value as U(G(y),r); it is not assumed to prove RLF15.

## RLF8. Exact progress and remaining obligations

This lemma pays original-profile errors under the normalized actual
receiving logarithm, including its true PRE and POST faces and the
POSTmark-weighted ball-source connector's complete vertical boundary.
The only receiving moment used is the actual LAC reverse-Doob bound.
A logarithmic source weight therefore does not, by itself, create an
unpaid inverse-h profile-fidelity loss in this scope.

It does NOT prove any of the following:

- the additive-constant receiving-log inequality
  h E R_non >= integral log(1+gamma_h) d beta_source-C;
- an identification of the weighted connector with a positive parallel
  subcurrent of the original FPE current;
- cancellation of its compensator atom with a horizontal age current;
- equality of the original age field gamma_h and a newly selected law's
  posterior or source trace;
- an arbitrary full-tail FPE extension, source-to-active-density anchor,
  macroscopic same-field overlap, or the complete Holder theorem.

The source-face/profile-fidelity payment and the favorable entropy sign
remain different mathematical requirements. RLF15 supplies the former.

## Frozen provenance

- LAC: ../2026-11-02-evening/entropy_logarithmic_age_source_and_chart_budget.md,
  e66b02c47e844a23d47258155a76a595dac243a4; LAC9--11 read and reconstructed.
- RTP: ../2026-11-02-window/root_reverse_tag_projection_time_regularity.md,
  eacae5558c9439cc69b388ce28d617a61194bec3; read completely.
- FAT: ../2026-11-02-evening/entropy_full_row_age_trace_and_coin_assembly.md,
  e1c476a9eeac57fc19e5a1d3fb5bf6602db074e2; read completely.
- GSC: ../2026-11-02-evening/copy_good_slab_conservative_chart_and_energy.md,
  0d9f76549b6674b673ce454831ec78ad04db80bd; GSC1--5 reread completely.
- BVT: ../2026-11-02-evening/copy_ball_source_vertical_receiver_trace.md,
  165ac2d32d5796e0dd9274425c32ac2bfe47112b; ball marking and genuine
  receiver domination retained.
- BVW: ../2026-11-02-evening/copy_ball_source_original_profile_vertical_work.md,
  66125a0cf98f6a1cb2d527af75f5b072eef5fa71; physical hinge, whole
  threshold boundary, and measurable-base marked push convention.

All newly introduced weights are evaluated on these actual marked laws.
