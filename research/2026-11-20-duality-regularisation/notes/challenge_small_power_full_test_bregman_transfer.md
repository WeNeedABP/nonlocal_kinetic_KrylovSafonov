# The small-power cap diagonal pays the full posterior test with a strict Bregman margin

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **PFT34**.
Status: exact same-channel height/test inequality and its uniform native
parameter consequence. Independent audit requested. No changed physical
parent, observer covariance, mark rate or bridge posterior is identified.

## 1. The exact previously verified height inequality

Use HBT34, `challenge_height_bregman_interpolated_test_transfer.md`,
exact **ac689516dd45eeec3d54fef49c1499d058e94a05**, independently
reviewed in `duality_audit_height_bregman_interpolated_test_transfer.md`,
exact **530c5ec3582b1839b594c2c0e3571193749c10a2**.
Its SAME incoming parent and SAME positive observation kernel act on
two pairs of heights u_i,m_i. Let

    F(u)=u^(-p),
    a_i=K(F(u_i)mu), b_i=K(F(m_i)mu),
    e=sqrt(a0 a1), T_i(a)=e/(2a_i),
    D_full(y)=sum_i a_i(y)T_i(b;y)-e(y)>=0.

Let B(y) be the full observed-height Bregman density, using the actual
pre-height first variation. With

    beta_i=b_i/a_i,
    x=(1/2)log(beta_1/beta_0),

HBT's exact posterior Jensen/minimization argument gives

    D_full/e=cosh x-1,
    B/e>=(p+1)[cosh(x/p)^(p/(p+1))-1].              (PFT1)

This lower bound is pointwise in the output. It is the FULL height
Bregman B, not the larger scalar linear birth B+D_pop. At fixed
positive p and unbounded height range, HBT correctly shows that
D_full/B can be arbitrarily large.

Now impose the actual common cap

    1<=u_i,m_i<=U<infinity.                          (PFT2)

Then each beta_i lies in [U^(-p),U^p], so

    |x|<=X:=p log U.                                (PFT3)

## 2. A uniform lower ratio tending to two

For 0<p<=1/8 define

    A_*=1-exp(-1/4),
    delta_(p,U)=[p/(p+1)](p log U+log 2),
    epsilon_(p,U)=delta_(p,U)/A_*.                  (PFT4)

Whenever epsilon_(p,U)<1,

    B(y)>=2[1-epsilon_(p,U)]D_full(y).              (PFT5)

Thus the full posterior-test gap costs strictly less than the whole
height Bregman whenever epsilon<1/2, and its asymptotic cost is 1/2
when p+p^2 log U tends to zero.

### Proof for small |x|

For t>=0,

    log cosh t>=t^2/[2(1+t)].                        (PFT6)

One direct proof differentiates: tanh t>=t/(1+t), by exp(2t)>=1+2t,
and t(2+t)/(2(1+t)^2)<=t/(1+t). Both sides vanish at zero.

Using exp z-1>=z in PFT1 and then PFT6 gives

    B/e>=p log cosh(|x|/p)>=x^2/[2(p+|x|)].

Also cosh x-1<=x^2 cosh x/2, by its integral Taylor formula. Therefore
for 0<|x|<=1/4,

    B/D_full >=1/[(p+|x|)cosh x]
                 >=8/[3cosh(1/4)]>2.               (PFT7)

The case x=0 has D_full=0 and requires no division.

### Proof for |x|>=1/4

By cosh t>=exp(|t|)/2 and PFT3,

    cosh(x/p)^(p/(p+1))
       >=exp(|x|) exp[-p(|x|+log 2)/(p+1)]
       >=[1-delta_(p,U)]exp(|x|).

Because delta<A_* and |x|>=1/4, the last expression minus one is
positive. Dropping the factor p+1 only lowers PFT1. Moreover

    exp(|x|)-1-delta exp(|x|)
       >=[1-delta/A_*][exp(|x|)-1]
       >=2[1-epsilon_(p,U)](cosh x-1).              (PFT8)

This proves PFT5 in the complementary range and completes the proof.

## 3. The native cap/power diagonal and a single-mark consequence

CTA34's diagonal, exact
**c227ee4f95191ee9ab0514d42d3965c90ec975fb**, uses

    p_alpha=[log(1/alpha)]^(-beta),
    U_alpha=1+tau alpha^(-K),
    1/2<beta<1, K>1, tau>0 fixed.

It has p_alpha+p_alpha^2 log U_alpha tending to zero, hence
epsilon_(p_alpha,U_alpha) tends to zero. Integrating PFT5 gives

    int D_full <=[1/2+o(1)] int B,                  (PFT9)

uniformly over all height pairs in that cap and all common priors/
positive observation channels. For example epsilon<=1/4 gives the
concrete bound int D_full<=2 int B/3.

HBT also proves that an arbitrary positive dual pair S_0S_1=1/4 at
ONE common Gaussian mark has source-subtracted pairing bounded below
by -(p+1) times its full pre-population test gap. For the choice
S=T(b), PFT5 therefore bounds that negative pairing by

    -[(p+1)/(2(1-epsilon_(p,U)))] int B.             (PFT10)

Its coefficient tends to 1/2 on the same diagonal. This is a
potentially useful STRICT allocation from one matched finite
height Bregman to a full test change, where the old fixed-p
unbounded-cap counterdiagnostic would forbid a uniform estimate.

This does not multiply a Bregman reserve by a second independent
infinite mark rate. Any use of PFT10 must match the source B and the
test change on their original single mark, finite band or already
proved common carrier. In particular it does not by itself transfer
NWR's Q-dependent operational posterior through the row-specific
scale resolvent.

## 4. Exact remaining scope

PFT concerns a height change on the SAME kernel and parent. Changing
the observation center, adding/removing a mirror covariance, changing
the incoming physical law, or moving from a base test to an interior
arithmetic bridge introduces other terms. The result does not assert
those terms vanish. It also does not claim Hellinger convexity for
arbitrary separately tagged populations.

The new statement is that the current legal small-power cap diagonal
turns the full height Bregman into a strict payment for the full
same-channel test gap. The larger linear scalar birth from LBT34
remains a different reserve; it has not been silently added here.
