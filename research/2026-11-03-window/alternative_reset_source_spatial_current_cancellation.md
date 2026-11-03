# A genuine bounded-mean source cancels a prescribed spatial current

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.
This is an exact source/current interface on the original law. It does
not prove a favorable upper bound for the complete EWR current.

The new ingredient is a non-even MARKED SOURCE inside an unchanged
increment-even physical row. Its mean creates a first-order spatial
information current. A completed partial velocity reset cancels the
bounded part of the physical velocity current while keeping a constant
birth rate and the exact affine age reaction.

## RSC1. Actual law and a source of prescribed bounded mean

Use CST's conservative original law, immutable initial binary label I,
pure-jump/no-continuous-martingale velocity, zero symmetric-truncation
drift, full increment-even stable upper bound of order 0<sigma<2, and
bounded initial velocity for the signed flux realization. The lower
stable floor is used only to select the genuine source below. The
physical row and law are never changed.

Let m:R^d->R^d be bounded and globally Lipschitz. Let g0 be an even
compactly supported probability density, supported in B_(B0), and
bounded by C0. At a prevelocity v choose the source mark law

    Gamma_v(dw)=g0(w-m(v))dw.                         (RSC1)

Its mean is m(v), and all source increments have magnitude at most
B=B0+||m||_infinity. Select a fixed positive rate lambda0 satisfying

    lambda0 C0 <= (lambda/2) B^(-d-sigma).

Then lambda0 Gamma_v(dw) is dominated by half the original lower
stable row, uniformly in v. Fresh thinning of the original marked
jump measure gives a genuine source channel with compensator
lambda0 dt Gamma_(Vpre)(dw). Its TOTAL rate is the constant lambda0.
Its marked law is generally not even. This does not remove evenness
from the full original row: the source is only a marking of that row,
and no separately drift-free residual dynamics is asserted.

Set, with the equilibrium seed retained,

    T_eta(t)=lambda0 e^(-t/eta)
       +eta^(-1) sum_(source s<=t)e^(-(t-s)/eta).

Thus E T_eta=lambda0 and dT_eta=-(T_eta/eta)dt+eta^(-1)dN_source.
Let mu_t^i and n_(eta,t)^i be the original and T_eta-weighted spatial
I=i measures. Each has its original immutable tag. At a source, X
and I do not jump, so the source's nonzero velocity mean does NOT
change the exact spatial reaction

    eta^(-1)(lambda0 mu_t^i-n_(eta,t)^i).            (RSC2)

## RSC2. First-order genuine-cohort expansion

Let g_ell be the isotropic stable spatial copy kernel used by CST/EWR,
at positive spatial scale ell. Its derivatives obey

    ||D^j g_ell||_1<=C_j ell^(-j), j=1,2,3,
    |grad g_ell|<=C ell^(-1) g_ell.                  (RSC3)

The relative first-derivative statement is the stable-copy input
checked in ACS. The extra W^(3,1) input follows directly by splitting
the isotropic stable driving marks at one: the bounded-mark Fourier
transform and all its derivatives are rapidly decreasing, and the
large-mark compound-Poisson probability convolves its Schwartz density.
Convolution preserves each derivative L1 bound. Scaling gives (RSC3).

Fix 0<beta<min(1,sigma). Bounded Lipschitz m is beta-Holder, with a
constant C_m,beta. The actual stable maximal estimate gives, after
every deterministic-time history,

    E|m(V_(s+u))-m(V_s)| <= C_m,beta u^(beta/sigma). (RSC4)

No moment of V_s is used in this increment estimate.

Write p_i(t)=mu_t^i*g_ell, and let nu_(s,t)^i be the genuine source
cohort at s, normalized by its constant rate, with its TRUE POSTfuture
to t=s+u. As in CST2, focal cancellation bounds the postsource future
and the ordinary future relative to their ballistic centers by
C u^(1+sigma)ell^(-sigma) in joint colored L1. The source's ballistic
mark average now has the first-order Taylor expansion

    integral g_ell(y-X_s-uV_s-u w)Gamma_(V_s)(dw)
      =g_ell(y-X_s-uV_s)
       -u m(V_s).grad g_ell(y-X_s-uV_s)+R,
    ||R||_1<=C B^2 u^2 ell^(-2).                   (RSC5)

The PREhistory is the same in the source and ordinary comparison.
Compensation averages that PREhistory against the original law at s.
The incoming V_s cancels from the source displacement, exactly as in
CST. No reset of physical history is being substituted.

Replace the ballistic center in the first-order term by the ordinary
X_t. CST's focal estimate applied to grad g_ell, using its W^(2,1)
norm from (RSC3), costs at most
C B u^(2+sigma)ell^(-1-sigma). Replacing m(V_s) by m(V_t) then costs
C_m,beta u^(1+beta/sigma)ell^(-1), by (RSC4). Define the bounded-mean
observed flux

    j_m^i(t,y)=E[1_(I=i)m(V_t)g_ell(y-X_t)].

