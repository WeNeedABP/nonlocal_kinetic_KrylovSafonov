# A complete mass-padded Shannon current with vanishing label noise

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **NSH31**, version 2.
Version 1 is preserved at blob `51db81ca43b2159be6b41fd84d9fe9e6b5b758a2`.
Version 2 makes the entrance-mass convention and n>=2 explicit.
The formulas and diagonal are unchanged.
Status: proposed complete entropy-current reduction and diagonal;
independent audit requested. The integrated spatial sign remains open.

Mass padding also permits the logarithmic binary entropy, whose
unbounded endpoint first variations obstruct a direct bounded-risk
argument. A small independent label-noise channel makes every fixed
stage finite. Its receiving debit grows only logarithmically in the
inverse noise floor. The padding and exponential source parameter can
then be chosen together so that the coarse gap, fine face, full stable
observer, raw spatial replacement and moving-posterior weak transport
all survive while the label noise tends to zero.

No physical bit, path, row or receiver is changed: the noisy entropy is
only a functional of the ORIGINAL immutable-bit posterior. In particular
this does not replace a weighted current by an unweighted one.

## 1. Same experiment and a finite logarithmic risk

Use the complete original CPB/NFC experiment of EMB31 v1
`fccaa59496b2f27bb6c799f25835a34772820041`, with full stable observer
FSO31 v3 `886f185b8dce8a461e410146edb7e2fae466f03c`. The exact retained
surplus is NPS31 v2 `87b9882d9ab2856a3018073cb36517b88e208382`.
The raw decoder and weak-test inputs are RSD31 v2
`7b16e55cb77dec90364c72eb79e4cc06d76b359c` and RWT31 v3
`6e7ac0164355263ec1f7467ffa4e264466315ad6`.

Write `h=exp(-theta F/alpha)`, `q_0<=q<=q_1`, and

    P_i=K_r*(h mu_i) in the original free chart,
    P=P_0+P_1,       u=P_1/P,       M=integral P.

All actual rows remain at their original senders. For `0<delta<=1/4`
put

    z_delta(u)=delta+(1-2delta)u,
    H(z)=-z log z-(1-z)log(1-z),
    Psi_delta(u)=H(z_delta(u)),     L_delta=log(1/delta).

Define the concave homogeneous risk and its mass-padded version by

    E_delta=integral P Psi_delta(u),
    E_(A,delta)=A M+E_delta.                              (NSH1)

Let p=(1-u,u), p_delta=(1-z_delta,z_delta), and let Q_delta be the
binary channel that flips a label with probability delta. The first
variations with respect to the ORIGINAL populations are exactly

    beta_i^delta(u)=Psi_delta(u)+(i-u)Psi_delta'(u)
                 =sum_j Q_delta(i,j)[-log(p_delta,j)],
    0<=beta_i^delta<=L_delta.                            (NSH2)

Thus no fictitious noisy tag is assigned the original native source
budget. These are simply the derivatives of NSH1 as a function of P_i.
For each positive delta they and all required derivatives are bounded.

The original first variations are padded by

    b_i=A+beta_i^delta,
    B_i(z)=integral K_r(y-Xi_rz)b_i(u(y))dy.               (NSH3)

## 2. Exact physical entropy square and covariance

For a physical mark write `u'=u(y+D_rw)`, and define as before

    N_i^w=K_r*(q_w h mu_i),       N=N_0+N_1,
    W^w=N_1-uN=P Cov(I,q_w |Y=y).

