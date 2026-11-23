# Bounded-posterior joint-sum fields dominate a passive current

Date: 22 November 2026. Author: /root.
Identifier: **BPA35**.
Status: proved finite-mark comparison and complete unsubtracted entropy
clock; independent audit requested. The baseline-relative clock is open.

## 1. Exact actual fields, source, and scope

Use the actual DCC/PGC law of mass M, its one increment-even row
a<=q(z,w)<=b, and caps 0<=f_i<=H, max(f_0,f_1)=H.
Fix B>0, beta=B/H, ell=exp(-B), and p>0 below the explicit bound
in section 2. For any common positive Gaussian observation K_Gamma set

    g_i=exp(-beta f_i),  a_i=K_Gamma(g_i mu),  P=a_0+a_1,
    r=a_0/P,  f(r)=r^p+(1-r)^p,
    N=int P f(r),
    T_0=f+(1-r)f'=(1-p)f+p r^(p-1),
    T_1=f-r f'=(1-p)f+p(1-r)^(p-1).                (B1)

Here a_i are observed densities; a without an index is the row
lower bound. All observed sender arrays remain literal:

    n_i(y,w)=K_Gamma(q(.,w)g_i mu)(y),
    a a_i<=n_i<=b a_i.                             (B2)

The complete JSC35 source is
contact_joint_sum_exponential_euler_reserve_and_paid_baseline.md,
exact **e931d184520bf4403fc4a43a425889f346d9c717**, audited at
**ebb342912e46a2cb945984697b87e59294eb8a16**. Its total Euler
normalization is two at p=0. The complete JBE35 source is
contact_joint_binary_exponential_logarithmic_current.md, exact
**30d2799680f03152ed2e4ea2b9322a5badb4cf4b**. Its sections 2--3
give, for these positive TOTAL tests, the exact exponential source
completion and Gaussian logarithmic Jensen comparison. Thus the original
physical field current, with every field reaction and receiving mark
retained, is bounded from below by

    J_log=(1/2)int nu(dw)int sum_i n_i(y,w)T_i(r(y))
                      Delta_(Lw)^2 log T_i(r(y)) dy,             (B3)

minus the scalar source beta C N. The paired-height reserve is
nonnegative and can be retained. The covariance-copy derivative is
separate at this point. No field is assumed passive.

The point of beta=B/H is the ACTUAL posterior bound

    epsilon<=r(y)<=1-epsilon,
    epsilon=ell/(1+ell)>0.                         (B4)

Indeed ell*g_1<=g_0<=ell^(-1)*g_1 pointwise, and the same positive
Gaussian observation preserves these inequalities. B is fixed throughout.

## 2. A finite oriented comparison, with explicit constants

