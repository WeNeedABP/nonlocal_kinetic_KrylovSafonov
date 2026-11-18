# Log-fast observations, higher stopped curvature moments, and exact inward-clock envelopes

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **FLG30**, version 2.
Status: proposed complete auxiliary estimates; independent audit requested.
The signed dynamic payment of auxiliary dilation remains UNPROVED.

Fixed research window: 2026-11-18 14:15:50--22:15:50 UTC.
This source is preserved directly through GitHub while the execution
filesystem is unavailable. It does not change the authoritative target.

## 1. Inputs and one actual stopped law

Use the SAME classical folded CPB/RHI row, immutable original bit I,
first-own-gray stop, and true box stop as FGH30/FKG30. No row depends on an
output, prospective horizon, optimizing decision, or copy observation.
All approximation limits below are taken at fixed alpha and all fixed
alpha-dependent parameters before alpha tends to zero.

Write H=min(W,1-W), O=(-H)_+=dist(W,[0,1]). On the actual live bands,

    I=0 => W<g,       I=1 => W>1-g,
    g=2(delta+eta),   g+delta+eta<1/2.

Consequently the original live hinge distances at a decision
a in [-eta,delta+eta] are

    x0=(a-H)_+,       x1=(delta-a-H)_+.
    Ai=xi/delta,      ell_i=2^(q-1) Ai^q,
    ui=2^(q-1) Ai^(q-1).                              (FLG1)

All receiving values at the true stop remain actual values. The original
two-sided interval loss and these folded own-color extensions agree on
live states but need not agree at an opposite endpoint overshoot. Such
receivers are explicitly paid below; they are never silently identified.

The stopped folded semimartingale is

    H_t=H_0+M_t-K_t+E_t,
    K_0=0, K continuous increasing,
    0<=dE_t<=1_(t<=S)(h_j+C alpha²)dt,                (FLG2)

where S is the one original own-gray/true-box stop. CPB/RHI retain the full
actual native curvature in K. In particular

    dK_t >=c_lambda 1_(t<=S) A_W(t,Z_(t-))dt.

The stronger RHI folded-mark reserve may also be kept. On a fixed strip,

    limsup_j E K_T<=C alpha,
    limsup_j E O_*^k <=(C_beta alpha k)^k
                      when k alpha<=beta/2,           (FLG3)

where 0<beta<min(1,sigma) is fixed and O_* uses the actual true box
overshoot. Every later occurrence of a high raw moment uses FLG3, not an
exponential moment of O_*/alpha.

## 2. A kernel with a logarithmic stretched-exponential tail

Fix 1<b<2 and n=2d. Define the normalized smooth positive density

    g_b(z)=C_b exp[-(log(e+|z|²))^b],     z in R^n.    (FLG4)

It has every finite polynomial moment. Its first and second logarithmic
derivatives are bounded. For a structural constant C_b and all centers z,

    |log g_b(z+h)-log g_b(z)|
            <=C_b [1+log(1+|h|)]^b,     |h|>=1.      (FLG5)

Here and below structural constants may depend on the fixed b.

Proof of the uniform-center bound: put phi(R)=(log(e+R²))^b. For
|z|<=2|h| both radii are at most 3|h|, so the absolute difference is at
most C[1+log(1+|h|)]^b. If |z|>2|h|, the segment radii are comparable to
|z| and

    |grad phi(z)|<=C (1+log(1+|z|))^(b-1)/(1+|z|).

The mean-value bound is at most the right side of FLG5: for sufficiently
large radii the displayed logarithmic factor divided by the radius is
decreasing, and the remaining bounded range is absorbed in C. The same
explicit derivatives prove the bounded logarithmic Hessian.

Use the compatible kinetic Gramian from FKG30,

    D_r=(r I_d,I_d)^T,
    Gamma_r=int_0^r s^(2/sigma-1)D_sD_s^T ds,
    Gamma'_r=r^(2/sigma-1)D_rD_r^T.                   (FLG6)