The complete expansion is consequently

    nu_(s,t)^i*g_ell-p_i(t)
       =-u div j_m^i(t)+r_(s,t)^i,

    sum_i||r_(s,t)^i||_1
      <=C_m [u^2 ell^(-2)+u^(1+sigma)ell^(-sigma)
            +u^(1+beta/sigma)ell^(-1)
            +u^(2+sigma)ell^(-1-sigma)].            (RSC6)

This holds with the actual immutable I in both comparisons. The full
original row after the source is still even, which is the evenness
needed by the focal estimate. Evenness of Gamma_v was not used.

## RSC3. Age expansion and its positive comparison population

Put P_i=n_(eta,t)^i*g_ell and

    a_eta(t)=integral_0^t eta^(-1)e^(-u/eta)u du
       =eta[1-(1+t/eta)e^(-t/eta)].

Average (RSC6) over the actual source ages and add the seeded ordinary
part. Their masses add to exactly lambda0. Then

    P_i=lambda0[p_i-a_eta(t)div j_m^i]+r_eta^i,

    sum_i||r_eta^i||_1 <=lambda0 C_m Q_eta(ell),     (RSC7)

where

    Q_eta(ell)=eta^2 ell^(-2)+eta^(1+sigma)ell^(-sigma)
       +eta^(1+beta/sigma)ell^(-1)
       +eta^(2+sigma)ell^(-1-sigma).

By (RSC3), |div j_m^i|<=C ||m||_infinity ell^(-1)p_i.
Therefore for eta<=c_m ell the comparison colored populations

    bar P_i=lambda0[p_i-a_eta div j_m^i]

are nonnegative and at least lambda0 p_i/2. This positivity is supplied
before expanding a perspective; a signed formal density is not used.

Let p=p_0+p_1, q=p_1, b=q/p, P=P_0+P_1, Q=P_1 and B=Q/P. Define

    E=int q^2/p, E_eta=int Q^2/P,
    d_eta=E_eta-lambda0 E,
    R_eta=int p(B-b)^2,
    W_m(t,ell)=2 int grad b.(j_m^1-b j_m),
    j_m=j_m^0+j_m^1.                               (RSC8)

The bounded mean makes all these added flux integrals absolutely
integrable. In particular |W_m|<=C||m||_infinity/ell. Integration by
parts is legal by bounded j_m<=||m|| p and a spatial cutoff whose
derivative tends uniformly to zero.

The derivative of the perspective q^2/p in the direction
(-div j_m,-div j_m^1) is EXACTLY W_m, with the displayed positive
sign. Its second-order remainder for bar P is bounded by
C lambda0 eta^2 ||m||^2 ell^(-2). The binary perspective is Lipschitz
in the two colored masses. Comparing actual P_i to bar P_i by (RSC7)
therefore gives

    |d_eta-lambda0 a_eta W_m|
       <=lambda0 C_m Q_eta(ell).                   (RSC9)

The posterior of bar P differs from b by at most C_m eta/ell. Since
bar P>=lambda0 p/2, the same joint L1 comparison gives

    lambda0 R_eta<=lambda0 C_m Q_eta(ell).          (RSC10)

Here eta^2 ell^(-2) already includes the direct refitting square.
All error estimates are uniform over the actual measurable full row.

## RSC4. Exact currents and all four faces

Use the SAME independent stable copy as CST/EWR, with copied horizon
tau and spatial scale ell_tau=C tau^(1+1/sigma). Source classification
depends on physical V only; it does not depend on the copy seed or
copy horizon. Hence the compatible observed balances with
D=partial_t-partial_tau retain exactly (RSC2), and CST's complete
perspective identity remains

    D E_eta=W_eta-eta^(-1)d_eta
                       -lambda0 eta^(-1)R_eta,
    D E=W.                                         (RSC11)

The genuine signed currents exist by CST4's weighted LVM argument.
Its source product uses the TRUE POSTvelocity. Bounded source marks
pay that term whether or not their mean is zero; the physical full
row used by LVM remains even. The source count has constant bounded
intensity and its required Poisson moments. The legal order is still
to remove the spatial output cutoff at each fixed eta before taking
the age limit.

On [0,T] times [tau0,H], 0<tau0<H, use w=exp[-a(t+tau)], Dw=0.
Let B_w be the four-face functional from CST5: terminal physical
time, initial physical time, lower copy horizon, and upper copy
horizon, with their stated signs. Then EXACTLY

    W_(eta,w)-lambda0 W_w
       =B_w(d_eta)+eta^(-1)int w d_eta
                        +lambda0 eta^(-1)int w R_eta. (RSC12)

Every face is retained. The initial one is zero because of the seed.
The other faces tend to zero because d_eta=O(eta) at fixed positive
copy scale. Also a_eta/eta tends to one and
int_0^T|1-a_eta/eta|dt<=2eta. Equations (RSC9)--(RSC10) therefore yield

    lim_(eta->0) lambda0^(-1)W_(eta,w)
                   =W_w+int_rectangle w W_m.        (RSC13)