For any r,r' in [epsilon,1-epsilon] define

    D_f(r,r')=sum_i pi_i(r)[T_i(r')-T_i(r)]
             =f(r')+f'(r')(r-r')-f(r),
    pi_0(r)=r, pi_1(r)=1-r.                        (B5)

Concavity gives D_f>=0. For p<=1/4,

    -f''(r)=p(1-p)[r^(p-2)+(1-r)^(p-2)]>=3p/2,
    D_f(r,r')>=3p|r-r'|^2/4.                       (B6)

For p<=epsilon, the total tests satisfy

    1<=T_i<=3,
    |f''|<=2p epsilon^(-2),
    |(log T_i)'|<=2p epsilon^(-2)=L p,
    L=2 epsilon^(-2).                             (B7)

The first lower bound follows from f>=1 and r^(p-1)>=1 (or its
complement); the upper bound uses f<=2 and p/epsilon<=1.
The derivative formulas are T_0'=(1-r)f'' and T_1'=-r f''.

Put z_i=log[T_i(r')/T_i(r)]. If p<=epsilon^2/2, then
|z_i|<=Lp|r-r'|<=1. The elementary Taylor bound
exp(z)-1-z<=(e/2)z^2, valid for |z|<=1, gives

    sum_i n_i T_i [exp(z_i)-1-z_i]
       <=(3e/2)b L^2 p^2 P |r-r'|^2
       =6e b epsilon^(-4)p^2 P |r-r'|^2.           (B8)

Choose the sufficient structural range

             0<p<=p_*:=a epsilon^4/(32 e b).       (B9)

Since epsilon<=1/2 and a<=b, this implies all the auxiliary
bounds p<=1/4, p<=epsilon, p<=epsilon^2/2. Combining B6 and B8,

    sum_i n_i T_i [exp(z_i)-1-z_i]
                      <=(a/4)P D_f(r,r').         (B10)

The passive oriented current at the SAME weighted priors and row q is

    I_q=sum_i n_i[T_i(r')-T_i(r)].

Its exact difference from the logarithmically completed current is
the left side of B10. A constant source-row floor c has exact
observed array c a_i, hence exact oriented current c P D_f. Therefore

    sum_i n_i T_i log[T_i(r')/T_i(r)]
          >= I_(q-a/4) >= I_(q-a/2).               (B11)

The last inequality follows because their difference is the
NONNEGATIVE constant-floor current (a/4)P D_f. This is valid for
every oriented mark at every observation point. No receiver symmetry,
conditional-row equality, small contrast, infinitesimal-mark limit, or
identification of local Fisher coefficients is used.

Adding the two orientations and integrating the original full stable
measure gives the main comparison

    (N')_physical >= J_passive(q-a/2; g_0 mu,g_1 mu)
                                                -beta C N.     (B12)

The right-hand current is an instantaneous functional of the actual
weighted priors. It does NOT assert that those priors solve passive
forward equations. Their reactions have already been paid in B3.

## 3. Full-mark meaning and bounded tests

First prove B11 on finite symmetric annuli. The original row remains
even after subtracting the constant a/2 and lies in [a/2,b].
The tests T_i are bounded above and below; their Gaussian
backprojections are bounded with bounded derivatives at every fixed
positive covariance. Thus the passive paired current has an ordinary
full-stable weak pairing, bounded by a multiple of
min(||Gamma^(-1/2)Lw||^2,1) after source integration.

The nonnegative constant-floor Bregman in B10 is integrable: its
paired spatial integral equals the constant-floor passive current,
and the same bounded-backprojection argument applies. The exponential
logarithmic-completion error is dominated by this integrable quantity.
Consequently the annular comparisons pass to the full stable marks.
The nonnegative Jensen and field-completion remainders can be retained
or passed by Fatou. No infinite incoming and outgoing rates are
subtracted separately. All original large receivers are present.

## 4. A complete unsubtracted Gaussian clock now follows

IBC35, complete source
communication_independent_base_three_slot_gaussian_clock.md, exact
**31418d02df319ece6ac9cfbb29cd2e6f5697a258**, supplies its algebraic
current estimate I20 for arbitrary positive Gaussian priors. Apply it
to each summand P^(1-p)a_i^p in N by taking its three slots as
(P,a_i,P) with weights (1-2p,p,p). The common base slot and
duplicated slot use their literal summed sender arrays. The current
and covariance-copy terms sum to the TOTAL tests B1. The domination
condition used only for IBC's weak-test regularization is unnecessary
here because B4 already makes every relevant first variation bounded.

By B12 the original completed field current therefore controls the
same passive Fisher reserve and O(p) rough-current loss. Choose the
IBC kinetic covariance with its structural amplitude for row interval
[a/2,b]. Its covariance derivative is paid by that reserve exactly
as in IBC I20--I24. For the resulting actual field entropy,

    dN/dt >=-[p Gamma_*/(T-t)+beta C]N.             (B13)

The constants depend only on d,sigma,a,b,B, and the chosen Gaussian
amplitude; they are independent of H and the native classical stage.
In fact the passive Gaussian constants need no B-dependence; B enters
the admissible p_* and the bounded-test justification.

There is also a revealed-future covariance version. Split another a/4
constant floor from the passive comparison row in B12, apply the finite
Gaussian-convolution concavity argument RFC35, exact
**524d3a50674e1c80bc045485cf6184657991ed2b**, and use the capped future
covariance CFC35, exact **9b4d41fb047eb8281481c3d0de39505b6f4ad87a**.
The functional N is concave and homogeneous in its two weighted
priors and nondecreasing in covariance. The independent Poisson
association and inverse-covariance bound apply unchanged; the remaining
passive rough bound follows termwise from IBC. Thus

    d Nbar_T/dt >=-[p Gamma_A/(T-t)+beta C]Nbar_T.  (B14)

Only the instantaneous comparison B12 is used; no false passive
evolution assumption about g_i mu occurs. The source beta C N
averages to beta C Nbar. Closed terminal-time bands and the inverse
covariance moments justify the same limiting order as RFC/CFC.

## 5. The exact unresolved baseline obligation

The true fine baseline is the positive quantity

    U_p(t)=int H_p(g_0,g_1)dmu,
    H_p(x,y)=(x+y)^(1-p)(x^p+y^p),
    Z=N-U_p>=0.                                   (B15)

JSC proves that its adverse positive variation is paid by
epsilon_0+beta C H_p(1,ell)MT, with native epsilon_0 tending to
zero and beta=B/H. At fixed p,B the Jensen gap has zero fine face.
However B13--14 are relative to N, not to Z. Literal subtraction yields
the additional baseline term

    -(p Gamma_*/(T-t)+beta C)U_p dt,                (B16)

as well as the true calendar derivative dU_p. The latter is paid;
the singular part of B16 is NOT paid by that variation estimate.
Terminal averaging does not integrate 1/(T-t). TAC35 requires a
genuine relative Z clock with exponent below one and does not supply
it. Thus this note closes the field-to-passive comparison for this
bounded-posterior UNSUBTRACTED joint sum only.

Letting beta H grow like 1/p to suppress the baseline would make
epsilon exponentially small in 1/p and violates B9 for small p.
No such incompatible limit is taken. No new unrestricted Holder
estimate or counterexample to the authoritative target is claimed.

## 6. Execution provenance

This version was preserved through the GitHub blob API during the
observed 22 November execution-environment outage. A preceding local
apply_patch call had not returned when the environment became
unavailable. This remote version is the authoritative frozen BPA35
source; no claim of a matching local saved hash is made.