Thus Gamma_r=S_r Gamma_1 S_r, det(Gamma_r)^(1/2)=C r^Q,
Q=d(1+2/sigma), and B_r=r^(1/sigma)Gamma_r^(-1/2)D_r obeys

    B_r^T B_r=(2+4/sigma)I_d.

There are two legal mixtures:

    scaled: G_r(Y)=det(Gamma_r)^(-1/2)
                     [g_b(z)+epsilon j(z)]/(1+epsilon),
                     z=Gamma_r^(-1/2)Y;

    fixed heavy: G_r(Y)=[g_(b,Gamma_r)(Y)
                          +epsilon j_fixed(Y)]/(1+epsilon), (FLG7)

where j and j_fixed are fixed normalized Student densities, of power
m>n/2. Both observations use the same actual future free center
Xi_t=(X_t+rV_t,V_t), r=T-t.

For the fixed-heavy variant, the polynomial component has no auxiliary
age derivative. This is useful but does not settle the fast derivative.
The exact fast logarithmic derivative is

    r partial_r log g_(b,Gamma_r)
       =-Q+b [log(e+|z|²)]^(b-1)
                           |B_r^T z|²/(e+|z|²).      (FLG8)

In particular its positive score grows only like (log(2+|z|))^(b-1).
The scaled Student derivative is bounded by a structural constant/r.

## 3. A substantially enlarged legal parameter schedule

Set

    L=log(1/alpha),
    q=max(3,ceil(log L)),
    D=q^a,
    A=qD,
    delta=delta0 alpha A,
    eta=C_M alpha A,                                 (FLG9)

where delta0>0 and a>0 are fixed. The phase localization parameter M
is also fixed before alpha tends to zero. The two conditions required
later are

    a(b-1)<1,
    and, when an m-th KKT test is used, a>2m-1.        (FLG10)

These are compatible: choose any fixed finite m, then a>2m-1, then
b>1 sufficiently close to one.

Fix K>delta0+1, and put

    r_f=exp(-sigma K A),
    epsilon_mix=exp(-B_mix A),
    epsilon_pad=exp(-B_pad A).                       (FLG11)

All K,B_mix,B_pad,M are fixed structural choices. Since A is a fixed
power of log L, A=o(L). Also

    q alpha/delta=1/(delta0 D) ->0,
    q alpha->0.

The constants in estimates may depend on these fixed choices. In the
full-mark estimate below the final clock constant is independent of
q,D,M,K,B_mix,B_pad once alpha is sufficiently small. Its threshold may
depend on all those fixed choices.

## 4. Uniform full-mark Fenchel bound for the enlarged schedule

For either mixture in FLG7 and any actual increment-even row c(w) in a
fixed interval [c_-,c_+], the FNH30 powered-receiver clock satisfies

    (q-1) L_c(G_r^(-1/(q-1)))/G_r^(-1/(q-1))
                     <=C_* c_+/r,    r_f<=r<=1.      (FLG12)

The constant C_* depends on d,sigma,b, the fixed Student density and
Gamma_1, but not on q,D or the schedule constants above. This assertion
is asymptotic along FLG9--11 with a(b-1)<1.

Here is a direct uniform proof, including the large marks. Write
theta=1/(q-1), h=r^(-1/sigma)w. A real physical mark translates the fast
coordinate by B_r h; its structural matrix norm is fixed. Let l_+(z,h)
be the positive part of log(G_r(Y)/G_r(Y+D_rw)). The mixtures satisfy

    l_+<=C [1+log(1+|h|)]^b,
    l_+<=C A+M_s log(1+|h|),                         (FLG13)

with M_s fixed. In the scaled case the second constant CA contains
log(1/epsilon_mix). In the fixed-heavy case it additionally contains
Q log(1/r)<=sigma K Q A.

For the latter assertion, use ||Gamma_r^(1/2)||<=C on r<=1 and the
superpolynomial decay of g_b to obtain

    g_(b,Gamma_r)(Y)<=C det(Gamma_r)^(-1/2)j_fixed(Y).