This is a signed current identity on the original law, with no
changed-law likelihood or missing source/death term. The law is
conservative; an independently introduced killing would require its
true POST-age removal faces exactly as in CST7.

More quantitatively, for 0<tau0<=1 and eta<=c_m ell_(tau0), with T,H,a
fixed, integrating the explicit powers gives

 |lambda0^(-1)W_(eta,w)-W_w-int w W_m|
   <=C_m[eta tau0^(-1-2/sigma)
          +eta^sigma tau0^(-sigma)
          +eta^(beta/sigma)tau0^(-1/sigma)].         (RSC14)

The fourth term of Q_eta is absorbed using eta<=c_m ell_(tau0).
The leading lower-copy face eta ell_(tau0)^(-1), the other faces, and
the a_eta initial layer are bounded by the displayed terms. Thus
eta=tau0^M with

    M>max(1+2/sigma,1/beta)

is an explicit simultaneous fine-copy/short-age diagonal for this
FIRST-ORDER correction. It does not assert that W or W_m vanishes.

## RSC5. Completed partial reset and the uncancelled positive copy term

Choose a smooth radial cutoff chi, equal to one on B_1, zero outside
B_2, and between zero and one, and put

    m_R(v)=-chi(v/R)v,        R>=1.                 (RSC15)

Its magnitude is at most 2R and its Lipschitz constant is structural.
Use (RSC1) with a fixed bump g0. A rate
lambda_R=c lambda(2R+B0)^(-d-sigma)>0 is admissible. On |v|<=R the
TRUE postsource velocity has density g0 centered at zero. Outside
this region the source continues at the same rate, with bounded
increment mean m_R(v); for |v|>=2R it is the ordinary even bump
source. These filler births preserve the constant-rate reaction and
avoid an unrecorded rate flag.

Writing W_(chi_R V) for the bounded physical-velocity flux current,
(RSC13) becomes

    lambda_R^(-1)W_(eta,R,w)
        -> W_w-int_rectangle w W_(chi_R V).         (RSC16)

For sigma>1, bounded initial velocity and the full stable maximal tail
give E[|V_t|1_(|V_t|>R)]<=C R^(1-sigma), uniformly on the fixed horizon.
Since |grad b|<=C/ell_tau, the remaining physical flux tends to zero
on each fixed positive-copy rectangle as R tends to infinity. The
original total spatial current is physical current minus partial_tau E.
Consequently

    lim_(R->infinity) lim_(eta->0)
          lambda_R^(-1)W_(eta,R,w)
                =int_rectangle w[-partial_tau E].  (RSC17)

The right side is NONNEGATIVE: increasing the independent spatial
stable copy horizon applies an additional Markov convolution, which
decreases binary information. Thus the reset cancellation isolates
the precise positive copy term; it does not give the favorable upper
bound needed by the unrestricted proof.

At sigma<=1, the global first-velocity-moment argument just used is
unavailable. (RSC16) remains valid for every fixed R. No removal of
its physical-velocity tail is claimed from LVM's local statement
alone. Likewise no uniformity as lambda_R tends to zero is asserted
for a separately normalized profile-fidelity estimate.

## RSC6. Original-profile fidelity and the remaining gate

For the original martingale Y=M-I with terminal square error Delta,
the same pathwise source-age calculation as LAF gives

    E int_0^T T_eta |Y_t|^2dt
      <=lambda_R min(eta,T)Delta+E[N_R(T)|Y_T|^2].   (RSC18)

It uses the true source POSTvalue and future, not evenness of source
marks. Constant source rate and bounded marks preserve all its clock
and conditional Doob inputs. A source receiving trace restricted to
|V_pre|<=R now averages U over the fixed target bump g0 at the SAME
physical (t,X); the original optional-postvalue identity applies.
The complement and any actual source-count cap must still be paid
with their real flags before a classifier threshold division.

The affine source balance, first-order cancellation, quantitative
copy diagonal, and eta-uniform TIME fidelity have now been verified
together. They do not control the signed age current from above.
After physical velocity cancellation, the positive copy-information
term in (RSC17) remains. An additional receiving/activation estimate,
or a cancellation that also prices the copy dependence and all its
faces, is still required. Choosing source marks as functions of the
copy horizon would change (RSC11) and is not part of this theorem.

## Exact source ledger

- CST: `alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`.
- ACS: `alternative_audit_age_entropy_and_stable_copy_extension.md`,
  `4d432485ec57590189b82210ab8779f74d39a987`.
- LAF: `alternative_linear_age_original_profile_fidelity.md`,
  `b97bed3a45f1e921baa195ee582024fc0d9a3177`.
- EWR: `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
  `eef042befe06f2fde5a5e206bba7b154bb39a08b`.

The authoritative target is unchanged and unresolved.