The positive scalar Bregman quantity is

    d_delta(u,u')
      =Psi_delta(u')-Psi_delta(u)+(u-u')Psi_delta'(u')
      =KL(Ber(z_delta(u)) || Ber(z_delta(u'))).           (NSH4)

The affine label-noise map is why this is exactly a Bernoulli relative
entropy, with the orientation shown. Direct expansion gives the full
physical current

    J_(q,delta)=D_(q,delta)+X_(q,delta),
    D_(q,delta)=integral integral N^w d_delta(u,u')dy nu(dw)>=0,
    X_(q,delta)=integral integral W^w
                      [Psi_delta'(u')-Psi_delta'(u)]dy nu(dw).
                                                               (NSH5)

Evenness gives the equivalent paired convention

    X_(q,delta)=(1/2)integral integral
                        W^w delta_w^2[Psi_delta'(u)]dy nu(dw).
                                                               (NSH6)

At fixed positive delta and age all quantities are finite. Indeed
`d_delta<=C delta^(-1)|u-u'|^2`, and FSO bounds the corresponding
weighted Brier square. Its relative derivatives also give

    |delta_w^2[Psi_delta'(u)]|
        <=C delta^(-2) min(1,|w|^2 r^(-2/sigma)),        (NSH7)

where enlarging C covers the bounded large-mark values. Hence the
paired covariance is absolutely integrable on the FULL mark set.

For the independent full stable observer choose `0<a<=q_0/8` as in
FSO. Its exact shape loss is

    D_(copy,delta)=integral integral a P d_delta(u,u')
                                      <=D_(q,delta)/8.  (NSH8)

The positive mass part of NSH1 has no frozen physical or copy current.

## 3. A logarithmic, not inverse-noise, receiving debit

For `e^(-L)<=s<=e^L`, the elementary inequality

    (log s)^2<=8e(1+L)[s-1-log s]                       (NSH9)

follows by writing x=log s. For x>=0 use `e^x-1-x>=x^2/2`;
on [-1,0] use its uniform quadratic lower bound; for x<=-2 use
`e^x-1-x>=|x|/2`; the remaining compact interval has a fixed bound.

Apply Jensen in the two-point channel Q_delta to NSH2. With original
weights p_i, it gives

    sum_i p_i[beta_i^delta(u')-beta_i^delta(u)]^2
       <=sum_j p_delta,j [log(p_delta,j'/p_delta,j)]^2
       <=8e(1+L_delta) d_delta(u,u').                   (NSH10)

The final equality in the entropy calculation uses
`sum_j p_delta,j Phi(p_delta,j'/p_delta,j)=KL(p_delta||p_delta')`.
Both likelihood ratios lie in `[e^(-L_delta),e^(L_delta)]`.

Now set tau=1/2. For one actual receiving ratio s=h'/h, the exact
source/cross formula from EMB/NPS is

    tau B Phi(s)+(s-1)(B'-B)
      =-D_tau(B,B')+the exact nonnegative scalar remainder,

    D_tau(B,B')=KL(tau B || tau B+B'-B).                 (NSH11)

The same joint-convexity output Jensen step remains valid. At an output
`|b_i'-b_i|<=L_delta`. If A>=4L_delta, both positive arguments in
NSH11 are at least A/4, and therefore

    D_tau(b_i,b_i')<=2[beta_i^delta(u')-beta_i^delta(u)]^2/A.

Since `q_0 P_i<=N_i<=q_1 P_i`, NSH10 proves

    sum_i N_i D_tau(b_i,b_i')
       <=[16e(q_1/q_0)(1+L_delta)/A] N d_delta(u,u').    (NSH12)

Choose, once for each delta,

               A=128e(q_1/q_0)(1+L_delta).             (NSH13)

Then the output debit is at most one eighth of the FULL physical
entropy production. This is the key endpoint estimate: A grows only
like log(1/delta), although the pointwise entropy Hessian grows like
1/delta. An inverse-noise padding would not give this conclusion.

## 4. The complete current on the original native law

Define, with the complete positive source convention of RWT,

    S_(N,delta)=c(theta/alpha) sum_i integral h B_i N_native dmu_i,
    S_(Phi,delta)=sum_i integral h B_i integral q Phi(h'/h)nu dmu_i.

Let P_delta be the exact nonnegative NPS receiving/output remainder
for the positive slots b_i in NSH3. Its formula is still

    R_delta(z,i,w)
      =integral K_r(y-Xi_rz) tau b_i(y)
          Phi( s [tau b_i(y)+b_i(y+D_rw)-b_i(y)]/[tau b_i(y)] )dy,
    P_delta=sum_i integral h q R_delta dmu_i nu(dw).      (NSH14)

All slots are positive by A>=4L_delta. The single actual s is shared
by every output and horizon, as before. Any joint-horizon KL is a
decomposition of this same remainder, not an additional copy.

After paying NSH8 and NSH12, the exact complete parent ledger yields

    dE_(A,delta) >= [ X_(q,delta)+(1/2)D_(q,delta)
                     +S_(N,delta)+(1/2)S_(Phi,delta)+P_delta ]dt
                      -dR_(box,A,delta).               (NSH15)

There is actually a further one-quarter physical square available
before the displayed weakening. Positive singular source pieces are
retained, or can be dropped only in their favorable direction. There
is no cap, branch sink, changed law, or entropy-clock stop in NSH15.
The literal receiver removal secant is at most `(A+L_delta)` times
the true removed h mass. At fixed alpha,delta this pays the original
box exactly as in EMB. A genuine RSD velocity stop costs additionally
`C(A+L_delta)M^(-sigma)` once.

The positive source pieces also have the useful upper bound

    integral[S_(N,delta)+S_(Phi,delta)]dt
                            <=C(A+L_delta)theta+o_j(1), (NSH16)

with harmless structural constants, by the full h-source budget.
This upper bound is used only to describe a diagonal, not to spend
the source twice in NSH15.

## 5. Coarse and fine faces with the true mass offset

Here `m_*` is the actual unweighted live entrance mass at RWT's
selected good base on the fixed stopped experiment. If one instead
uses the mass before that stop or base, include its already paid
`O((A+L_delta)M^(-sigma))` removal error on the coarse face.

At a fixed positive coarse age the bare Brier overlap is at least
e_0>0 on the original compact core. The noisy binary entropy is at
least the original binary entropy, and that is bounded below by a
fixed positive multiple of the Brier risk. Removing the small initial
h deficiency changes NSH1 by at most `(A+L_delta)` times that mass.
Consequently

    E_(A,delta)(coarse)
          >=A m_*+e_0-C(A+L_delta)theta+o_j(1).          (NSH17)

Use the fixed tight-core convention when a larger fixed velocity stop
is introduced; e_0 need not shrink with that larger cutoff.

At the fine face, binary conditional entropy and Cauchy give

    H(z_delta(u))<=H(u)+H(delta),
    integral P H(u)<=C sqrt(M integral P u(1-u)).

The first inequality is the entropy bound for the fixed binary noise
channel; the second follows from `H(u)<=C sqrt(u(1-u))`.
FSO's FULL stable fine-face estimate therefore gives

    E_delta(fine)
       <=C sqrt(alpha+alpha^(theta K/16)+alpha^(beta K/2))
                              +m_*H(delta)+o_j(1),       (NSH18)

for every fixed `0<beta<sigma`, at `r_f=alpha^(sigma K)`, K>0.
The total fine energy is at most `A m_*` plus NSH18. The diverging
mass offset is retained on BOTH faces and is not declared to vanish.

## 6. The same raw spatial decoder and signed material tests

For RSD's one raw decoder g, replace I by g(t,X) only in the
covariance factor W of NSH6. The predictor u remains the original
immutable-bit posterior. NSH7 and the full paired convention give

    |X_(I,delta)-X_(g,delta)|
       <=C delta^(-2) r^(-1) integral P E(|I-g||Y)dy.

Thus on the actual fixed-M stopped experiment,

    |X_(I,delta)-X_(g,delta)|
       <=epsilon_alpha S_(N,delta)
                       +C_M delta^(-2)alpha/r+o_j(1)/r,
    epsilon_alpha=C_M delta^(-2)alpha/(A theta r_f).      (NSH19)

The alternative integrated error is
`C_M delta^(-2)[alpha/r_f+alpha log(1/r_f)]`.
Both vanish at fixed delta,theta,M when sigma K<1, and in the
diagonal below. Every physical mark is retained. The same small
true exit face is paid once.

At each fixed delta the first variations NSH2 are admissible C^1
tests in RWT. Their values are bounded by L_delta and derivatives
by C/delta. Therefore RWT also pays signed Tg against their actual
moving immutable-posterior backprojections, with these explicit
finite test constants. This is not an absolute material estimate.
The diagonal below chooses theta and the removal cutoffs AFTER
these test constants, so a hidden theta/delta loss is not ignored.

For possible sharper use one has the exact weighted derivative bound

    sum_i p_i |(beta_i^delta)'(u)|
        =2u(1-u)(-Psi_delta''(u))<=2.                    (NSH20)

The elementary inequality behind it is
`z_delta(1-z_delta)>=(1-2delta)^2 u(1-u)`.
We do not need to rely on an unproved atomwise version of NSH20:
RWT with the finite ordinary test constants already suffices.

## 7. A safe single diagonal, including growing padding and exits

Here is a parameter choice that uses only the proved fixed-parameter
constants and makes no unstated uniformity assumption about growing
source compacts. Fix K>0 with `sigma K B_0<1`, where
`B_0=2d+2d/sigma+2sigma+3` is RWT's exponent. For integers n>=2 let

    delta_n=exp(-n),   A_n as in NSH13,   theta_n=exp(-3n).

The source/error constants proportional to the entropy-test value
and Lipschitz bounds times theta_n tend to zero, as does
`(A_n+L_delta_n)theta_n`. At step n choose finite M_n large enough
to pay ALL actual fixed-exit terms in NSH15 and RWT by 1/n; these
terms have coefficients depending on the just fixed output tests,
but not growing source-error constants. Then choose a finite output
cutoff R_n larger than the fixed source compact and large enough to
pay RWT's genuine output tails by 1/n. These are analytical cutoffs;
R_n introduces no physical exit.

After these choices, select alpha_n>0 sufficiently small that every
fixed-parameter vanishing error in RSD, RWT and NSH18--19 is below
1/n, and in addition

    theta_n log(1/alpha_n)>=n,
    alpha_n<alpha_(n-1)/2.

Such a choice is possible: all relevant source replacement factors
are fixed constants times positive powers of alpha (and logarithms),
while the fine exponential has positive fixed exponent theta_n K/16.
One can strengthen the first inequality as needed to make NSH18
less than 1/n. At each n take the original classical limit FIRST
with these parameters fixed. A piecewise constant parameter choice
on successively smaller alpha intervals gives the same diagonal if
desired. The original fixed structural tuple never changes.

Along it, the total source, actual extra exit, weak material test,
fine entropy and raw covariance replacement errors all vanish.
The coarse-to-fine gap stays bounded below by a positive constant.
The exact current and its posterior remain h-weighted throughout.

In particular a sufficient unresolved condition is the same actual
horizon-integrated lower bound for

    X_(g,delta_n)+(1/2)D_(q,delta_n)
       +(1-o(1))S_(N,delta_n)+(1/2)S_(Phi,delta_n)+P_delta_n,
                                                               (NSH21)

bounded below by -o(1), with the stated good base, full actual time
domain and true faces. NSH16 shows that the explicitly named source
pieces have vanishing total mass on this diagonal, but their local
absorption in NSH19 is still legitimate and is not duplicated.

## 8. What this gains and what remains open

This supplies a logarithmic entropy alternative to EMB's Brier risk,
with an exact likelihood-square-to-KL estimate and a complete native
parameter choice. It avoids the endpoint penalty of using an
unbounded log loss without padding. Its stronger rare-posterior
curvature may be useful in a future history estimate.

It does NOT prove NSH21. NGC's negative frozen-current mechanism is
compatible with this reduction: one-time algebra alone cannot force
the necessary sign. Nor may h be deleted from a current merely
because its total variation deficit tends to zero; an unpriced 1/r
age weight could amplify that difference. Actual time history and
the original receiving evolution remain the missing ingredients.