The lower mixture bound epsilon_mix j_fixed(Y+D_rw) and the polynomial
shift ratio of j_fixed prove the second inequality of FLG13. The first
follows by taking the maximum of the logarithmic shift bounds of the
two components. Bounded first and second log derivatives are uniform
in r in normalized fast coordinates, including the fixed-heavy case.

For |h|<=1, pair h and -h using the actual row's increment evenness.
Taylor's formula and the bounded log derivatives show

    (q-1)[G(Y+D_rw)^(-theta)
           +G(Y-D_rw)^(-theta)-2G(Y)^(-theta)]
                          /G(Y)^(-theta)<=C|h|².    (FLG14)

Its stable integral is finite uniformly because sigma<2.

For |h|>=1 put y=log|h|. The radial stable measure is a structural
constant times exp(-sigma y)dy. Choose a sufficiently small structural
c0>0 and set

    Y_q=c0 q^(1/(b-1)).

On 1<=y<=Y_q, FLG13 gives theta l_+<=sigma y/4 for all sufficiently
large q. The bounded interval 0<=y<=1 is harmless. Therefore

    (q-1)(exp(theta l_+)-1)
            <=l_+ exp(theta l_+)
            <=C(1+y)^b exp(sigma y/4),

whose stable integral is uniformly bounded, independent of Y_q.

For y>=Y_q, use the second bound in FLG13. Since A/q=D and M_s/q is
eventually below sigma/4, the remaining positive integral is at most

    C q exp(C D-c_sigma Y_q).                        (FLG15)

This tends to zero because D=q^a=o(q^(1/(b-1))). Thus all actual marks
are included. No truncation radius is fitted to the prior or decision.
The change w=r^(1/sigma)h contributes exactly r^(-1), proving FLG12.

This is the new feature of the log-fast kernel: D can be a fixed positive
power of q, while the full-mark Fenchel clock remains bounded.

## 5. Native faces and errors on this schedule

The arguments in FGH30 apply with A replacing log L in the phase,
noise and padding exponents. The following verification records the
dependence needed later.

For every fixed k0>=1,

    limsup_j E[1+eta/delta+O_*/delta]^(k0 q)
                       <=exp(C_(k0,M) q)=exp(o(A)).  (FLG16)

Indeed FLG3 with k~k0q gives k alpha/delta=O(1/D), and eta/delta is
a fixed constant. The normalization 2^(q-1) is also exp(o(A)).

At the coarse face choose the same positive-mass actual initial good
submeasures with own-bit error at most M0 alpha. Their normalized
power gap is at least

    c0[1-2M0 alpha/delta]^q ->c0>0.                  (FLG17)

The coarse log-fast kernel is strictly positive on the fixed compact
set needed for this argument, uniformly as epsilon_mix tends to zero.

At the fine face restrict the actual phase to R_kin<=exp(M A). The AHB
range envelope there is O<=C_M alpha A, so eta in FLG9 supplies the
same expanded decision range as FGH. Restrict also the normalized fast
noise to

    |N|<=exp[(K-delta0-1) A].

At a common output the kinetic distance between any two good inputs is
at most C exp[-(delta0+1) A]. Its alpha-th power is at most 1-delta for
all sufficiently small alpha. The original sharp spatial-velocity
modulus therefore places their raw values in one admissible interval of
length 1-delta. The optimal powered loss is exactly zero on all these
good inputs.

The bad-phase contribution, by the actual beta-moment and Cauchy, is

    <=exp[-(M beta/2) A+O_M(q)].

The bad fast-noise probability is at most exp(-c A^b), times harmless
fixed polynomial factors. The whole heavy component can simply be
charged by its mass epsilon_mix, including for the fixed-heavy variant.
Noise is an actual independent observation variable, so its tail
factors against the original raw loss moment.

Consequently the integrated unpowered fine risk can be made at most
exp(-B_* A), for ANY fixed desired B_*>0, by first choosing M and
B_mix sufficiently large. Since O_M(q)=o(A), no circular dependence
on these fixed choices arises. For a fixed 0<p<=1 and normalized
reference rho, concavity gives

    integral rho^(1-p) B^p <=(integral B)^p.

Choosing B_pad too then makes the padded outer-p fine face at most
exp(-B_* A) for any desired fixed B_*. The label B_* may be reassigned
after multiplication by p.

The same actual native source and true receiving errors as FGH obey

    source <=alpha exp(C A),
    opposite true receiver <=sqrt(alpha) exp(C A),   (FLG18)

after j tends to infinity at fixed alpha. They vanish since A=o(L).
The constants include an arbitrary fixed fine-clock factor
r_f^(-gamma)=exp(sigma K gamma A), and the padded outer derivative
epsilon_pad^(p-1). Common-middle receivers have literal zero powered
loss. A nonzero first-own-gray receiver is the same actual opposite
overshoot event of probability O(alpha); FLG16 and Cauchy pay it.
Using folded own-color extensions at that event instead of the original
interval loss changes the debit by at most two such paid terms.

The true box contribution vanishes first when the largest needed raw
power times alpha is below beta. All powers used here are fixed finite
multiples of q or fixed moment orders, so that condition holds
eventually. No bound uses a uniform classical derivative norm.

Thus any fixed clock exponent gamma is compatible with these faces.
Small outer p can additionally be chosen so that gamma=p C_* c_+<1
when an integrable horizon weight is useful.

## 6. Higher moments of the continuous stopped curvature clock

The own-gray stop improves the higher moments of K. For every FIXED
integer m>=1,

    limsup_j E K_T^m <=C_m alpha g^(m-1)
                    <=C_m alpha^m A^(m-1).           (FLG19)

Constants may depend on m and the fixed strip, but not on alpha.

For m=1 this is FLG3. For m>=2 first localize K. Integration by parts,
using K continuous and K0=0, gives the exact identity

    K_T^(m-1) H_T
       =int K^(m-1)dM -K_T^m/m
          +int K^(m-1)dE
          +(m-1)int K^(m-2)H_(t-)dK.

At every time charged by dK the sender is still alive, hence H_(t-)<=g.
At the true terminal value, -H_T<=O_*. Therefore, with
e_T=T(h_j+C alpha²),

    E K_T^m/m
       <=(g+e_T)E K_T^(m-1)+E[K_T^(m-1)O_*].        (FLG20)

Young's inequality absorbs half of E K_T^m and leaves
C_m E O_*^m. Induction from m=1 and FLG3 prove

    limsup_j E K_T^m
       <=C_m alpha g^(m-1)+C_m alpha^m
       <=C'_m alpha g^(m-1),

because g>=c alpha and the fixed-j source is removed first. The same
bounds justify removal of the K localization. True stopping jumps do
not introduce a jump of K; their actual negative H overshoot is exactly
the O_* term in FLG20. This proof uses no upper bound on the terminal
H beyond the true sender bound used under dK.

The result is stronger than CPB's unstopped estimate E K_T²=O(alpha):
here E K_T²=O(alpha g), where g shrinks with alpha.

## 7. A risk-sensitive version of the KKT gradient bound

This section is a static theorem at any one observation, for the
original alive submeasures, and also for the inward-shifted labels in
section 9. The kernel may be ANY common normalized positive kernel.

Set

    Theta_i=(1+2O_i/delta)^(2(q-1)),
    P_i(y)=int G(y,z)dmu_i(z),
    F_i(y;f)=int f(y,z)^m Theta_i(z)G(y,z)dmu_i(z),
    F_i(y)=F_i(y;1),
    H_i(y)=int ui G dmu_i,
    B(y)=sum_i int ell_i G dmu_i

at the actual constrained minimizing decision. The existing FKG pair
bound and KKT conditions are

    u0u1<=Theta0Theta1,
    H0=H1 in the interior,
    H0>=H1 at a=-eta,
    H1>=H0 at a=delta+eta.                           (FLG21)

Fix a real m>2. In an interior channel, or for the color with the smaller
gradient mass at a boundary, Holder and FLG21 give

    U_i(y;f):=int f ui G dmu_i
       <=[F_(1-i)(y) F_i(y;f)]^(1/m)
                                      H_i(y)^(1-2/m). (FLG22)

Indeed U_i^m<=H_i^(m-1) int f^m ui G, while
ui H_(1-i)<=Theta_i F_(1-i) and H_i<=H_(1-i).
The q-power relation supplies

    H_i<=2 P_i^(1/q) B^(1-1/q).

Define

    a_m=(1-2/m)/q,
    eta_m=(1-2/m)(1-1/q).

Then FLG22 becomes

    U_i<=C [F_(1-i) F_i(f)]^(1/m)
                                      P_i^a_m B^eta_m, (FLG23)

and 2/m+a_m+eta_m=1.

At the remaining outward boundary, the original own-color hinge is
supported on O_i>eta, and ui<=Theta_i^(1/2)<=Theta_i. Direct Holder yields

    U_i<=C F_i(f)^(1/m)
            P_i^((1-1/m)/q) B^((1-1/m)(1-1/q)).      (FLG24)

This boundary exponent of B is strictly larger than eta_m. It must be
kept in the derivation; no inverse minority mass is inserted.

For p=1, integrate FLG23--24 by Holder. Since the original masses are
bounded and E Theta_i is uniformly bounded, one obtains

    integral U_i(y;f)dy
        <=C [M_i(f)]^(1/m) E_1^eta_m,               (FLG25)

where M_i(f)=int dy int f^m Theta_i G dmu_i and
E_1=int B(y)dy. The harmless factor
(E Theta_(1-i))^(1/m) and original mass powers are included in C.
The boundary region obeys the same displayed estimate after using the
uniform upper bound for E_1. That upper bound follows from FKG5 with
f=Ai and FLG16, or directly from the uniform finite-power moments and
the FKG minimizing-decision estimate; it does not grow as 2^q.

More precisely E_1<=C(1+eta/delta), uniformly along FLG9.

## 8. Outer concavity does not require an inverse padding floor here

Let 0<p<=1 be fixed, rho a normalized positive reference density, and
epsilon>=0 a deterministic output padding. Put

    E_p=int rho^(1-p)(B+epsilon rho)^p,
    beta_y=p rho^(1-p)(B+epsilon rho)^(p-1).

For B>0, beta_y<=p rho^(1-p)B^(p-1). When B=0 all q-power gradients
vanish, and the corresponding product is defined by approximation.
Choose a FIXED m>2/p, and q sufficiently large that

    eta_(m,p)=(eta_m+p-1)/p
             =1-[2/m+(1-2/m)/q]/p >0.               (FLG26)

Multiplying FLG23 by beta and applying Holder gives

    integral beta_y U_i(y;f)dy
        <=C [M_i(f)]^(1/m) E_p^eta_(m,p).           (FLG27)

This estimate has no negative power of epsilon.

To check every Holder exponent, use the nonnegative factors
F_(1-i), F_i(f), P_i, and e(y)=rho^(1-p)B^p with powers

    1/m, 1/m, a_m, eta_(m,p),

and the remaining factor rho with power

    (1-p)(1-eta_(m,p)).

These powers sum to one because
2/m+a_m+eta_m=1 and p eta_(m,p)=eta_m+p-1.
The product of their rho powers is exactly rho^(1-p).
Their integrals are respectively bounded finite moments, original
masses, the unpadded risk at most E_p, and one.

The outward-boundary formula FLG24 gives the same result with the larger
risk exponent obtained by replacing 2/m with 1/m. Since E_p is uniformly
bounded, it implies FLG27 after adjusting its fixed constant.

This is a genuine outer-p extension of FKG's p=1 bound. It uses the
risk's remaining positive power, not a bounded-pointwise estimate for
beta. It therefore applies to arbitrarily rare output channels.

## 9. Clock gradients are small AND inherit a positive risk power

For every fixed real m>2/p, choose an integer k>=2m and interpolate
FLG19 with the first moment. Holder gives

    E K_T^(2m)
       <=(E K_T^k)^((2m-1)/(k-1))
                         (E K_T)^((k-2m)/(k-1))
       <=C_m alpha g^(2m-1).

Thus the exact real 2m-th moment has the same power of g as the integer
formula. Merely replacing 2m by a larger integer without this
interpolation would not retain that power.

The finite binomial argument of FKG/WFC
gives

    limsup_j E Theta_i²<=C

because q alpha/delta=O(1/D). Cauchy then yields

    limsup_j E[K_t^m Theta_i]
             <=C alpha^m A^(m-1/2),                 (FLG28)

uniformly in t. This is exactly
(E K_T^(2m))^(1/2)(E Theta_i²)^(1/2), with the interpolated moment above.

Apply FLG27 with f=K_t, which is a genuine history label carried by the
same law. Since G is normalized,

    (q/delta) integral beta_y int K_t ui G dmu_i dy
       <=C q A^(-1/(2m)) E_p^eta_(m,p)
       =C q^(1-1/(2m)) D^(-1/(2m))
                                         E_p^eta_(m,p). (FLG29)

Choose a>2m-1 in FLG9. The prefactor in FLG29 tends to zero as a fixed
negative power of q. Compatibility with FLG12 is ensured by choosing
b so that a(b-1)<1.

For example, at p=1 one may take m=4, a=8 and b=11/10. Then the
prefactor is q^(-1/8), and eta_(m,1)=(1/2)(1-1/q)>0.
For smaller fixed p choose m>2/p first, then a>2m-1, then b close enough
to one. No parameter depends on a realized path or posterior channel.

The same proof allows f=K_t Psi(y,z) if its ACTUAL weighted m-th
observation moment is retained. An independent normalized-noise factor
can be integrated explicitly. One cannot replace it by a fictitious
uniform posterior noise moment.

## 10. Exact positive envelope potentials along an inward clock shift

A bare weighted gradient is not itself an optimized envelope, and its
physical-time derivative would contain uncontrolled derivatives of the
minimizing decision. The following finite interpolation avoids that
specific mistake.

For 0<=theta<=1 set, on the same alive history law,

    x_(0,theta)=[a-H-theta K_t]_+,
    x_(1,theta)=[delta-a-H-theta K_t]_+,
    A_(i,theta)=x_(i,theta)/delta.

Let E_(p,theta) be the actual minimized padded outer-p risk built from
these losses, with its OWN current constrained minimizing decision.

Every inward-shifted loss is at most its theta=0 loss. The pair and
boundary estimates persist with the SAME Theta_i, since

    x_(0,theta)+x_(1,theta)
          <=delta+O_0+O_1-theta(K_0+K_1)
          <=delta+O_0+O_1

when both distances are positive. Here K_0,K_1 denote the two histories'
clock values, not the initial clock. Thus FLG27--29 hold uniformly
through the interpolation.

At finite regularization and clock localization, the genuine envelope
theorem gives

    -partial_theta E_(p,theta)
       =(q/delta) sum_i integral beta_(theta,y)
                     int K_t u_(i,theta)G dmu_i dy >=0. (FLG30)

Integrating theta and removing the localization by the preceding
moment bounds defines the exact positive finite potential

    Q_p=E_(p,0)-E_(p,1)
       =int_0^1 (q/delta)sum_i int beta_(theta,y)
                              K_t u_(i,theta)G dmu_i dy dtheta.

It obeys

    0<=Q_p
       <=C q^(1-1/(2m))D^(-1/(2m))
                                      E_(p,0)^eta_(m,p). (FLG31)

The coarse face is EXACTLY zero because K_0=0. On the fine face, all
good-input zeros are preserved by the inward shift and section 5 gives

    Q_p(fine)<=o_q(1) exp[-eta_(m,p) B_* A].

Fix once and for all 0<eta0<1-2/(mp). Then eta_(m,p)>=eta0 for all
sufficiently large q. Hence even after multiplication by r_f^(-gamma)
the fine face tends to zero by making the FIXED choice
B_*>sigma K gamma/eta0. This uses the risk power in FLG31; the small
q-power prefactor alone would not suffice.

Common-middle true receivers have H>=delta+eta and K>=0, so all
interpolated losses vanish there. The opposite-receiver and true-box
extensions are paid as in section 5. Source derivatives are bounded by
the same original loss derivatives, and their existing payments persist.

The augmented history label H+theta K has the exact drift

    d(H+theta K)=dM-(1-theta)dK+dE.                  (FLG32)

K is continuous, so its value is the SAME at every true jump receiver.
Thus each E_(p,theta) has a legal classical native envelope identity,
with its own true receiver current and its own optimizing decision.
No active-decision derivative is simply discarded.

## 11. What is still missing

FLG31 supplies small, correctly weighted time faces for a genuine
potential, and FLG32 gives its exact native mechanism. It does NOT yet
supply the required sign of the dynamic current.

In particular:

1. Subtracting separate one-sided lower current bounds for E_(p,0)
   and E_(p,1) is invalid. A usable comparison must subtract their
   EXACT identities and keep the two true optimizing decisions,
   receiving currents, outer concavity terms, and auxiliary derivatives.
2. A bound Q_p=o_q(1) does not pay an arbitrary unsigned integral
   int r^(-gamma-1)Q_p. The lower endpoint r_f is exponentially small
   in A. A genuinely signed primitive or an exact absorption is needed.
3. The moderate-noise compatible dilation in FGH26/FKG23 remains
   unpaid. Neither a prior-independent Fisher estimate nor a
   receiver refit is asserted.
4. The log-fast observation has unbounded positive score, although
   only logarithmic. Its output tail can be treated by actual
   finite-noise moments as in FKG, but the remaining signed
   moderate-noise contribution still requires native work.

One candidate is to compare the exact identities through FLG30, or to
use a single positive augmented loss built from the difference of the
two inward powers. Such an augmented functional needs its own exact
decision and receiving algebra; it is not supplied by FLG31 alone.

The original all-dimensional, all-order Holder target therefore remains
unresolved by this source.

## 12. Exact supporting sources

- CPB v2: 9c264371414cff9e6206dfe9c9abb6c36147c00d.
- AHB full-tail range: 1f03dfed40ed048469ae409ca9921d6bc36be82c.
- RHI28: 7b8cb6108da54d0dbe763823c233e2c02f381f58.
- RHI audit: d8097c88e0ec4f3275ecc2d448f3566360e0f30e.
- FNH30 v1: dea844896c405a7027642b6d49dd67c5190eb1f7.
- FGH30 v1: e61dc208dbad20ff12859e70775cae676b2cba4b.
- FKG30 v1: c8b280815e3e4b819260dc09a2addd6345481ed4.
- FKG root audit: ad00c95d8508d6874f17d92628801f094295ba0e.
- WFC30 v1: 609928baa2f39b5307d6e4d15a1f5f7ae8c82a90.

WFC's independently derived finite-power weighted curvature budget is
compatible with this note. FLG19 uses a different additional fact:
the original gray stop bounds H from above at the times charged by K,
which upgrades the higher moments of the unweighted stopped clock.


Version record: v1 is preserved at blob
f3d2bbeb8a08578d9dcd9d1513402a9bfa515798. Version 2 inserts the explicit
first-to-integer moment interpolation needed for the stated real m in
FLG28, fixes a lower exponent eta0 before choosing the fine constant
B_*, and corrects a cross-reference. These repairs were requested by
the independent /root/repository_identity audit; no dynamic conclusion
has been added.
